# 새 블로그(구글 채널) — STATUS
갱신: 2026-12-23

## 진행 중
- 엔진 복제 완료(기존 blog.malgnsoft.com과 같은 빌드·배포·관리자 콘솔). 로컬 빌드 통과, 공개 글 1편
- 주소 **contents.malgnsoft.com** 확정·반영(12-23). 서버 폴더 `/home/contents` · 저장소 `tantan-max/contents-blog`

## 디자인 (2026-12-23)
- 새 테마 `_theme/contents.css`(종이색 바탕·먹색·짙은 초록, 선과 여백 중심) 적용, 좌우 배너 제거, 목차 오른쪽 고정
- 배포 경로 끝까지 실증: push → Actions → 서버 자동 갱신(HTTP 200) → 라이브가 deploy 브랜치와 바이트 일치

## 개통 점검 (2026-12-23, 감마 원격 점검)
- ✅ DNS(221.143.42.211, 기존 블로그와 같은 서버)·HTTPS(*.malgnsoft.com 와일드카드)·전 페이지 200·배포본 deploy 브랜치와 바이트 일치
- ✅ 조회수 수집 204·집계 기록 확인 · WEB-INF 403 · 443 기본 사이트 가로채기 없음 · 기존 블로그 정상
- ✅ [프로그램 갱신] 정상(12-23 재점검: fetch+reset 성공, 서버 = deploy c44fbb3). 담당자가 safe.directory 조치
- ➖ 관리자 비밀번호는 기본값 `gamma` 유지(마스터 결정 12-23). 저장소 Secret `BLOG_ADMIN_PW`=gamma 등록 완료 → 갱신 문제만 풀리면 자동 반영
- ✅ http→https 301(경로·쿼리 유지) 확인
- ⚠ 와일드카드 인증서 만료 2027-01-06(기존 블로그와 공용) — 갱신 일정 확인
- 글쓰기 토큰은 마스터 결정으로 두지 않음(콘솔 글쓰기 미사용)

## 다음 게이트 (순서대로)
1. 마스터: 블로그 이름 확정(지금은 "맑은소프트 블로그" 그대로)
2. 마스터: 공개할 글 묶음 확정(지금 1편 + 97편 draft). 내부 링크가 이어지는 묶음 단위로 고른다
3. ~~GitHub 공개 저장소 생성·push~~ ✅ 2026-12-23 완료 — https://github.com/tantan-max/contents-blog , 첫 Actions 성공·`deploy` 브랜치 생성 확인
4. DNS A 레코드 추가(hostit.co.kr) → 서버 담당자 설치 요청 (`docs/서버담당자-요청-가이드-gamma.md`)
5. ~~Secret 등록~~ ✅ · 글쓰기 토큰은 쓰지 않음(마스터 결정)
6. 개통일: 새 블로그 Search Console 등록·사이트맵 제출 + 기존 블로그에 googlebot noindex 적용
7. 기존 블로그 noindex 반영 확인 후 기존 Search Console 속성 삭제

## 열린 이슈
- 관리자 비밀번호 기본값 `gamma` — 설치 때 교체 필수
- 내부 링크 검사: draft 글끼리의 링크는 공개 묶음 확정 때 정리(현재 공개 1편은 미공개 글 2편을 가리킴)
