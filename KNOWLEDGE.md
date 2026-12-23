# 새 블로그(구글 채널) 지식파일
갱신: 2026-12-23 · 관리: gamma

## 1. 한 줄 정의와 현재 단계

맑은소프트의 **구글 검색 전용** 블로그. 주제는 기존 블로그(blog.malgnsoft.com)와 겹쳐도 되고, **구글 노출만 이쪽으로 옮긴다.**
지금: 0차, 엔진 복제와 서버 설치 요청서 준비까지 끝남. 주소 확정(contents.malgnsoft.com). 블로그 이름 확정, 공개 글 묶음 확정, 서버 설치를 기다리는 중.

## 2. 확정 사실 (지어내지 말 것)

- 서버: 회사 자체 서버(기존 블로그와 같음). Rocky Linux 9.5 / Apache 2.4.62 / Resin 4.0.67
- 배포 방식: 기존 블로그와 같음. main push → GitHub Actions 빌드 → `deploy` 브랜치 → 서버가 git으로 당김
- 저장소: **공개**(서버가 자격증명 없이 받아가는 기존 방식 준용). 계정 tantan-max
- 서버 실행 계정: 기존 블로그와 같은 `blog` 계정을 재사용
- 기존 블로그의 구글 실적(2026-12-23 실측): 90일 노출·클릭 0, 사이트맵 102개 중 색인 0 — "크롤링됨-미색인" 위주, 기술 차단은 없음
- 사이트 주소: **`contents.malgnsoft.com`** (2026-12-23 마스터 확정)
- 블로그 이름: [미정] — 임시로 기존 이름 "맑은소프트 블로그" 유지
- 서버 폴더: `/home/contents` (감마 기본값, 마스터 이의 없으면 확정)
- 저장소 이름: `tantan-max/contents-blog` (감마 기본값, 생성 전이라 변경 가능)
- 글: **0편**. 기존 블로그에서 복사해 온 원고 98편·커버·다운로드 PDF·글감 목록은 2026-12-23 마스터 지시로 전부 삭제(원본은 `C:\job\project\malgnblog` 에 그대로 있다)

## 3. 결정과 이유

- 2026-12-23 기존 블로그는 구글에서만 빼고 다른 채널(네이버·다음)에는 남긴다 — 왜: 마스터 지시("노출 채널만 다르게") / 방법: 기존 블로그에 `<meta name="googlebot" content="noindex">`. robots.txt 차단은 쓰지 않는다(noindex를 못 읽어 주소만 남는다)
- 2026-12-23 Search Console의 기존 속성은 noindex가 반영된 걸 확인한 뒤에 지운다 — 왜: 속성 삭제만으로는 구글에서 빠지지 않는다
- 2026-12-23 원고 98편을 전부 복사하되 1편만 공개 — 왜: 그대로 옮기면 기존 블로그와 같은 이유로 색인이 안 될 가능성이 크다. 글끼리 내부 링크가 촘촘해서 1편을 공개하면 연결된 글이 줄줄이 필요해진다 → 공개 묶음은 마스터가 확정
- 2026-12-23 주소 `contents.malgnsoft.com` 확정 → set-identity로 일괄 변경(162곳). 로컬 폴더 이름은 `C:\job\project\newblog` 그대로(사용 중이라 이름 변경 실패, 기능 영향 없음)

- 2026-12-23 관리자 비밀번호는 기본값 `gamma` 유지 — 왜: 마스터 판단("털어갈 것 없음") / 감수하는 것: 누구나 통계를 보거나 초기화(reset=1)할 수 있다. 글쓰기 토큰이 없어 원고는 못 건드린다 / 되돌리려면: 서버 `/home/contents/data/admin.pw` + Secret 동시 변경
- 2026-12-23 관리자 콘솔 글쓰기 미사용 → GitHub 토큰 미설치

- 2026-12-23 복사해 온 기본 콘텐츠 전부 삭제 — 왜: 마스터 지시. 새 블로그는 빈 상태에서 새 글로 시작 / 글이 없을 때 홈은 "첫 글을 준비하고 있습니다" 안내

## 4. 산출물 지도

- `C:\job\project\newblog\STATUS.md` — 진행 현황(단일 출처)
- `C:\job\project\newblog\CLAUDE.md` — 빌드·배포·콘텐츠 규칙
- `C:\job\project\newblog\docs\서버담당자-요청-가이드-gamma.md` — 마스터용: 서버 담당자에게 무엇을 어떻게 말할지
- `C:\job\project\newblog\deploy\서버담당자-설치가이드.md` — 서버 담당자에게 전달하는 기술 문서
- `C:\job\project\newblog\deploy\apache-blog.conf` · `C:\job\project\newblog\deploy\resin-blog.xml` — 함께 전달하는 설정 파일
- `C:\job\project\newblog\tools\set-identity.py` — 주소·폴더·저장소 확정 시 일괄 변경
- 집필 기준·사실·제품 시트는 기존 블로그의 정본을 함께 쓴다(사본 없음): `C:\job\project\malgnblog\_writing-guide.md` · `_facts.md` · `_product-lms.md` · `_product-wecandeo.md`
- 구글 스팸 방지 규칙 정본: `C:\Users\tantan\.claude\knowledge\blog\google-spam-guard.md`

## 5. 금지·주의

- 기존 블로그(`C:\job\project\malgnblog`)의 서버 폴더 `/home/blog`, cron `/etc/cron.d/malgnblog`, 로그 `blog.*.log` 와 이름이 겹치면 안 된다
- 비밀번호는 기본값 `gamma`(마스터 결정). 나중에 글쓰기 토큰을 넣게 되면 그때는 반드시 교체
- JSP를 고친 배포는 `server/WEB-INF/web.xml` 의 `deployRev` 를 함께 올린다(안 올리면 서버가 옛 컴파일본을 쓴다)
- `C:\job\project\agent-training\bench\` · `inputs\keys\` 경로는 적지 않는다 (전역 원칙)
