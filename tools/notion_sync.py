"""노션 → content/notion/ 자동 백업.

    NOTION_TOKEN=... python tools/notion_sync.py

두 프로젝트의 노션 첫 페이지부터 하위 페이지 · DB · DB 행을 모두 읽어
content/notion/<프로젝트>/ 의 글 파일(앞머리 + HTML 본문)로 저장하고,
노션에 올린 그림은 notion/img/ 에 내려받아 사이트 주소로 연결합니다.

고도화 문서(노션 AI 페이지 아래)는 content/notion/<프로젝트>/고도화/ 에 따로 저장 (사이트의 "고도화" 탭)

설정: tools/notion_sync.yml (프로젝트 · 고도화 · 제외할 페이지 · 제외할 그림 · 이름 바꾸기)
상태: tools/notion_state.json (그림 블록 → 파일 이름, 자동으로 고쳐짐)

안전장치
  - 노션을 하나라도 못 읽으면 아무 파일도 쓰거나 지우지 않고 멈춤
  - 읽은 글 수가 지금 있는 글 수의 70% 아래로 줄면 지우지 않고 멈춤
  - 키 · 비밀번호 · 이메일 · 전화번호 · 서버 주소는 (가림)으로 바꿔서 저장
"""
import collections
import hashlib
import html
import json
import os
import re
import shutil
import sys
import tempfile
import time
import unicodedata
from urllib.parse import urlparse, unquote

import requests
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content', 'notion')
IMG_DIR = os.path.join(ROOT, 'notion', 'img')
CFG_PATH = os.path.join(ROOT, 'tools', 'notion_sync.yml')
STATE_PATH = os.path.join(ROOT, 'tools', 'notion_state.json')

API = 'https://api.notion.com/v1'
VERSION = '2025-09-03'
MAX_DELETE = 20  # 한 번에 이보다 많이 지우면 멈춤
MIN_KEEP_RATIO = 0.7
ADV_DIR = '고도화'  # content/notion/<프로젝트>/고도화/

BG = {
    'gray': 'rgba(120,120,120,.12)', 'brown': 'rgba(159,107,83,.13)', 'orange': 'rgba(217,115,13,.13)',
    'yellow': 'rgba(203,145,47,.15)', 'green': 'rgba(68,131,97,.14)', 'blue': 'rgba(51,126,169,.13)',
    'purple': 'rgba(144,101,176,.13)', 'pink': 'rgba(193,76,138,.13)', 'red': 'rgba(212,76,71,.13)',
}
FG = {
    'gray': '#787774', 'brown': '#9f6b53', 'orange': '#d9730d', 'yellow': '#cb912f', 'green': '#448361',
    'blue': '#337ea9', 'purple': '#9065b0', 'pink': '#c14c8a', 'red': '#d44c47',
}


class SyncError(Exception):
    pass


# ── 노션 API ─────────────────────────────────────────────────────────────
class Notion:
    def __init__(self, token):
        self.s = requests.Session()
        self.s.headers.update({'Authorization': f'Bearer {token}', 'Notion-Version': VERSION,
                               'Content-Type': 'application/json'})
        self.calls = 0

    def req(self, method, path, body=None, ok404=False):
        for attempt in range(6):
            self.calls += 1
            try:
                r = self.s.request(method, API + path, json=body, timeout=60)
            except requests.RequestException as e:
                err = type(e).__name__
            else:
                if r.status_code == 200:
                    if self.calls % 200 == 0:
                        print(f'  … 노션 API {self.calls}번', flush=True)
                    return r.json()
                if r.status_code in (404, 400) and ok404:
                    return None
                if r.status_code not in (429, 500, 502, 503, 504):
                    code = (r.json() or {}).get('code', '') if r.headers.get('content-type', '').startswith('application/json') else ''
                    raise SyncError(f'노션 API {method} {path} → {r.status_code} {code}')
                err = str(r.status_code)
                wait = float(r.headers.get('Retry-After', 0) or 0)
                if wait:
                    time.sleep(min(wait, 60))
                    continue
            time.sleep(2 ** attempt)
        raise SyncError(f'노션 API {method} {path} 계속 실패 ({err})')

    def page(self, pid, ok404=False):
        return self.req('GET', f'/pages/{pid}', ok404=ok404)

    def children(self, bid):
        out, cur = [], None
        while True:
            q = f'/blocks/{bid}/children?page_size=100' + (f'&start_cursor={cur}' if cur else '')
            d = self.req('GET', q)
            out += d['results']
            if not d.get('has_more'):
                return out
            cur = d['next_cursor']

    def database(self, dbid):
        return self.req('GET', f'/databases/{dbid}', ok404=True)

    def query(self, dsid):
        out, cur = [], None
        while True:
            body = {'page_size': 100}
            if cur:
                body['start_cursor'] = cur
            d = self.req('POST', f'/data_sources/{dsid}/query', body)
            out += d['results']
            if not d.get('has_more'):
                return out
            cur = d['next_cursor']


def nid(x):
    return (x or '').replace('-', '')


# ── 가리기 ───────────────────────────────────────────────────────────────
_PRIV_IP = re.compile(r'^(10\.|127\.|0\.0\.0\.0|192\.168\.|172\.(1[6-9]|2\d|3[01])\.)')
_SECRET_TOKENS = [
    r'AKIA[0-9A-Z]{16}', r'\bsk-[A-Za-z0-9_-]{20,}', r'\bgh[pousr]_[A-Za-z0-9]{30,}', r'github_pat_[A-Za-z0-9_]{30,}',
    r'AIza[0-9A-Za-z_-]{35}', r'xox[abpr]-[A-Za-z0-9-]{10,}', r'\bntn_[A-Za-z0-9]{30,}', r'\bsecret_[A-Za-z0-9]{30,}',
    r'\bsb_(secret|publishable)_[A-Za-z0-9_-]{10,}', r'eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}',
    r'-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----', r'\bhf_[A-Za-z0-9]{30,}',
]
_SECRET_RE = re.compile('|'.join(f'(?:{p})' for p in _SECRET_TOKENS))
# KEY=값, PASSWORD: 값, $env:X_SECRET="값"
_ASSIGN_RE = re.compile(
    r'(?i)((?<![A-Za-z0-9])[A-Za-z0-9_]*(?:API_?KEY|SECRET|TOKEN|PASSWORD|PASSWD|ACCESS_KEY|KEY_ID|_KEY)(?![A-Za-z0-9])["\']?'
    r'(?:[ \t]*=[ \t]*(?=&quot;|["\'])|=|[ \t]*:[ \t]*)(?:&quot;|["\'])?)'
    r'([^\s"\'<>&,;)]+)')
_EMAIL_RE = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
_PHONE_RE = re.compile(r'\b01[016789][-. ]?\d{3,4}[-. ]?\d{4}\b')
# 주소로 쓰인 IP 만 (버전 번호 5.0.0.93 같은 건 제외): http://IP, @IP, host=IP, IP:포트
_IP_RE = re.compile(r'(?<![\w.=-])(\d{1,3}(?:\.\d{1,3}){3})(?![\w.-])')
_SUPA_RE = re.compile(r'\b[a-z0-9]{12,}(?:\.[a-z0-9-]+)*\.supabase\.(?:co|com|in)\b')
_LABEL_RE = re.compile(
    r'(?i)((?:access[ _-]?key(?:[ _-]?id)?|secret(?:[ _-]?access)?[ _-]?key|service[ _-]?role(?:[ _-]?key)?|api[ _-]?key|'
    r'client[ _-]?secret|private[ _-]?key|auth[ _-]?token|access[ _-]?token|비밀\s*키|액세스\s*키)'
    r'(?:[ \t]|</?(?:td|th|b|code|strong|span)[^>]*>|[:|=：→⇒-])*(?:&quot;|["\'`])?)'
    r'([A-Za-z0-9_\-+/=.]{16,})')
_LONGHEX_RE = re.compile(r'(?<![0-9A-Za-z])[0-9a-fA-F]{40,}(?![0-9A-Za-z])')
_SLACK_RE = re.compile(r'https?://[a-z0-9-]+\.(?:enterprise\.)?slack\.com(?:/[^\s"\'<>)]*)?')
_SUPA_DASH_RE = re.compile(r'https?://(?:app\.)?supabase\.com/dashboard/project/[a-z0-9]+[^\s"\'<]*')
_EMAIL_OK_DOMAINS = ('example.com', 'example.org', 'test.com', 'localhost', 'users.noreply.github.com')
_EMAIL_OK_USERS = ('noreply', 'no-reply')
_PLACEHOLDER = re.compile(r'(?i)^(\(가림\)|\(.*|<.*>|\$.*|\{.*|%.*|os\.|getenv|process\.env|xxx+|your.*|none|null|true|false|str|string|int|bool|\.\.\.|…|\*+)$')


def _secretish(v):
    """값이 진짜 키처럼 생겼나 (예시 · 변수 이름 · 빈 값 제외)"""
    if len(v) < 8 or _PLACEHOLDER.match(v) or v.endswith('...') or v.endswith('…'):
        return False
    if re.fullmatch(r'[A-Z_][A-Z_]*=?', v) or '(' in v or re.fullmatch(r'[A-Za-z_]+(\.[A-Za-z_]+)+', v) or re.fullmatch(r'[a-z_]+', v):
        return False  # 다른 변수 이름 · 코드
    return bool(re.search(r'\d', v)) or bool(re.search(r'[A-Z]', v) and re.search(r'[a-z]', v) and len(v) >= 16)


def _private_ip(ip):
    parts = ip.split('.')
    return (not all(int(x) < 256 for x in parts)) or bool(_PRIV_IP.match(ip)) or ip.startswith('10.0.2.')


def redact(text, stats, keep=(), hide=()):
    """키 · 비밀번호 · 이메일 · 전화번호 · 서버 주소 → (가림). keep: 그대로 둘 예시 값, hide: 꼭 가릴 글자"""
    def count(key, n=1):
        stats[key] = stats.get(key, 0) + n

    for h in hide:
        if h and h in text:
            count('지정한 글자', text.count(h))
            text = text.replace(h, '(가림)')

    def secret(m):
        count('키')
        return '(가림)'
    text = _SECRET_RE.sub(secret, text)

    def assign(m):
        v = m.group(2)
        is_pw = 'pass' in m.group(1).lower()
        if v in keep or not (_secretish(v) or (is_pw and len(v) >= 3 and not _PLACEHOLDER.match(v)
                                               and not re.fullmatch(r'[A-Za-z_]+(\.[A-Za-z_]+)*(\(.*)?|[A-Z_]+=?', v))):
            return m.group(0)
        count('키 · 비밀번호')
        return m.group(1) + '(가림)'
    text = _ASSIGN_RE.sub(assign, text)

    # 글로 적은 이름표 뒤의 값: "Secret Key: …", 표 칸 "Access Key ID</td><td>…" 등
    def labeled(m):
        v = m.group(2)
        if v in keep or not _secretish(v):
            return m.group(0)
        count('키 · 비밀번호')
        return m.group(1) + '(가림)'
    text = _LABEL_RE.sub(labeled, text)

    def longhex(m):  # 40자 넘는 16진수 덩어리 (비밀 키 모양)
        if m.group(0) in keep:
            return m.group(0)
        count('키')
        return '(가림)'
    text = _LONGHEX_RE.sub(longhex, text)

    def email(m):
        e = m.group(0)
        user, _, dom = e.partition('@')
        if e in keep or dom.lower().endswith(_EMAIL_OK_DOMAINS) or user.lower() in _EMAIL_OK_USERS:
            return e
        count('이메일')
        return '(가림)'
    text = _EMAIL_RE.sub(email, text)

    def phone(m):
        if m.group(0) in keep:
            return m.group(0)
        count('전화번호')
        return '(가림)'
    text = _PHONE_RE.sub(phone, text)

    def slack(m):  # 팀 슬랙 주소 (워크스페이스 · 채널 · 메시지)
        count('Slack 주소')
        return '(Slack)'
    text = _SLACK_RE.sub(slack, text)

    def supa_dash(m):
        count('Supabase 주소')
        return '(Supabase)'
    text = _SUPA_DASH_RE.sub(supa_dash, text)

    def supa(m):
        count('Supabase 주소')
        return '(프로젝트).(Supabase)'
    text = _SUPA_RE.sub(supa, text)

    def ip(m):
        v = m.group(1)
        if _private_ip(v) or v in keep:
            return m.group(0)
        count('서버 주소')
        return '(내부 주소)'
    text = _IP_RE.sub(ip, text)
    return text


# ── 글자 꾸밈 ────────────────────────────────────────────────────────────
def esc(t):
    return html.escape(t or '', quote=False)


def attr(t):
    return html.escape(t or '', quote=True)


class Ctx:
    """한 프로젝트를 읽는 동안 쓰는 값 모음"""

    def __init__(self, sync, proj):
        self.sync, self.proj = sync, proj


def rich(rts, ctx):
    out = []
    for rt in rts or []:
        t = rt.get('type')
        a = rt.get('annotations') or {}
        if t == 'mention':
            m = rt['mention']
            mt = m.get('type')
            if mt == 'user':
                name = (m['user'].get('name') or rt.get('plain_text', '').lstrip('@'))
                s = f'<span class="n-mention">@{esc(ctx.sync.person(name))}</span>'
            elif mt in ('page', 'database'):
                pid = nid(m[mt]['id'])
                ctx.sync.links.add(pid)
                s = f'<a class="n-link" href="#{ctx.proj}/n/{pid}">{esc(rt.get("plain_text"))}</a>'
            elif mt == 'link_preview' or mt == 'link_mention':
                url = (m.get(mt) or {}).get('url') or rt.get('href') or ''
                s = f'<a href="{attr(url)}">{esc(rt.get("plain_text") or url)}</a>'
            else:
                s = esc(rt.get('plain_text'))
        elif t == 'equation':
            s = f'<code>{esc(rt["equation"]["expression"])}</code>'
        else:
            s = esc(rt.get('plain_text')).replace('\n', '<br/>')
        if not s:
            continue
        if a.get('code'):
            s = f'<code>{s}</code>'
        if a.get('bold'):
            s = f'<b>{s}</b>'
        if a.get('italic'):
            s = f'<i>{s}</i>'
        if a.get('strikethrough'):
            s = f'<s>{s}</s>'
        if a.get('underline'):
            s = f'<u>{s}</u>'
        color = a.get('color') or 'default'
        if color != 'default':
            if color.endswith('_background'):
                bg = BG.get(color[:-11])
                if bg:
                    s = f'<span style="background:{bg};">{s}</span>'
            elif color in FG:
                s = f'<span style="color:{FG[color]};">{s}</span>'
        href = rt.get('href')
        if href and t != 'mention':
            if href.startswith('/'):  # 노션 안쪽 링크
                pid = nid(href.strip('/').split('#')[0].split('?')[0][-32:])
                if re.fullmatch(r'[0-9a-f]{32}', pid):
                    ctx.sync.links.add(pid)
                    s = f'<a class="n-link" href="#{ctx.proj}/n/{pid}">{s}</a>'
            else:
                s = f'<a href="{attr(href)}">{s}</a>'
        out.append(s)
    return ''.join(out)


def plain(rts):
    return ''.join(r.get('plain_text', '') for r in rts or [])


def icon_of(obj):
    ic = (obj or {}).get('icon') or {}
    return ic.get('emoji', '') if ic.get('type') == 'emoji' else ''


ICON_DIR = os.path.join(ROOT, 'notion', 'icons')


def page_icon(obj):
    """글 아이콘: 이모지는 그대로, 노션 기본 아이콘(type icon)은 SVG 를 notion/icons/ 에 한 번 받아 두고 그 주소"""
    ic = (obj or {}).get('icon') or {}
    if ic.get('type') == 'emoji':
        return ic.get('emoji', '')
    if ic.get('type') != 'icon':
        return ''
    d = ic.get('icon') or {}
    name, color = str(d.get('name') or ''), str(d.get('color') or 'gray')
    if not re.fullmatch(r'[a-z0-9_-]+', name) or not re.fullmatch(r'[a-z0-9_-]+', color):
        return ''
    fn = f'{name}_{color}.svg'
    full = os.path.join(ICON_DIR, fn)
    if not os.path.exists(full):
        try:
            r = requests.get(f'https://www.notion.so/icons/{fn}', timeout=30)
            if r.status_code != 200 or b'<svg' not in r.content[:2000]:
                return ''
            os.makedirs(ICON_DIR, exist_ok=True)
            with open(full, 'wb') as f:
                f.write(r.content)
        except requests.RequestException:
            return ''
    return f'/notion/icons/{fn}'


def lang_of(lang):
    lang = (lang or 'plain text').lower()
    return {'plain text': '', 'c++': 'cpp', 'c#': 'csharp', 'shell': 'bash', 'powershell': 'powershell'}.get(lang, re.sub(r'[^a-z0-9]+', '', lang))


# ── 블록 → HTML ──────────────────────────────────────────────────────────
class Renderer:
    def __init__(self, sync, ctx, page_id):
        self.sync, self.ctx, self.pid = sync, ctx, page_id
        self.img_n = 0

    def blocks(self, blocks, depth=0):
        out, i = [], 0
        while i < len(blocks):
            b = blocks[i]
            t = b['type']
            if t in ('bulleted_list_item', 'numbered_list_item', 'to_do'):
                tag = {'bulleted_list_item': 'ul', 'numbered_list_item': 'ol', 'to_do': 'ul'}[t]
                items = []
                while i < len(blocks) and blocks[i]['type'] == t:
                    items.append(self.list_item(blocks[i], depth))
                    i += 1
                cls = ' class="n-todo"' if t == 'to_do' else ''
                out.append(f'<{tag}{cls}>\n' + '\n'.join(items) + f'\n</{tag}>')
                continue
            out.append(self.block(b, depth))
            i += 1
        return '\n'.join(x for x in out if x is not None)

    def kids(self, b, depth):
        if not b.get('has_children'):
            return ''
        return self.blocks(self.sync.api.children(b['id']), depth + 1)

    def list_item(self, b, depth):
        d = b[b['type']]
        txt = rich(d.get('rich_text'), self.ctx)
        if b['type'] == 'to_do':
            txt = ('✅ ' if d.get('checked') else '⬜ ') + txt
        sub = self.kids(b, depth)
        return f'<li>{txt}' + (f'\n{sub}\n' if sub else '') + '</li>'

    def block(self, b, depth):
        t = b['type']
        d = b.get(t) or {}
        if t == 'paragraph':
            body = f'<p>{rich(d.get("rich_text"), self.ctx)}</p>'
            sub = self.kids(b, depth)
            return body + ('\n<div style="margin-left:1.5em">' + sub + '</div>' if sub else '')
        if t in ('heading_1', 'heading_2', 'heading_3', 'heading_4'):
            lv = int(t[-1])
            head = f'<h{lv}>{rich(d.get("rich_text"), self.ctx)}</h{lv}>'
            if d.get('is_toggleable'):
                return f'<details class="n-toggle"><summary>{head}</summary><div class="n-tb">{self.kids(b, depth)}</div></details>'
            return head
        if t == 'toggle':
            return f'<details class="n-toggle"><summary>{rich(d.get("rich_text"), self.ctx)}</summary><div class="n-tb">{self.kids(b, depth)}</div></details>'
        if t == 'quote':
            sub = self.kids(b, depth)
            return f'<blockquote class="n-quote"><p>{rich(d.get("rich_text"), self.ctx)}</p>{sub}</blockquote>'
        if t == 'callout':
            color = (d.get('color') or 'gray_background').replace('_background', '')
            bg = BG.get(color, BG['gray'])
            ic = icon_of(d)
            txt = rich(d.get('rich_text'), self.ctx)
            sub = self.kids(b, depth)
            inner = (f'<p>{txt}</p>' if txt else '') + (('\n' + sub) if sub else '')
            return (f'<div class="n-callout" style="background:{bg};">' + (f'<div class="n-ci">{esc(ic)}</div>' if ic else '')
                    + f'<div class="n-cb">{inner}</div></div>')
        if t == 'code':
            lang = lang_of(d.get('language'))
            code = esc(plain(d.get('rich_text')))
            cap = plain(d.get('caption'))
            if lang == 'mermaid':
                s = f'<pre class="mermaid">{code}</pre>'
            else:
                s = f'<pre><code' + (f' class="language-{lang}"' if lang else '') + f'>{code}</code></pre>'
            return s + (f'<div class="n-cap">{esc(cap)}</div>' if cap else '')
        if t == 'divider':
            return '<hr/>'
        if t == 'equation':
            return f'<pre><code>{esc(d.get("expression"))}</code></pre>'
        if t == 'image':
            return self.image(b, d)
        if t in ('video', 'audio', 'file', 'pdf'):
            src = d.get(d.get('type')) or {}
            name = d.get('name') or unquote(os.path.basename(urlparse(src.get('url', '')).path)) or t
            if d.get('type') == 'external' and t == 'video':
                return f'<embed source="{attr(src.get("url"))}"/>'
            return f'<div class="n-file">{esc(name)}</div>'
        if t in ('bookmark', 'link_preview'):
            url = d.get('url', '')
            cap = plain(d.get('caption')) or url
            return f'<p><a class="n-bookmark" href="{attr(url)}">{esc(cap)}</a></p>'
        if t == 'embed':
            return f'<embed source="{attr(d.get("url"))}"/>'
        if t == 'table':
            return self.table(b, d, depth)
        if t == 'column_list':
            cols = self.sync.api.children(b['id'])
            inner = ''.join(f'<div class="n-col">{self.kids(c, depth)}</div>' for c in cols if c['type'] == 'column')
            return f'<div class="n-cols">{inner}</div>'
        if t == 'child_page':
            cid = nid(b['id'])
            self.sync.child_page(self.ctx, cid, self.pid)
            return f'<p><a class="n-page" href="#{self.ctx.proj}/n/{cid}">{esc(d.get("title"))}</a></p>'
        if t == 'child_database':
            return self.sync.child_database(self.ctx, b, self.pid)
        if t == 'link_to_page':
            pid = nid(d.get(d.get('type')))
            if not pid:
                return None
            self.sync.links.add(pid)
            return f'<p><a class="n-link" href="#{self.ctx.proj}/n/{pid}">{esc(self.sync.title_of(pid))}</a></p>'
        if t == 'synced_block':
            src = (d.get('synced_from') or {}).get('block_id')
            kids = self.sync.api.children(src) if src else (self.sync.api.children(b['id']) if b.get('has_children') else [])
            return self.blocks(kids, depth)
        if t in ('table_of_contents', 'breadcrumb', 'template'):
            return None
        if t == 'tab':  # 탭 묶음: 자식 하나 = 탭 하나
            tabs = self.sync.api.children(b['id']) if b.get('has_children') else []
            if not tabs:
                return None
            bar, panes = [], []
            for k, tb in enumerate(tabs):
                td = tb.get(tb['type']) or {}
                name = rich(td.get('rich_text'), self.ctx) or f'탭 {k + 1}'
                on = 'on' if k == 0 else ''
                bar.append(f'<button class="{on}">{name}</button>')
                panes.append(f'<div class="n-tab{" on" if k == 0 else ""}">{self.kids(tb, depth)}</div>')
            return f'<div class="n-tabs"><div class="n-tabbar">{"".join(bar)}</div>{"".join(panes)}</div>'
        # 모르는 블록: 자식이 있으면 자식만 살리기
        self.sync.unknown[t] = self.sync.unknown.get(t, 0) + 1
        return self.kids(b, depth) or None

    def table(self, b, d, depth):
        rows = self.sync.api.children(b['id'])
        head_row, head_col = d.get('has_column_header'), d.get('has_row_header')
        out = []
        for r, row in enumerate(rows):
            if row['type'] != 'table_row':
                continue
            cells = []
            for c, cell in enumerate(row['table_row']['cells']):
                tag = 'th' if (head_row and r == 0) or (head_col and c == 0) else 'td'
                cells.append(f'<{tag}>{rich(cell, self.ctx)}</{tag}>')
            out.append('<tr>' + ''.join(cells) + '</tr>')
        if head_row and out:
            body = f'<thead>{out[0]}</thead><tbody>{"".join(out[1:])}</tbody>'
        else:
            body = f'<tbody>{"".join(out)}</tbody>'
        return f'<div class="n-tw"><table class="n-table">{body}</table></div>'

    def image(self, b, d):
        bid = nid(b['id'])
        cap = rich(d.get('caption'), self.ctx)
        capt = f'<figcaption class="n-cap">{cap}</figcaption>' if cap else ''
        if bid in self.sync.cfg_img_skip:
            self.sync.skipped_imgs.append(bid)
            return None
        if d.get('type') == 'external':
            src = d['external'].get('url', '')
        else:
            self.img_n += 1
            src = self.sync.image_file(self.pid, bid, d.get('file', {}).get('url', ''), self.img_n)
            if not src:
                return None
        return f'<figure class="n-img"><img alt="" loading="lazy" src="{attr(src)}"/>{capt}</figure>'


# ── 앞머리 값 ────────────────────────────────────────────────────────────
_TITLE_DATE = re.compile(r'\s*\((\d{1,2})\.(\d{1,2})(?:\s*~\s*(\d{1,2})\.(\d{1,2}))?\)\s*$')


def prop_values(props, sync):
    """DB 행 속성 → (날짜, 종료일, 담당자들, 진행 상태)"""
    date = end = status = ''
    people = []
    for name, p in props.items():
        t = p.get('type')
        v = p.get(t)
        if t == 'date' and v and not date:
            date, end = (v.get('start') or '')[:10], (v.get('end') or '')[:10]
        elif t == 'people' and v:
            people += [sync.person(u.get('name') or '') for u in v if u.get('name')]
        elif t == 'status' and v and not status:
            status = v.get('name', '')
        elif t == 'select' and v and not status and name in sync.status_props:
            status = v.get('name', '')
        elif t == 'multi_select' and v and name in sync.people_props:
            people += [sync.person(x['name']) for x in v]
        elif t == 'select' and v and name in sync.people_props:
            people.append(sync.person(v['name']))
    seen, ppl = set(), []
    for x in people:
        if x and x not in seen:
            seen.add(x)
            ppl.append(x)
    return date, end, ppl, status


def title_of_props(props):
    for p in props.values():
        if p.get('type') == 'title':
            return clean_title(plain(p.get('title')))
    return ''


def clean_title(t):
    """사이트 제목 규칙: 앞의 [A]~[D] · [팀장] 은 빼고(담당자 칸에 있음), 다른 [말머리] 는 괄호만 벗김, ①~⑳ → (1)~(20)"""
    t = re.sub(r'^\s*\[(?:[A-D]|팀장)\]\s*', '', t or '')
    t = re.sub(r'^\s*\[([^\]]+)\]\s*', r'\1 ', t)
    t = re.sub('[\u2460-\u2473]', lambda m: f'({ord(m.group(0)) - 0x245f})', t)
    return re.sub(r'\s+', ' ', t).strip()


def safe_name(t):
    t = unicodedata.normalize('NFC', t or '제목 없음')
    t = re.sub(r'[\\/:*?"<>|\x00-\x1f]', ' ', t)
    t = re.sub(r'\s+', ' ', t).strip().rstrip('.')
    return (t or '제목 없음')[:90]


def dump_front(meta):
    lines = ['---']
    for k, v in meta.items():
        if v is None or v == '' or v == []:
            continue
        lines.append(yaml.safe_dump({k: v}, allow_unicode=True, default_flow_style=False, sort_keys=False).rstrip('\n'))
    lines.append('---')
    return '\n'.join(lines)


# ── 동기화 ───────────────────────────────────────────────────────────────
class Sync:
    def __init__(self, api, cfg, state):
        self.api, self.cfg, self.state = api, cfg, state
        self.pages = {}       # id → 글 정보
        self.links = set()
        self.unknown = {}
        self.redacted = {}
        self.skipped_rows = []
        self.skipped_imgs = []
        self.new_imgs = {}    # 파일 이름 → 임시 경로
        self.img_map = dict(state.get('그림', {}))
        # 예전 이름 규칙(블록 id 앞 8자리)으로 여러 그림이 한 파일에 겹친 경우: 다시 받기
        self.shared_imgs = {fn for fn, n in collections.Counter(self.img_map.values()).items() if n > 1}
        self.img_map = {k: v for k, v in self.img_map.items() if v not in self.shared_imgs}
        self.used_imgs = set()
        self.titles = {}
        self.names = cfg.get('이름_바꾸기') or {}
        self.skip_pages = {nid(x) for x in (cfg.get('제외할_페이지') or [])}
        self.cfg_img_skip = {nid(x) for x in (cfg.get('제외할_그림') or [])}
        self.people_props = set(cfg.get('담당자_속성') or [])
        self.keep = set(str(x) for x in (cfg.get('그대로_둘_글자') or []))
        self.hide = [str(x) for x in (cfg.get('가릴_글자') or [])]
        self.status_props = set(cfg.get('진행_상태_속성') or [])
        self.order = 0
        self.prev = state.get('페이지', {})   # 지난번에 읽은 글: 마지막 수정 시각 · 하위 페이지 목록
        self.cur = {}
        self.kid_stack = []
        self.reused = 0
        self._old_bodies = None
        self.tmp = tempfile.mkdtemp(prefix='notion-img-')
        self.ds_names = {}
        self.embeds = set()
        self.roots = set()
        self.adv_roots = set()  # 고도화 문서 첫 페이지 (content/notion/<프로젝트>/고도화/)
        self.review_imgs = set(nid(x) for x in state.get('확인할_그림', []))
        self.seed = '그림' not in state
        self.seed_by_pos = []
        self.old_hash, self.old_by_page = {}, {}
        if self.seed:
            for fn in image_files():
                with open(os.path.join(IMG_DIR, fn), 'rb') as f:
                    self.old_hash.setdefault(hashlib.sha256(f.read()).hexdigest(), fn)
                if '/' not in fn:
                    self.old_by_page.setdefault(fn.split('_')[0], []).append(fn)

    def person(self, name):
        return self.names.get(name, name)

    def title_of(self, pid):
        if pid in self.titles:
            return self.titles[pid]
        p = self.api.page(pid, ok404=True)
        t = title_of_props(p.get('properties', {})) if p else ''
        self.titles[pid] = t or '페이지'
        return self.titles[pid]

    def next_order(self):
        self.order += 10
        return self.order

    # 그림: 블록 id 하나 = 파일 하나. 한 번 받은 그림은 다시 받지 않음(고친 그림 · 흐리게 한 그림 보존)
    def image_file(self, page_id, bid, url, n):
        fn = self.img_map.get(bid)
        if fn and os.path.exists(os.path.join(IMG_DIR, fn)):
            self.used_imgs.add(fn)
            return f'/notion/img/{fn}'
        if not url:
            return None
        if bid in self.review_imgs:  # 아직 확인 안 한 그림은 올리지 않음
            return None
        ext = os.path.splitext(urlparse(url).path)[1].lower()
        if ext not in ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg'):
            ext = '.png'
        # 블록 id 앞부분은 같은 시기에 만든 블록끼리 겹치므로 뒷부분으로 이름 짓기
        fn = f'{page_id}_{bid[-12:]}{ext}'
        if fn in self.img_map.values():
            fn = f'{page_id}_{bid}{ext}'
        path = os.path.join(self.tmp, fn)
        for attempt in range(4):
            try:
                r = requests.get(url, timeout=120)
                if r.status_code == 200:
                    with open(path, 'wb') as f:
                        f.write(r.content)
                    break
            except requests.RequestException:
                pass
            time.sleep(2 ** attempt)
        else:
            raise SyncError(f'그림을 못 받았어요: 블록 {bid}')
        if self.seed:  # 처음 한 번: 이미 사이트에 있는 그림과 짝 맞추기
            with open(path, 'rb') as f:
                h = hashlib.sha256(f.read()).hexdigest()
            own = [x for x in self.old_by_page.get(page_id, []) if re.match(rf'{page_id}_{n}\.', x)]
            if own:
                with open(os.path.join(IMG_DIR, own[0]), 'rb') as f:
                    if hashlib.sha256(f.read()).hexdigest() == h:
                        self.old_hash[h] = own[0]
            same = self.old_hash.get(h)
            if same is None:
                pos = [x for x in self.old_by_page.get(page_id, []) if re.match(rf'{page_id}_{n}\.', x)]
                same = pos[0] if pos and pos[0] not in self.img_map.values() else None
                if same:
                    self.seed_by_pos.append(bid)
            if same:
                os.remove(path)
                self.img_map[bid] = same
                self.used_imgs.add(same)
                return f'/notion/img/{same}'
            if self.old_by_page.get(page_id):  # 사이트에 일부러 뺀 그림일 수 있음
                os.remove(path)
                self.review_imgs.add(bid)
                return None
        self.new_imgs[fn] = path
        self.img_map[bid] = fn
        self.used_imgs.add(fn)
        return f'/notion/img/{fn}'

    def add_page(self, ctx, pid, title, parent, body, icon='', ds='', date='', end='', people=(), status='', order=None):
        if pid in self.pages:
            return
        self.titles[pid] = title
        self.pages[pid] = {
            'proj': ctx.proj, 'id': pid, 'title': title, 'icon': icon, 'parent': parent, 'ds': ds,
            'order': order, 'date': date, 'end': end, 'people': list(people), 'status': status, 'body': body,
        }

    def old_body(self, pid):
        """지난번에 이 스크립트가 쓴 글 본문 (id → 본문)"""
        if self._old_bodies is None:
            self._old_bodies = {}
            for proj in (self.cfg.get('프로젝트') or {}):
                for dirpath, _, fns in os.walk(os.path.join(CONTENT, proj)):
                    for fn in fns:
                        if not fn.endswith('.md'):
                            continue
                        with open(os.path.join(dirpath, fn), encoding='utf-8') as f:
                            raw = f.read()
                        end = raw.find('\n---', 4)
                        if not raw.startswith('---\n') or end < 0:
                            continue
                        meta = yaml.safe_load(raw[4:end]) or {}
                        if meta.get('형식') == 'html' and meta.get('id'):
                            self._old_bodies[str(meta['id'])] = raw[end + 4:].strip()
        return self._old_bodies.get(pid)

    def render_page(self, ctx, pid, edited=''):
        """본문 HTML. 노션에서 안 바뀐 글은 지난번 본문을 그대로 쓰고 하위 페이지 · DB 만 다시 확인"""
        prev = self.prev.get(pid) or {}
        old = self.old_body(pid) if edited and prev.get('수정') == edited else None
        if old is not None and any(f'/notion/img/{fn}' in old for fn in self.shared_imgs):
            old = None  # 겹친 그림 파일을 쓰던 글은 다시 읽기
        self.kid_stack.append([])
        if old is not None:
            self.reused += 1
            for k in prev.get('하위', []):
                if k[0] == 'p':
                    self.child_page(ctx, k[1], pid)
                else:
                    self.child_database(ctx, {'id': k[1], 'child_database': {'title': k[2]}}, pid)
            body = old
        else:
            body = Renderer(self, ctx, pid).blocks(self.api.children(pid))
        kids = self.kid_stack.pop()
        if edited and not (pid in self.cur and not kids):
            self.cur[pid] = {'수정': edited, '하위': kids}
        n = len(self.cur)
        if n % 50 == 0:
            print(f'  … 글 {n}개 확인 (API {self.api.calls}번)', flush=True)
        return body

    def child_page(self, ctx, pid, parent):
        if pid in self.skip_pages:
            return
        if pid in self.pages:  # 이미 읽은 글: 하위 목록에만 적음
            if self.kid_stack:
                self.kid_stack[-1].append(['p', pid])
            return
        p = self.api.page(pid)
        if p.get('in_trash') or p.get('archived'):
            return
        if self.kid_stack:
            self.kid_stack[-1].append(['p', pid])
        title = title_of_props(p.get('properties', {}))
        order = self.next_order()
        self.pages[pid] = None  # 자리 맡기 (돌고 도는 링크 막기)
        body = self.render_page(ctx, pid, p.get('last_edited_time', ''))
        del self.pages[pid]
        self.add_page(ctx, pid, title, parent, body, icon=page_icon(p), order=order)

    def child_database(self, ctx, b, parent):
        dbid = nid(b['id'])
        title = b['child_database'].get('title') or ''
        if self.kid_stack:
            self.kid_stack[-1].append(['d', dbid, title])
        db = self.api.database(dbid)
        if not db:  # 연결된 보기(원본이 다른 곳) → 원본 DB 묶음 설정으로 보여 줌
            self.embeds.add(dbid)
            return f'<div class="n-db" data-ds="{dbid}"><div class="n-db-t">{esc(title)}</div></div>'
        sources = db.get('data_sources') or []
        title = plain(db.get('title')) or title
        ds_show = nid(sources[0]['id']) if len(sources) == 1 else dbid
        self.embeds.add(ds_show)
        embed = f'<div class="n-db" data-ds="{ds_show}"><div class="n-db-t">{esc(title)}</div></div>'
        for src in sources:
            self.ds_names[nid(src['id'])] = src.get('name') or title
            self.rows(ctx, nid(src['id']), parent)
        if db.get('is_inline', True):
            return embed
        # 전체 페이지 DB → 글 하나로 만들고 링크
        pid = ds_show  # 지난번처럼 데이터 소스 id 를 글 id 로 (링크 유지)
        self.add_page(ctx, pid, clean_title(title), parent, embed, icon=page_icon(db), order=self.next_order())
        return f'<p><a class="n-page" href="#{ctx.proj}/n/{pid}">{esc(clean_title(title))}</a></p>'

    def rows(self, ctx, dsid, parent):
        for p in self.api.query(dsid):
            pid = nid(p['id'])
            if pid in self.skip_pages or p.get('in_trash') or p.get('archived'):
                continue
            if pid in self.pages or pid in self.skipped_rows:  # 같은 DB 가 두 번 보일 때 (두 번째는 건너뜀)
                continue
            props = p.get('properties', {})
            title = title_of_props(props).strip()
            date, end, people, status = prop_values(props, self)
            m = _TITLE_DATE.search(title)
            if m:  # 제목 끝 (월.일) → 날짜 칸
                title = title[:m.start()].rstrip()
                if not date:
                    year = (p.get('created_time') or '')[:4] or time.strftime('%Y')
                    date = f'{year}-{int(m.group(1)):02d}-{int(m.group(2)):02d}'
                    if m.group(3):
                        end = f'{year}-{int(m.group(3)):02d}-{int(m.group(4)):02d}'
            self.titles[pid] = title
            body = self.render_page(ctx, pid, p.get('last_edited_time', ''))
            empty = not re.sub(r'<p></p>|\s', '', body)
            if empty and (title in ('', '새 페이지', 'Untitled', '제목 없음') or len(title) <= 2):
                self.skipped_rows.append(pid)  # 빈 행
                continue
            self.add_page(ctx, pid, title, parent, body, icon=page_icon(p), ds=dsid,
                          date=date, end=end, people=people, status=status)

    def run_project(self, proj, root):
        ctx = Ctx(self, proj)
        self.roots.add(root)
        p = self.api.page(root)
        title = title_of_props(p.get('properties', {}))
        body = self.render_page(ctx, root, p.get('last_edited_time', ''))
        self.add_page(ctx, root, title, '', body, icon=page_icon(p), order=0)

    def run_advanced(self, proj, root, order):
        """고도화 문서 첫 페이지와 그 아래 글 (팀 프로젝트 기록과 따로 보관)"""
        if root in self.pages or root in self.skip_pages:
            return
        ctx = Ctx(self, proj)
        self.adv_roots.add(root)
        p = self.api.page(root)
        title = title_of_props(p.get('properties', {}))
        self.pages[root] = None  # 자리 맡기
        body = self.render_page(ctx, root, p.get('last_edited_time', ''))
        del self.pages[root]
        self.add_page(ctx, root, title, '', body, icon=page_icon(p), order=order)

    # ── 파일로 쓰기 ──
    def files(self):
        """글 → {상대 경로: 내용}"""
        by_id = self.pages
        out = {}

        def path_of(pid, seen=()):
            e = by_id[pid]
            if pid in self.adv_roots:  # 고도화 문서는 프로젝트 폴더 아래 고도화/ 에 따로
                return f'{e["proj"]}/{ADV_DIR}/{safe_name(e["title"])}.md'
            if pid in self.roots:  # 첫 페이지 아래 글은 프로젝트 폴더 바로 아래 (지난번 배치 유지)
                return f'{e["proj"]}/{safe_name(e["title"])}.md'
            name = safe_name(e['title'])
            if e['ds'] and e['date']:
                name = f'{e["date"]} {name}'
            parent = e['parent']
            if e['ds']:
                folder = safe_name(self.ds_names.get(e['ds'], e['ds']))
                base = (e['proj'] if parent in self.roots else path_of(parent, seen + (pid,))[:-3]) \
                    if parent in by_id and parent not in seen else e['proj']
                return f'{base}/{folder}/{name}.md'
            if parent in self.roots:
                return f'{e["proj"]}/{name}.md'
            if parent in by_id and parent not in seen:
                return f'{path_of(parent, seen + (pid,))[:-3]}/{name}.md'
            return f'{e["proj"]}/{name}.md'

        for pid, e in by_id.items():
            meta = {'id': pid, '제목': e['title'], '아이콘': e['icon'], '상위_페이지_id': e['parent'],
                    '데이터베이스_id': e['ds'], '순서': e['order'], '날짜': e['date'], '종료일': e['end'],
                    '담당자': e['people'], '진행_상태': e['status'], '형식': 'html'}
            e['title'] = redact(e['title'], self.redacted, self.keep, self.hide)
            meta['제목'] = e['title']
            body = redact(e['body'], self.redacted, self.keep, self.hide)
            text = dump_front(meta) + '\n\n' + body.strip() + '\n'
            rel = path_of(pid)
            k = 2
            stem = rel[:-3]
            while rel in out:
                rel = f'{stem} ({k}).md'
                k += 1
            out[rel] = text
        return out


def image_files():
    """notion/img/ 아래 그림 파일 (하위 폴더 포함, 상대 경로)"""
    out = []
    for dirpath, _, fns in os.walk(IMG_DIR):
        for fn in fns:
            out.append(os.path.relpath(os.path.join(dirpath, fn), IMG_DIR).replace(os.sep, '/'))
    return sorted(out)


def existing_files(projects):
    out = {}
    for proj in projects:
        base = os.path.join(CONTENT, proj)
        for dirpath, _, fns in os.walk(base):
            for fn in fns:
                if fn.endswith('.md'):
                    full = os.path.join(dirpath, fn)
                    out[os.path.relpath(full, CONTENT).replace(os.sep, '/')] = full
    return out


def main():
    token = os.environ.get('NOTION_TOKEN', '').strip()
    if not token:
        sys.exit('NOTION_TOKEN 이 없어요')
    with open(CFG_PATH, encoding='utf-8') as f:
        cfg = yaml.safe_load(f) or {}
    state = {}
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH, encoding='utf-8') as f:
            state = json.load(f)
    projects = {k: nid(v) for k, v in (cfg.get('프로젝트') or {}).items()}

    api = Notion(token)
    sync = Sync(api, cfg, state)
    blocked = [proj for proj, root in projects.items() if not api.page(root, ok404=True)]
    if blocked:  # 먼저 모든 첫 페이지를 읽을 수 있는지 확인
        sys.exit('멈춤 (아무것도 바꾸지 않음): 노션 연결(통합)이 이 프로젝트 첫 페이지를 못 읽어요: '
                 + ', '.join(blocked) + '. 노션 페이지 오른쪽 위 ··· → 연결에서 통합을 추가해 주세요.')
    adv = {proj: [nid(x) for x in (ids or [])] for proj, ids in (cfg.get('고도화') or {}).items() if proj in projects}
    adv_blocked = {}  # 못 읽은 고도화 첫 페이지: 건너뛰고 그 프로젝트의 고도화 글은 지우지 않음
    for proj, ids in adv.items():
        for root in ids:
            if not api.page(root, ok404=True):
                adv_blocked.setdefault(proj, []).append(root)
    for proj, ids in adv_blocked.items():
        print(f'고도화 건너뜀 ({proj}): 노션 연결(통합)이 이 페이지를 못 읽어요: {", ".join(ids)}', flush=True)
    try:
        for proj, root in projects.items():
            sync.run_project(proj, root)
        for proj, ids in adv.items():
            for i, root in enumerate(ids):
                if root not in adv_blocked.get(proj, []):
                    sync.run_advanced(proj, root, order=i + 1)
    except SyncError as e:
        sys.exit(f'멈춤 (아무것도 바꾸지 않음): {e}')

    files = sync.files()
    old = existing_files(projects)
    for proj in adv_blocked:  # 못 읽은 고도화 글은 지우지 않음
        old = {rel: full for rel, full in old.items() if not rel.startswith(f'{proj}/{ADV_DIR}/')}
    if old and len(files) < len(old) * MIN_KEEP_RATIO:
        sys.exit(f'멈춤 (아무것도 바꾸지 않음): 읽은 글 {len(files)}개가 지금 있는 글 {len(old)}개의 '
                 f'{int(MIN_KEEP_RATIO * 100)}%보다 적어요. 노션 연결이나 권한을 확인해 주세요.')

    def refs():
        out = set()
        for proj in projects:
            for dirpath, _, fns in os.walk(os.path.join(CONTENT, proj)):
                for fn in fns:
                    with open(os.path.join(dirpath, fn), encoding='utf-8') as f:
                        out.update(re.findall(r'/notion/img/([^"\')\s]+)', f.read()))
        return out
    referenced_before = refs() | set(state.get('그림', {}).values())

    gone = [rel for rel in old if rel not in files]
    # 같은 노션 id 가 새 이름으로 있으면 '이름 바뀜' (내용은 그대로라 지우는 게 아님), 없으면 '노션에서 없어짐'
    new_by_id = {}
    for rel, text in files.items():
        m = re.search(r'^id: (\S+)', text, re.M)
        if m:
            new_by_id[m.group(1).strip("'\"")] = rel
    really_gone = []
    for rel in gone:
        with open(old[rel], encoding='utf-8') as f:
            m = re.search(r'^id: (\S+)', f.read(), re.M)
        pid = m.group(1).strip("'\"") if m else ''
        if pid not in new_by_id:
            really_gone.append((rel, pid))
    print(f'이름 바뀐 글 {len(gone) - len(really_gone)}개 · 노션에서 없어진 글 {len(really_gone)}개')
    if len(really_gone) > MAX_DELETE and os.environ.get('ALLOW_BIG_DELETE') != '1':
        for rel, pid in really_gone:
            print(f'  - {rel}  →  노션에서 없어짐 ({pid})')
        sys.exit(f'멈춤 (아무것도 바꾸지 않음): 노션에서 없어진 글 {len(really_gone)}개가 한 번에 지워질 뻔했어요 (한도 {MAX_DELETE}개). '
                 '노션에서 정말 지운 게 맞으면 Actions 에서 [노션 백업] 을 직접 실행하고 "많이 지워도 됨" 을 켜 주세요.')

    # 쓰기
    wrote = changed = 0
    for rel, text in files.items():
        full = os.path.join(CONTENT, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        cur = None
        if os.path.exists(full):
            with open(full, encoding='utf-8') as f:
                cur = f.read()
        if cur != text:
            with open(full, 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
            changed += 1
        wrote += 1
    removed = 0
    for rel, full in old.items():
        if rel not in files:
            os.remove(full)
            removed += 1
    for proj in projects:  # 빈 폴더 정리
        for dirpath, dirs, fns in sorted(os.walk(os.path.join(CONTENT, proj)), key=lambda x: -len(x[0])):
            if not os.listdir(dirpath):
                os.rmdir(dirpath)

    os.makedirs(IMG_DIR, exist_ok=True)
    for fn, path in sync.new_imgs.items():
        shutil.move(path, os.path.join(IMG_DIR, fn))
    shutil.rmtree(sync.tmp, ignore_errors=True)
    img_removed = 0
    referenced = refs()
    for fn in image_files():  # 노션 백업이 쓰던 그림만 지움 (다른 그림은 그대로)
        if fn not in referenced and fn in referenced_before:
            os.remove(os.path.join(IMG_DIR, fn))
            img_removed += 1
    state['그림'] = {k: v for k, v in sorted(sync.img_map.items()) if v in referenced}
    state['확인할_그림'] = sorted(sync.review_imgs)
    state['페이지'] = dict(sorted(sync.cur.items()))
    with open(STATE_PATH, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(state, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')

    summary = [
        f'노션 API 호출 {api.calls}번 (안 바뀐 글 {sync.reused}개는 다시 안 읽음)',
        f'글 {wrote}개 (바뀜 {changed} · 지움 {removed})',
        f'새 그림 {len(sync.new_imgs)}개 · 지운 그림 {img_removed}개',
        f'건너뛴 빈 행 {len(sync.skipped_rows)}개 · 제외한 그림 {len(sync.skipped_imgs)}개 · 확인 기다리는 그림 {len(sync.review_imgs)}개'
        + (f' · 위치로 짝 맞춘 그림 {len(sync.seed_by_pos)}개' if sync.seed else ''),
        f'가린 곳: {sync.redacted or "없음"}',
        f'고도화 첫 페이지 {len(sync.adv_roots)}개 읽음'
        + (f' · 못 읽어서 건너뜀 {sum(len(v) for v in adv_blocked.values())}개 (노션 연결 확인 필요)' if adv_blocked else ''),
    ]
    known = set()
    for proj in projects:
        pf = os.path.join(ROOT, 'content', 'projects', f'{proj}.md')
        if os.path.exists(pf):
            with open(pf, encoding='utf-8') as f:
                known.update(re.findall(r'[0-9a-f]{32}', f.read()))
    rows_ds = {e['ds'] for e in sync.pages.values() if e['ds']}
    missing = sorted(x for x in sync.embeds if x not in known and x not in rows_ds)
    if missing:
        summary.append('사이트에 연결 안 된 DB (content/projects 의 DB_묶음에 추가 필요): ' + ', '.join(missing))
    if sync.unknown:
        summary.append(f'모르는 블록 종류: {sync.unknown}')
    print('\n'.join(summary))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as f:
            f.write('### 노션 백업\n\n' + '\n'.join(f'- {x}' for x in summary) + '\n')


if __name__ == '__main__':
    main()
