# /kizu/ = 3Dアニメ「この傷、能力だった」のSNSのリンクをまとめたページ(2026-12-29。インスタのプロフィールに貼る用)
# 作り方: PYTHONUTF8=1 python src/kizu/build.py [絵のもとがあるフォルダ]  (フォルダを書いた時だけ、絵も作り直す)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "..", "kizu"); os.makedirs(OUT, exist_ok=True)
URL = "https://mocchima.com/kizu/"; T = "この傷、能力だった"; DESC = "レベルは一生変わらない世界。荷物持ちのジンだけ、受けた傷が能力になる。"
LINKS = [
    ("YouTube", "https://www.youtube.com/@schrodinger_no_kizu", '<rect x="2" y="5" width="20" height="14" rx="4" fill="#f03"/><path d="M10 9l5.2 3L10 15z" fill="#fff"/>'),
    ("TikTok", "https://www.tiktok.com/@schrodinger_no_kizu", '<g fill="none" stroke-width="3" stroke-linecap="round"><path d="M12.4 3.6v11.6a3.6 3.6 0 1 1-3.6-3.6M12.4 3.6c.4 2.9 2.3 4.7 5 5" stroke="#25f4ee"/><path d="M14 4.8v11.6a3.6 3.6 0 1 1-3.6-3.6M14 4.8c.4 2.9 2.3 4.7 5 5" stroke="#fe2c55"/><path d="M13.2 4.2v11.6a3.6 3.6 0 1 1-3.6-3.6M13.2 4.2c.4 2.9 2.3 4.7 5 5" stroke="#fff"/></g>'),
    ("Instagram", "https://www.instagram.com/schrodinger_no_kizu/", '<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fdc468"/><stop offset=".5" stop-color="#e1306c"/><stop offset="1" stop-color="#833ab4"/></linearGradient></defs><rect x="2.5" y="2.5" width="19" height="19" rx="5.6" fill="url(#g)"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="#fff" stroke-width="1.9"/><circle cx="17.1" cy="6.9" r="1.25" fill="#fff"/>'),
]
if len(sys.argv) > 1:
    from PIL import Image
    d = sys.argv[1]; m = Image.open(os.path.join(d, "横長_もと.png")).convert("RGB"); W, H = m.size; k = W / 2560
    y = Image.open(os.path.join(d, "横長_YouTube.jpg")).convert("RGB"); k2 = y.width / 2560
    m.crop([int(v * k) for v in (330, 330, 1170, 1170)]).resize((1080, 1080), Image.LANCZOS).save(os.path.join(OUT, "jin.jpg"), quality=84)
    y.crop([int(v * k2) for v in (420, 330, 2100, 1212)]).resize((1200, 630), Image.LANCZOS).save(os.path.join(OUT, "og.jpg"), quality=86)
    Image.open(os.path.join(d, "アイコン_A.jpg")).convert("RGB").resize((180, 180), Image.LANCZOS).save(os.path.join(OUT, "icon.jpg"), quality=88)
btn = "\n".join(f'<a class="b" href="{u}" rel="me"><svg viewBox="0 0 24 24" aria-hidden="true">{s}</svg><span>{n}</span><i aria-hidden="true"></i></a>' for n, u, s in LINKS)
html = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{T}|シュレディンガーの傷</title><meta name="description" content="{DESC}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icon.jpg"><link rel="apple-touch-icon" href="icon.jpg"><meta name="theme-color" content="#0b1846">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-KDFL8GPPRZ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-KDFL8GPPRZ');</script>
<style>
*{{box-sizing:border-box;margin:0}}
body{{min-height:100svh;background:#0c1740;color:#fff;font-family:"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Yu Gothic",Meiryo,sans-serif;-webkit-text-size-adjust:100%}}
main{{max-width:480px;margin:0 auto;padding-bottom:max(28px,env(safe-area-inset-bottom))}}
.e{{display:block;width:100%;height:auto;aspect-ratio:1/.76;object-fit:cover;object-position:50% 62%;-webkit-mask:linear-gradient(#000 72%,transparent);mask:linear-gradient(#000 72%,transparent)}}
.n{{position:relative;margin-top:-50px;padding:0 22px;text-align:center}}
h1{{font-size:clamp(30px,9.4vw,46px);font-weight:900;line-height:1.2;letter-spacing:.01em;text-shadow:0 2px 16px #0a1133,0 0 3px #0a1133}}
h1 b{{color:#ffd23a}}
.n p{{margin-top:12px;font-size:15px;line-height:1.8;color:#d6dbf5}}
nav{{display:grid;gap:12px;padding:24px 22px 0}}
.b{{display:flex;align-items:center;gap:16px;min-height:68px;padding:0 20px;border-radius:16px;background:#1b2a66;color:#fff;text-decoration:none;font-size:19px;font-weight:700}}
.b svg{{width:34px;height:34px;flex:none}}.b span{{flex:1}}.b i{{width:10px;height:10px;border:solid #ffd23a;border-width:3px 3px 0 0;transform:rotate(45deg)}}
.b:hover{{background:#26388a}}.b:active{{background:#30449e}}.b:focus-visible{{outline:3px solid #ffd23a;outline-offset:3px}}
footer{{padding:30px 22px 0;text-align:center;font-size:12px;line-height:1.9;color:#a3addb}}footer a{{color:inherit}}
</style></head><body><main>
<img class="e" src="jin.jpg" width="1080" height="1080" alt="光る傷のある拳をつき出す、ジン">
<div class="n"><h1>この<b>傷</b>、能力だった</h1><p>レベルは一生変わらない世界。<br>荷物持ちのジンだけ、受けた傷が能力になる。</p></div>
<nav aria-label="見られる場所">
{btn}
</nav>
<footer>曲: <a href="https://incompetech.com/">Pamgaea / Kevin MacLeod</a>(<a href="https://creativecommons.org/licenses/by/4.0/deed.ja">CC BY 4.0</a>)<br>声: VOICEVOX:四国めたん ほか<br><a href="https://mocchima.com/privacy.html">プライバシーポリシー</a></footer>
</main></body></html>
'''
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n").write(html); print("できた", os.listdir(OUT))
