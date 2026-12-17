# content_board — 콘텐츠 제작 보드

이슈 개인 SNS · 자녀 인스타 두 트랙의 콘텐츠를 글감 → 기획 → 초안 → 검토 → 발행까지 한 화면에서 관리하는 보드입니다.

- 라이브: https://sionfafa.github.io/content_board/
- 잠금: 비밀번호를 입력해야 콘텐츠·글감이 표시됩니다 (Supabase Auth). 데이터는 RLS로 `anon` 접근이 차단되어 있습니다.
- 데이터: Supabase 프로젝트 `content-board`(서울 리전)의 `contents`(제작 보드) · `ideas`(글감함) 테이블

## 화면

- **제작 보드**: 상태 필터(전체·기획·초안·검토·발행완료), 카드 클릭 시 상세·수정·본문 복사·삭제
- **글감·소재함**: 소재 한 줄 메모, 수정·삭제, "제작 보드로" 버튼으로 콘텐츠 초안 만들기
- **발행 캘린더**: 월간 달력에 발행 예정/완료 배지, 날짜 클릭 시 목록과 그 날짜로 새 콘텐츠 등록

여러 사람(여러 AI)이 동시에 고쳐도 되도록 15초 주기로 자동 동기화합니다.

## 파일

- `index.html` — 배포되는 화면 (생성물, 직접 고치지 않습니다)
- `template.html` — 화면 본문·스타일·스크립트 원본
- `build.py` — `template.html`에 디자인 CSS를 합쳐 `index.html`을 만듭니다

## 수정 방법

```bash
python3 build.py     # index.html 재생성
git add -A && git commit -m "..." && git push
```

푸시 후 GitHub Pages가 1분 안에 자동 반영합니다.
