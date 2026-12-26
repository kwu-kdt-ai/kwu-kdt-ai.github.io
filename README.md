# 🗂️ 팀 프로젝트 소개와 노션 기록을 한곳에 모아 보여 주는 정적 사이트

> **K-디지털 트레이닝 팀 프로젝트(서울 바이크 · 졸음 가드)의 개요 · README · 노션 기록을 글 파일만 고치면 자동으로 다시 만들어 주는 사이트**

- **사이트 주소**: [kwu-kdt-ai.github.io ↗](https://kwu-kdt-ai.github.io)
- **조직 GitHub**: [github.com/kwu-kdt-ai ↗](https://github.com/kwu-kdt-ai)
- **기술**: Python-Markdown · PyYAML · GitHub Actions · GitHub Pages

---

# 사이트 구성

| 화면 | 내용 |
| --- | --- |
| 홈 | 과정 이름 · 팀원 · 프로젝트 카드 |
| 프로젝트 › 개요 | 소개 · 기간 · 팀원 · 링크, 배경 · 핵심 기능 · 기술 · 성과 |
| 프로젝트 › README | 프로젝트 저장소 README (파일 하나 = 탭 하나) |
| 프로젝트 › 노션 기록 | 노션 페이지 · 표 · 달력 (담당자 고르기, 폰에서는 날짜별 목록) |
| 프로젝트 › 고도화 | 팀 프로젝트 이후 고도화 문서 (노션 AI 페이지 아래, 백업된 글이 있을 때만 보임) |

# 동작 방식

**글 파일 고치기** (`content/`) → **GitHub Actions 자동 실행** (`tools/build.py` + `templates/index.html`) → **사이트 파일 다시 만들기** (`index.html` · `notion/` · `readme/`) → **GitHub Pages 배포**

- 자동 실행 설정: `.github/workflows/build.yml` (워크플로 이름 "사이트 다시 만들기")
- `content/` · `templates/` · `tools/` 가 바뀌어 main에 올라가면 실행

---

# ✏️ 글 고치기

## 고치는 곳: `content/` 폴더

| 고칠 내용 | 파일 |
| --- | --- |
| 첫 화면 (과정 이름 · 팀 GitHub 주소 · 팀원) | `content/home.md` |
| 프로젝트 화면 (소개 · 기간 · 팀원 · 링크 · 개요 탭) | `content/projects/프로젝트이름.md` |
| 노션 기록 글 하나하나 | `content/notion/프로젝트이름/…/글 제목.md` |
| 고도화 글 하나하나 | `content/notion/프로젝트이름/고도화/…/글 제목.md` |
| README 탭 (파일 하나 = 탭 하나) | `content/readme/프로젝트이름/순서 탭이름.md` |

## 고치는 순서 (GitHub 웹에서)

**고칠 파일 열기** → **연필 아이콘(Edit) 누르고 내용 고치기** → **Commit changes 누르기** → **1~2분 뒤 사이트에 반영**

- 진행 상황: 저장소의 **Actions** 탭에서 확인

## 파일 모양

```
---
제목: 글 제목
담당자: [장수연]
진행_상태: 완료
---

## 소제목

- 내용
```

- `---` 사이: 제목 · 날짜 · 담당자 같은 정보 (`id` 는 고치지 않기)
- `---` 아래: 본문, 마크다운으로 쓰기 (`## 소제목`, `- 목록`, `**굵게**`, `| 표 |`)
- 본문 중간의 `<div …>` 같은 HTML 부분: 노션 모양(콜아웃 · 토글 · 탭 등)을 그대로 옮긴 것, 안의 글자만 고치기
- `형식: html` 이 있는 글: 본문 전체가 HTML

<details>
<summary><b>📁 프로젝트 파일</b> (<code>content/projects/프로젝트이름.md</code>)</summary>

- `---` 사이: `제목`(한 줄 소개) · `기간` · `팀원`(팀장은 `팀장: true`, 사이트에는 항상 이름 가나다순) · `깃허브` · `버튼`
- `고도화_첫_페이지_id`: 고도화 탭에 보일 노션 고도화 문서 첫 페이지 id 목록 (`tools/notion_sync.yml` 의 `고도화` 와 같게)
- `버튼`: `글자` · `주소` 한 쌍씩, 사이트에는 밑줄 글자 + ↗ 링크로 표시
- `---` 아래: 개요 탭 본문 (`## 개요` · `## 배경` · `## 핵심 기능` · `## 기술` · `## 성과`)
- 번호 단계: ```` ```흐름 ```` 블록 안에 한 줄에 한 단계, `단계 이름 | 한 줄 설명`

````
```흐름
폰 1차 판정 | ML Kit로 눈 감김 · 고개 숙임 실시간 감지
서버 2차 판정 | EAR + CNN 재확인
단계별 경고 | 화면 · 음성 경고
```
````

</details>

<details>
<summary><b>📁 README 파일</b> (<code>content/readme/프로젝트이름/</code>)</summary>

- `---` 사이: `탭`(탭 이름) · `순서`(탭 순서) · `주소`(영문 · 숫자, 예: `server`)
- 탭이 하나뿐이면 탭 버튼 없이 바로 보임

</details>

<details>
<summary><b>📁 노션 기록 글</b> (<code>content/notion/프로젝트이름/</code>)</summary>

- 표 · 달력 글: `날짜` · `종료일` · `담당자` · `진행_상태` 로 표 · 달력 · 목록에 표시
- `진행_상태`: `일정`(빨강) · `진행 중`(파랑) · `완료`(초록) · `시작 전`(회색)
- 모든 팀원이 담당이면 담당자에 `전체`

</details>

<details>
<summary><b>📁 새 글 추가</b></summary>

- 같은 폴더의 다른 글을 복사해서 새 파일 만들기
- `id` 는 다른 글과 겹치지 않는 아무 영문 · 숫자로 바꾸기 (예: `new-2026-12-18-meeting`)
- `상위_페이지_id` 에 올릴 위치(부모 글의 id) 적기

</details>

<details>
<summary><b>📁 사진</b></summary>

- `notion/img/` 에 올리고 본문에 `![](/notion/img/파일이름.png)`

</details>

---

# 🛠️ 파일 구조

```
content/      글 파일 (여기만 고치기)
├─ home.md
├─ projects/  프로젝트 개요
├─ readme/    README 탭
└─ notion/    노션 기록
templates/    화면 모양 틀 (index.html 하나)
tools/        build.py: 글 파일을 틀에 끼워 사이트 파일 만들기
assets/       로고 · 프로젝트 아이콘
index.html · notion/ · readme/   자동으로 만들어지는 사이트 파일
```

| 구분 | 파일 |
| --- | --- |
| 고치지 않는 파일 (자동으로 다시 만들어짐) | `index.html`, `notion/*.html`, `notion/index.json`, `readme/` 폴더 전체 |
| 디자인 바꾸는 곳 | `templates/index.html` (화면 모양 틀 하나) |
| 사이트 만드는 도구 | `tools/build.py` (내 컴퓨터에서 직접: `python tools/build.py`) |
