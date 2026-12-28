# /badminton/ = Jineeds Badminton News のリンクをまとめたページ(2026-12-29。インスタのプロフィールに貼る用。src/kizu を写した物)
# 作り方: PYTHONUTF8=1 python build.py  リンクを足す時は LINKS に1行足す。絵は badminton_news/links/e.py で作る
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "..", "badminton") if os.path.basename(os.path.dirname(HERE)) == "src" else os.path.join(HERE, "badminton"); os.makedirs(OUT, exist_ok=True)
URL = "https://mocchima.com/badminton/"; T = "Jineeds Badminton News"; DESC = "バドミントンの大会の結果と世界ランキングを、動画で届けるニュース。"
LINKS = [
    ("YouTube", "日本語版", "https://www.youtube.com/@JineedsBadminton", '<rect x="2" y="5" width="20" height="14" rx="4" fill="#f03"/><path d="M10 9l5.2 3L10 15z" fill="#fff"/>'),
    ("YouTube", "English", "https://www.youtube.com/@JineedsBadmintonEN", '<rect x="2" y="5" width="20" height="14" rx="4" fill="#f03"/><path d="M10 9l5.2 3L10 15z" fill="#fff"/>'),
    ("Instagram", "", "https://www.instagram.com/jineeds.badminton/", '<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fdc468"/><stop offset=".5" stop-color="#e1306c"/><stop offset="1" stop-color="#833ab4"/></linearGradient></defs><rect x="2.5" y="2.5" width="19" height="19" rx="5.6" fill="url(#g)"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="#fff" stroke-width="1.9"/><circle cx="17.1" cy="6.9" r="1.25" fill="#fff"/>'),
]
btn = "\n".join(f'<a class="b" href="{u}" rel="me"><svg viewBox="0 0 24 24" aria-hidden="true">{s}</svg><span>{n}{f"<small>{m}</small>" if m else ""}</span><i aria-hidden="true"></i></a>' for n, m, u, s in LINKS)
html = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{T}</title><meta name="description" content="{DESC}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icon.jpg"><link rel="apple-touch-icon" href="icon.jpg"><meta name="theme-color" content="#0a0a0c">
<style>
*{{box-sizing:border-box;margin:0}}
body{{min-height:100svh;background:#0a0a0c;color:#fff;font-family:"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Yu Gothic",Meiryo,sans-serif;-webkit-text-size-adjust:100%}}
main{{max-width:480px;margin:0 auto;padding-bottom:max(28px,env(safe-area-inset-bottom))}}
.e{{display:block;width:100%;height:auto;aspect-ratio:1200/840;object-fit:cover;-webkit-mask:linear-gradient(#000 72%,transparent);mask:linear-gradient(#000 72%,transparent)}}
.n{{position:relative;margin-top:-26px;padding:0 22px;text-align:center}}
h1{{font-size:clamp(27px,8vw,38px);font-weight:900;line-height:1.2;letter-spacing:.01em;text-shadow:0 2px 16px #0a0a0c,0 0 3px #0a0a0c}}
h1 b{{color:#e8303c}}
.n p{{margin-top:12px;font-size:15px;line-height:1.8;color:#d2d2da}}
nav{{display:grid;gap:12px;padding:24px 22px 0}}
.b{{display:flex;align-items:center;gap:16px;min-height:68px;padding:0 20px;border-radius:16px;background:#1f1f26;color:#fff;text-decoration:none;font-size:19px;font-weight:700}}
.b small{{display:block;margin-top:2px;font-size:13px;font-weight:500;color:#b9b9c4}}
.b svg{{width:34px;height:34px;flex:none}}.b span{{flex:1}}.b i{{width:10px;height:10px;border:solid #e8303c;border-width:3px 3px 0 0;transform:rotate(45deg)}}
.b:hover{{background:#2c2c36}}.b:active{{background:#383844}}.b:focus-visible{{outline:3px solid #e8303c;outline-offset:3px}}
</style></head><body><main>
<img class="e" src="jbn.jpg" width="1200" height="840" alt="JBN のロゴ">
<div class="n"><h1>Jineeds<br><b>Badminton</b> News</h1><p>バドミントンの大会の結果と<br>世界ランキングを、動画で届けるニュース。</p></div>
<nav aria-label="見られる場所">
{btn}
</nav>
</main></body></html>
'''
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n").write(html); print("できた", os.listdir(OUT))
import runpy  # 検索に出さない形にする(src/kakusu.py)
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kakusu.py"), run_name="__main__")
