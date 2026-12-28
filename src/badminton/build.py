# /badminton/ = Jineeds Badminton News のリンクをまとめたページ(2026-12-29。インスタのプロフィールに貼る用。src/kizu を写した物)
# 作り方: PYTHONUTF8=1 python build.py  リンクを足す時は LINKS に1行足す。絵は badminton_news/links/e.py で作る
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "..", "badminton") if os.path.basename(os.path.dirname(HERE)) == "src" else os.path.join(HERE, "badminton"); os.makedirs(OUT, exist_ok=True)
URL = "https://mocchima.com/badminton/"; T = "Jineeds Badminton News"; DESC = "バドミントンの大会の結果と世界ランキングを、動画で届けるニュース。Badminton tournament results and world rankings, delivered in video."
YT = '<svg class="y" viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="4.5" width="22" height="15" rx="4.4" fill="#f03"/><path d="M10 8.8l5.4 3.2L10 15.2z" fill="#fff"/></svg>'
IG = '<svg viewBox="0 0 24 24" aria-hidden="true">' + '<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fdc468"/><stop offset=".5" stop-color="#e1306c"/><stop offset="1" stop-color="#833ab4"/></linearGradient></defs><rect x="2.5" y="2.5" width="19" height="19" rx="5.6" fill="url(#g)"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="#fff" stroke-width="1.9"/><circle cx="17.1" cy="6.9" r="1.25" fill="#fff"/>' + '</svg>'
# (絵, 名前, 国の札, 下の文, 行き先)
LINKS = [
    ('<img src="jp.jpg" width="240" height="240" alt="">' + YT, "Jineeds Badminton News", "JP", "日本語", "https://www.youtube.com/@JineedsBadminton"),
    ('<img src="en.jpg" width="240" height="240" alt="">' + YT, "Jineeds Badminton News", "EN", "English", "https://www.youtube.com/@JineedsBadmintonEN"),
    (IG, "Instagram", "", "ご連絡はこちら<br>Contact us here", "https://www.instagram.com/jineeds.badminton/"),
]
btn = "\n".join(f'<a class="b" href="{u}" rel="me"><span class="k">{k}</span><span class="t"><strong>{n}</strong><small>{f"<em>{c}</em>" if c else ""}<span>{m}</span></small></span><i aria-hidden="true"></i></a>' for k, n, c, m, u in LINKS)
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
.n .en{{margin-top:8px;font-size:14px;line-height:1.6;color:#a9a9b5}}
nav{{display:grid;gap:14px;padding:26px 20px 0}}
.b{{position:relative;display:flex;align-items:center;gap:15px;min-height:92px;padding:14px 18px 14px 15px;border-radius:18px;background:linear-gradient(105deg,#26262e,#141418 70%);border:1px solid #34343e;color:#fff;text-decoration:none;overflow:hidden}}
.b::before{{content:"";position:absolute;inset:0 auto 0 0;width:4px;background:#e8303c}}
.k{{position:relative;flex:none;width:62px;height:62px}}.k img{{width:62px;height:62px;border-radius:50%;border:2px solid #fff;display:block}}
.k .y{{position:absolute;right:-7px;bottom:-4px;width:29px;height:29px}}.k>svg:only-child{{width:62px;height:62px}}
.t{{flex:1;min-width:0}}.t strong{{display:block;font-size:clamp(14px,4.15vw,17px);font-weight:800;line-height:1.35;white-space:nowrap}}
.t small{{display:flex;align-items:center;gap:8px;margin-top:6px;font-size:14px;line-height:1.5;color:#d2d2da}}
.t em{{padding:1px 9px;border-radius:5px;background:#e8303c;color:#fff;font-style:normal;font-weight:900;font-size:14px;letter-spacing:.04em}}
.b i{{flex:none;width:9px;height:9px;border:solid #e8303c;border-width:3px 3px 0 0;transform:rotate(45deg)}}
.b:hover{{border-color:#e8303c}}.b:active{{background:#2c2c36}}.b:focus-visible{{outline:3px solid #e8303c;outline-offset:3px}}
</style></head><body><main>
<img class="e" src="jbn.jpg" width="1200" height="840" alt="JBN のロゴ">
<div class="n"><h1>Jineeds<br><b>Badminton</b> News</h1><p>バドミントンの大会の結果と<br>世界ランキングを、動画で届けるニュース。</p><p class="en" lang="en">Badminton tournament results and<br>world rankings, delivered in video.</p></div>
<nav aria-label="見られる場所">
{btn}
</nav>
</main></body></html>
'''
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n").write(html); print("できた", os.listdir(OUT))
import runpy  # 検索に出さない形にする(src/kakusu.py)
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kakusu.py"), run_name="__main__")
