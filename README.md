# content_board — 콘텐츠 제작 보드

이슈 개인 SNS · 자녀 인스타 두 트랙의 콘텐츠를 글감 → 기획 → 초안 → 제작완료 → 발행완료까지 한 화면에서 관리하는 보드입니다.

- 라이브: https://sionfafa.github.io/content_board/
- 잠금: 비밀번호를 입력해야 콘텐츠·글감이 표시됩니다 (Supabase Auth). 데이터는 RLS로 `anon` 접근이 차단되어 있습니다.
- 데이터: Supabase 프로젝트 `content-board`(서울 리전)의 `contents`(제작 보드) · `ideas`(글감함) 테이블
- 이미지: Supabase Storage의 **비공개** 버킷 `content-images` (로그인한 사용자만 읽기/쓰기). `contents.images`(jsonb)에 `[{"path": "...", "name": "..."}]` 형태로 저장하고, 화면에서는 access_token으로 받아 Blob URL로 렌더링합니다. 잠긴 상태에서는 이미지가 노출되지 않습니다.

## 화면

- **현황 카드 3개**: `전체 콘텐츠` / `진행 중`(기획·초안) / `완료`(제작완료·발행완료). 카드를 누르면 제작 보드 탭으로 넘어가며 해당 묶음만 필터링됩니다.
- **제작 보드**: 상태 필터(전체·진행 중·완료·기획·초안·제작완료·발행완료), 카드 클릭 시 상세·수정·본문 복사·삭제. 이미지가 있으면 카드에 썸네일과 `🖼️ N장` 배지가 표시됩니다.
- **상세 모달**: 제목 아래 상태 버튼(💭 기획 / ✍️ 초안 / 🎬 제작완료 / ✅ 발행완료)으로 한 번에 상태 변경, 본문, 이미지 갤러리(클릭 시 라이트박스에서 크게 보기·`⬇ 저장`·←→ 이동).
- **글감·소재함**: 소재 한 줄 메모, 수정·삭제, "제작 보드로" 버튼으로 콘텐츠 초안 만들기
- **발행 캘린더**: 월간 달력에 발행 예정/완료 배지(기획·초안·제작완료·발행완료), 날짜 클릭 시 목록과 그 날짜로 새 콘텐츠 등록

탭은 한 번에 하나만 표시되며, 각 탭 전용 컨트롤(예: 제작 보드의 상태 필터)은 그 탭에서만 보입니다. 여러 사람(여러 AI)이 동시에 고쳐도 되도록 15초 주기로 자동 동기화합니다.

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

## DB 참고

```sql
-- 상태값: 기획 / 초안 / 제작완료 / 발행완료 (check 제약 contents_status_check)
-- 이미지: contents.images jsonb not null default '[]'::jsonb
-- 버킷: content-images (private) + storage.objects RLS 정책 4종(authenticated 전용)
```
