# 팀 사이트 (kwu-kdt-ai.github.io)

https://kwu-kdt-ai.github.io

## 글 고치는 곳: `content/` 폴더

| 고칠 내용 | 파일 |
| --- | --- |
| 첫 화면 (과정 이름 · 과정 정보 · 팀원 · 기술 스택 · 맨 아래 글) | `content/home.md` |
| 프로젝트 소개 화면 (제목 · 버튼 · 성과 · 한눈에 보기) | `content/projects/프로젝트이름.md` |
| 노션 기록 글 하나하나 | `content/notion/프로젝트이름/…/글 제목.md` |
| README 탭 | `content/readme/프로젝트이름.md` |

### 고치는 방법 (GitHub 웹에서)

1. 위 폴더에서 고칠 파일 열기
2. 연필 아이콘(Edit) 누르고 내용 고치기
3. **Commit changes** 누르기
4. 1~2분 뒤 사이트에 반영 (Actions 탭에서 진행 상황 확인)

### 파일 모양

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
- 본문 중간의 `<div …>` 같은 HTML 부분은 노션 모양(콜아웃 · 토글 · 탭 등)을 그대로 옮긴 것. 안의 글자만 고치기
- `형식: html` 이 있는 글은 본문 전체가 HTML

### 새 글 추가

- 같은 폴더의 다른 글을 복사해서 새 파일 만들기
- `id` 는 다른 글과 겹치지 않는 아무 영문 · 숫자로 바꾸기 (예: `new-2026-12-18-meeting`)
- `상위_페이지_id` 에 올릴 위치(부모 글의 id) 적기

### 사진

- `notion/img/` 에 올리고 본문에 `![](/notion/img/파일이름.png)`

## 고치지 않는 파일 (자동으로 다시 만들어짐)

- `index.html`, `notion/*.html`, `notion/index.json`, `readme/*.html`

## 디자인 바꾸는 곳

- `templates/index.html`: 화면 모양 틀 하나
- `tools/build.py`: 글 파일을 틀에 끼워 사이트 파일을 만드는 도구 (`python tools/build.py`)
