"""새 블로그의 주소·서버 폴더·저장소 이름을 한 번에 바꾼다.

주소·서버 폴더·저장소가 정해지면 한 번 실행한다. 원고(articles/)는 건드리지 않는다.

  python -I tools/set-identity.py --domain edu.malgnsoft.com --name edublog --repo tantan-max/edublog
    --domain  사이트 주소                 (현재 contents.malgnsoft.com)
    --name    서버 폴더·cron·로그 이름    (현재 contents → /home/contents, /etc/cron.d/contents)
    --repo    GitHub 저장소 owner/name    (현재 tantan-max/contents-blog)
  --dry 를 붙이면 바꿀 파일과 건수만 보여 준다.
"""
import argparse, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUR_DOMAIN, CUR_NAME, CUR_REPO = "contents.malgnsoft.com", "contents", "tantan-max/contents-blog"
SKIP_DIRS = {".git", "articles", "_deploy", "node_modules", "__pycache__", "files", "images", "vendor"}
EXTS = {".py", ".md", ".txt", ".xml", ".conf", ".yml", ".jsp", ".jspf", ".html", ".json"}

ap = argparse.ArgumentParser()
ap.add_argument("--domain", required=True); ap.add_argument("--name", required=True)
ap.add_argument("--repo", required=True); ap.add_argument("--dry", action="store_true")
a = ap.parse_args()
for v in (a.domain, a.name, a.repo):
    if not re.fullmatch(r"[A-Za-z0-9._/-]+", v): sys.exit(f"허용되지 않는 문자: {v}")

# 순서가 중요하다: 긴 것(주소·저장소)을 먼저 바꾸고, 남은 이름 토큰을 마지막에 바꾼다.
rules = [(CUR_DOMAIN, a.domain), (CUR_REPO, a.repo),
         ("/home/" + CUR_NAME, "/home/" + a.name), ("cron.d/" + CUR_NAME, "cron.d/" + a.name),
         ("httpd/" + CUR_NAME + ".", "httpd/" + a.name + "."), ("(" + CUR_NAME + ")", "(" + a.name + ")")]
total = 0
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in SKIP_DIRS]
    for fn in fns:
        if os.path.splitext(fn)[1] not in EXTS or fn == "set-identity.py": continue
        p = os.path.join(dp, fn); t = open(p, encoding="utf-8").read(); n = t
        for o, r in rules: n = n.replace(o, r)
        if n != t:
            k = sum(t.count(o) for o, _ in rules); total += k
            print(f"{k:4d}  {os.path.relpath(p, ROOT)}")
            if not a.dry: open(p, "w", encoding="utf-8", newline="").write(n)
left = []
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in SKIP_DIRS]
    for fn in fns:
        if os.path.splitext(fn)[1] in EXTS and fn != "set-identity.py":
            p = os.path.join(dp, fn)
            if not a.dry and any(o in open(p, encoding="utf-8").read() for o, _ in rules): left.append(os.path.relpath(p, ROOT))
print(f"{'(미리보기) ' if a.dry else ''}총 {total}곳")
if left: print("[확인] 옛 값이 아직 남은 파일(수동 확인):", *left, sep="\n  ")
print("다음: CURRENT 값(이 파일 상단)도 새 값으로 고쳐 두면 다음 변경 때 그대로 쓸 수 있다.")
