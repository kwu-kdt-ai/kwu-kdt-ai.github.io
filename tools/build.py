"""팀 사이트 만들기: content/ 의 글 파일 + templates/index.html → 사이트 파일.

    python tools/build.py

만드는 파일 (직접 고치지 마세요, 매번 다시 만들어져요)
  index.html, notion/index.json, notion/<id>.html, readme/<프로젝트>.html
"""
import json
from html import escape
import os
import re
import sys

import xml.etree.ElementTree as etree

import markdown
import yaml
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content')
MD_EXT = ['tables', 'fenced_code']


class _Tidy(Treeprocessor):
    """마크다운으로 쓴 부분만 사이트 모양에 맞게 다듬기 (그대로 둔 HTML 은 건드리지 않음)."""
    notion = False

    def run(self, root):
        for parent in list(root.iter()):
            for i, el in enumerate(list(parent)):
                if el.tag == 'img':
                    el.set('loading', 'lazy')
                if not self.notion:
                    continue
                kids = list(el)
                # 그림 한 줄(![설명](주소)) → 사진 칸
                if el.tag == 'p' and len(kids) == 1 and kids[0].tag == 'img' \
                        and not (el.text or '').strip() and not (kids[0].tail or '').strip():
                    el.tag = 'figure'
                    el.set('class', 'n-img')
                    kids[0].tail = None
                # 표 → 옆으로 밀어 볼 수 있게 감싸기
                if el.tag == 'table':
                    wrap = etree.Element('div', {'class': 'n-tw'})
                    wrap.tail, el.tail = el.tail, None
                    el.set('class', 'n-table')
                    parent.remove(el)
                    wrap.append(el)
                    parent.insert(i, wrap)


class _TidyExt(Extension):
    def __init__(self, notion):
        super().__init__()
        self.notion_mode = notion

    def extendMarkdown(self, md):
        t = _Tidy(md)
        t.notion = self.notion_mode
        md.treeprocessors.register(t, 'site_tidy', 0)


def md_to_html(text, notion=False):
    html = markdown.markdown(text, extensions=MD_EXT + [_TidyExt(notion)], output_format='html')
    return re.sub(r'<p>(<embed [^>]*>)</p>', r'\1', html)


def notion_html(text):
    return md_to_html(text, notion=True)


def read_md(path):
    """앞머리(--- ... ---)와 본문을 나눠 읽기."""
    with open(path, encoding='utf-8') as f:
        raw = f.read().replace('\r\n', '\n')
    meta, body = {}, raw
    if raw.startswith('---\n'):
        end = raw.find('\n---', 4)
        if end < 0:
            sys.exit(f'앞머리 끝(---)이 없어요: {path}')
        try:
            meta = yaml.safe_load(raw[4:end]) or {}
        except yaml.YAMLError as e:
            sys.exit(f'앞머리 형식 오류: {path}\n{e}')
        body = raw[end + 4:]
        if body.startswith('\n'):
            body = body[1:]
    return meta, body


def s(v):
    """YAML 이 날짜 · 숫자로 읽은 값을 글자로."""
    if v is None:
        return ''
    return str(v)


def sections(body):
    """'## 제목' + '- 항목' 묶음 → [[제목, [항목...]]]"""
    out = []
    for line in body.split('\n'):
        line = line.rstrip()
        if line.startswith('## '):
            out.append([line[3:].strip(), []])
        elif re.match(r'^\s*[-*] ', line) and out:
            out[-1][1].append(re.sub(r'^\s*[-*] ', '', line).strip())
    return out


def load_site():
    home, _ = read_md(os.path.join(CONTENT, 'home.md'))
    site = {
        'course': s(home['과정명']),
        'eyebrow': s(home.get('과정명_위_작은_글씨')),
        'info': [[s(k), s(v)] for x in home.get('과정_정보', []) for k, v in x.items()],
        'team': [[s(m['이름']), s(m['깃허브'])] for m in home.get('팀원', [])],
        'colors': {s(k): [s(v['배경']), s(v['글자'])] for k, v in home.get('담당자_색', {}).items()},
        'status_colors': {s(k): [s(v['배경']), s(v['글자'])] for k, v in home.get('진행_상태_색', {}).items()},
        'stack': [[s(k), [s(t) for t in v]] for x in home.get('기술_스택', []) for k, v in x.items()],
        'footer': s(home.get('맨_아래_글')),
        'projects': {}, 'dsname': {}, 'dsalias': {},
    }
    pdir = os.path.join(CONTENT, 'projects')
    projs = []
    for fn in os.listdir(pdir):
        if fn.endswith('.md'):
            meta, body = read_md(os.path.join(pdir, fn))
            projs.append((meta.get('순서', 99), fn[:-3], meta, body))
    for _, key, m, body in sorted(projs):
        btns = [[s(b['글자']), s(b['주소'])] + ([1] if b.get('강조') else []) for b in m.get('버튼', [])]
        site['projects'][key] = {
            'root': s(m['노션_첫_페이지_id']),
            'title': s(m.get('제목')), 'period': s(m.get('기간')),
            'card': s(m.get('카드_설명')), 'meta': s(m.get('카드_아래_글')), 'tech': s(m.get('카드_기술')),
            'gh': s(m.get('깃허브')), 'btns': btns,
            'kpi': [{'v': s(k['값']), 'l': s(k['설명']), 'bar': k.get('막대'), 'before': k.get('막대_이전')} for k in m.get('성과', [])],
            'flow': [[s(f['단계']), s(f.get('설명'))] for f in m.get('서비스_흐름', [])],
            'flow_note': s(m.get('흐름_아래_글')),
            'ov': sections(body),
            'db': [[s(d['id']), s(d['이름'])] for d in m.get('업무_DB', [])],
            'cal': [s(x) for x in m.get('일정_DB_id', [])],
        }
        for d in m.get('DB_이름', []):
            site['dsname'][s(d['id'])] = s(d['이름'])
        for a in m.get('DB_묶음', []):
            site['dsalias'][s(a['id'])] = [[s(x['id']), s(x['이름'])] for x in a['보여줄_DB']]
    return site


def load_notion():
    index, pages = {}, {}
    ndir = os.path.join(CONTENT, 'notion')
    files = []
    for proj in sorted(os.listdir(ndir)):
        for dirpath, _, fns in os.walk(os.path.join(ndir, proj)):
            files += [(proj, os.path.join(dirpath, fn)) for fn in sorted(fns) if fn.endswith('.md')]
    for proj, path in files:
        fn = os.path.relpath(path, ndir)
        m, body = read_md(path)
        pid = s(m.get('id'))
        if not pid:
            sys.exit(f'id 가 없어요: {fn}')
        if pid in index:
            sys.exit(f'id 가 겹쳐요: {fn}')
        if not body.strip():
            html = ''
        elif m.get('형식') == 'html':  # 노션에서 옮긴 그대로 둔 글
            html = body
        else:
            html = notion_html(body)
        index[pid] = {
            'p': proj, 't': s(m.get('제목')), 'i': s(m.get('아이콘')), 'parent': s(m.get('상위_페이지_id')),
            'ds': s(m.get('데이터베이스_id')), 'o': int(m['순서']) if m.get('순서') is not None else 999,
            'd': s(m.get('날짜')), 'e': s(m.get('종료일')), 'w': [s(x) for x in (m.get('담당자') or [])],
            's': s(m.get('진행_상태')), 'n': bool(html),
        }
        pages[pid] = html
    return dict(sorted(index.items())), pages


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    site = load_site()
    with open(os.path.join(ROOT, 'templates', 'index.html'), encoding='utf-8') as f:
        tpl = f.read()
    data = json.dumps(site, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    page = tpl.replace('/*SITE_DATA*/{}', data)
    page = page.replace('__COURSE__', escape(site['course']))
    page = page.replace('__FOOTER__', '<br>'.join(escape(x) for x in site['footer'].strip().split('\n')))
    write('index.html', page)

    index, pages = load_notion()
    write('notion/index.json', json.dumps(index, ensure_ascii=False, separators=(',', ':')))
    keep = set()
    for pid, html in pages.items():
        write(f'notion/{pid}.html', html)
        keep.add(f'{pid}.html')
    for fn in os.listdir(os.path.join(ROOT, 'notion')):  # 지운 글의 옛 파일 정리
        if fn.endswith('.html') and fn not in keep:
            os.remove(os.path.join(ROOT, 'notion', fn))

    rdir = os.path.join(CONTENT, 'readme')
    for fn in os.listdir(rdir):
        if fn.endswith('.md'):
            _, body = read_md(os.path.join(rdir, fn))
            write(f'readme/{fn[:-3]}.html', md_to_html(body))
    print(f'완료: 프로젝트 {len(site["projects"])}개, 노션 글 {len(index)}개')


if __name__ == '__main__':
    main()
