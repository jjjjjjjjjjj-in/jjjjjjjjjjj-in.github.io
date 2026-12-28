"""サイトを検索に出さず、リンクを知っている人だけが見られる形にする(2026-12-29 ジン)。
各 build.py の最後に自動で動く。何回動かしても同じ結果になる。
- 全ページに noindex(検索にのせない印)を付ける(DASU のフォルダだけは付けない)
- トップ(index.html)を空のページにする
- サイトマップ(ページの一覧)を消し、robots.txt からも外す
やめる時: 下の KAKUSU を False にして、全部の build を動かし直す(手書きのページの noindex は git の履歴から戻す)
"""
import os, re, sys
KAKUSU = True
DASU = ("money",)  # 検索に出すフォルダ(2026-12-29 ジン「お金は検索だしてええよ」)。サイトマップは money/build.py が作る
TAG = '<meta name="robots" content="noindex">'
ROBOTS = re.compile(r'<meta\s+name="robots"[^>]*>', re.I)
# google-site-verification は、検索の管理画面の持ち主の印。画面には出ない
KARA = f'<!DOCTYPE html>\n<html lang="ja"><head><meta charset="utf-8">{TAG}<meta name="google-site-verification" content="qCmKqyCaXzHH3V_hEqM1lhQKy9os6X5RIR2zZmw4fZc"><title></title></head><body></body></html>\n'


def tsukeru(s):
    m = ROBOTS.search(s)
    if m:
        return s if "noindex" in m.group(0).lower() else s[:m.start()] + TAG + s[m.end():]
    m = re.search(r'<meta\s+charset=[^>]*>', s, re.I) or re.search(r'<head[^>]*>', s, re.I)
    return s[:m.end()] + "\n" + TAG + s[m.end():] if m else s


def main(root, top):
    if not KAKUSU:
        return
    n = 0
    for d, ds, fs in os.walk(root):
        ds[:] = [x for x in ds if x not in (".git", "node_modules", ".claude") and not (top and d == root and x in DASU)]
        for f in fs:
            p = os.path.join(d, f)
            if re.fullmatch(r"sitemap.*\.xml", f):
                os.remove(p)
            elif f.endswith(".html"):
                with open(p, encoding="utf-8", newline="") as h:
                    s = h.read()
                t = KARA if top and p == os.path.join(root, "index.html") else tsukeru(s)
                if t != s:
                    n += 1
                    with open(p, "w", encoding="utf-8", newline="") as h:
                        h.write(t)
    # noindex はページを読んでもらわないと効かないので、ページは止めない。印を付けられない PDF・メモ・元の材料だけ止める
    with open(os.path.join(root, "robots.txt"), "w", encoding="utf-8", newline="\n") as h:
        h.write("User-agent: *\nDisallow: /*.pdf$\nDisallow: /*.md$\nDisallow: /src/\n" + "".join(f"Sitemap: https://mocchima.com/{x}/sitemap.xml\n" for x in DASU) if top else "User-agent: *\nAllow: /\n")
    print(f"検索に出さない印: {n} ページを直した")


if __name__ == "__main__":
    r = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    main(r, os.path.exists(os.path.join(r, "CNAME")))
