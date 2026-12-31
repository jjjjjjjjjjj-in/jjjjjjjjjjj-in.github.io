# /kizu/ = 3Dアニメ「この傷、能力だった」のSNSのリンクをまとめたページ(2026-12-29。インスタのプロフィールに貼る用)
# 曲と声の名前はここに書かない(12/29 ジン「別にここには貼らんでいい」)。英語版のチャンネルができたら、LINKS に1行足す(12/29 ジン)
# 12/30 ジン「掲示板みたいな感じ。長編上がったら長編上がりましたみたいに。スクロールしても画面出てくるように。他のキャラも」→ 下に お知らせ・全話・登場人物。中身は keijiban.json に書く
#   お知らせを足す: oshirase の一番上に1つ足す(長編は "naga":1 を付けて、横長の絵 e を kizu/ に置くと大きく出る)/新しい話: wa の一番上に足して、1コマ目の絵を kizu/wa○.jpg に置く
# 12/31 ジン「言語切り替えボタン押して。日本語なら今のまま、英語なら全部英語で、英語のアカウントが載ってるページ」→ 右上のボタンで /kizu/ と /kizu/en/ を行き来する
#   英語の中身は keijiban_en.json、絵は kizu/en/we○.jpg(英語版の動画の1コマ目)。英語のTikTokができたら EN の links に足す
# 作り方: PYTHONUTF8=1 python src/kizu/build.py [絵のもとがあるフォルダ]  (フォルダを書いた時だけ、絵も作り直す)
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "..", "kizu"); os.makedirs(OUT, exist_ok=True)
URL = "https://mocchima.com/kizu/"; T = "この傷、能力だった"; DESC = "レベルは一生変わらない世界。荷物持ちのジンだけ、受けた傷が能力になる。"
TT = "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"
LINKS = [  # 名前, リンク, アイコンの地の色, しるし(24×24)
    ("YouTube", "https://www.youtube.com/@schrodinger_no_kizu", "#fff", '<path fill="#f03" d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 0 0 .5 6.2C0 8.1 0 12 0 12s0 3.9.5 5.8a3 3 0 0 0 2.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 0 0 2.1-2.1c.5-1.9.5-5.8.5-5.8s0-3.9-.5-5.8z"/><path fill="#fff" d="M9.6 15.6V8.4l6.2 3.6z"/>'),
    ("TikTok", "https://www.tiktok.com/@schrodinger_no_kizu", "#050507", f'<path fill="#25f4ee" transform="translate(-.8 -.6)" d="{TT}"/><path fill="#fe2c55" transform="translate(.8 .6)" d="{TT}"/><path fill="#fff" d="{TT}"/>'),
    ("Instagram", "https://www.instagram.com/schrodinger_no_kizu/", "radial-gradient(circle at 28% 108%,#fdf497 0,#fdc246 12%,#fd5949 44%,#d6249f 62%,#285aeb 96%)", '<g fill="none" stroke="#fff" stroke-width="2"><rect x="1.6" y="1.6" width="20.8" height="20.8" rx="6"/><circle cx="12" cy="12" r="4.9"/></g><circle cx="17.9" cy="6.1" r="1.4" fill="#fff"/>'),
]
if len(sys.argv) > 1:
    from PIL import Image
    d = sys.argv[1]; m = Image.open(os.path.join(d, "横長_もと.png")).convert("RGB"); W, H = m.size; k = W / 2560
    y = Image.open(os.path.join(d, "横長_YouTube.jpg")).convert("RGB"); k2 = y.width / 2560
    m.crop([int(v * k) for v in (330, 0, 1170, 1440)]).resize((1260, 2160), Image.LANCZOS).save(os.path.join(OUT, "poster.jpg"), quality=82)
    m.crop((int(1170 * k), 0, W, H)).resize((640, int(640 * H / (W - 1170 * k))), Image.LANCZOS).save(os.path.join(OUT, "sora.jpg"), quality=72)  # パソコンで見た時の、左右の空
    y.crop([int(v * k2) for v in (420, 330, 2100, 1212)]).resize((1200, 630), Image.LANCZOS).save(os.path.join(OUT, "og.jpg"), quality=86)
    Image.open(os.path.join(d, "アイコン_A.jpg")).convert("RGB").resize((180, 180), Image.LANCZOS).save(os.path.join(OUT, "icon.jpg"), quality=88)
JA = dict(lang="ja", out="index.html", url=URL, t=T, title=f"{T}|シュレディンガーの傷", desc=DESC, p="", og=URL + "og.jpg", links=LINKS, kj="keijiban.json", wa="wa%d.jpg",
    h1="この<b>傷</b>、<br>能力だった", lead="レベルは一生変わらない世界。<br>荷物持ちのジンだけ、受けた傷が能力になる。", alt="光る傷のある拳をつき出す、ジン", navl="見られる場所", down="下へ",
    h=("お知らせ", "全話", "登場人物"), miru="{}で見る", ep="第{}話", lv="レベル ", css="", langl="言語")
EN = dict(lang="en", out="en/index.html", url=URL + "en/", t="This Scar Is My Power", title="This Scar Is My Power | Schrodinger's Scar", desc="In this world, your level never changes. Then one day, a scar gave Jin power.", p="../", og=URL + "en/og.jpg",
    links=[("YouTube", "https://www.youtube.com/@schrodinger_no_kizu_en") + LINKS[0][2:], ("Instagram", "https://www.instagram.com/schrodinger_no_kizu_en/") + LINKS[2][2:]], kj="keijiban_en.json", wa="en/we%d.jpg",
    h1="This <b>Scar</b><br>Is My Power", lead="In this world, your level never changes.<br>Then one day, a scar gave Jin power.", alt="Jin thrusting out his fist with a glowing scar", navl="Where to watch", down="Scroll down",
    h=("News", "Episodes", "Characters"), miru="Watch on {}", ep="Ep. {}", lv="Level ", langl="Language",
    css='body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}h1{font-size:min(13.6vw,7.8svh,76px)}main p{font-size:clamp(13px,min(2svh,4vw),17px)}nav{grid-template-columns:repeat(2,88px);justify-content:center;gap:34px}main~* .c h3{font-size:min(4.6vw,20px)}')
def aru(f): assert os.path.exists(os.path.join(OUT, f)), "絵がない: " + f; return f
HI = "".join(f'<i style="left:{(i * 37 + 9) % 100}%;width:{3 + i % 3 * 2}px;animation-duration:{5 + i % 5}s;animation-delay:-{i * 1.3:.1f}s"></i>' for i in range(16))  # のぼる火の粉
def at(x): return f' data-at="{x["at"]}" hidden' if x.get("at") else ""   # 予約の物は、その時刻まで見せない
def page(L):
    p = L["p"]; K = json.load(open(os.path.join(HERE, L["kj"]), encoding="utf-8")); h2 = L["h"]
    btn = "\n".join(f'<a href="{u}" rel="me"><b style="background:{c}"><svg viewBox="-1 -1 26 26" aria-hidden="true">{i}</svg></b>{n}</a>' for n, u, c, i in L["links"])
    def osh(o):
        li = "".join(f'<a href="{u}">{L["miru"].format(n)}</a>' for n, u in o["link"])
        return f'<article class="o{" naga" if o.get("naga") else ""}"{at(o)}><img src="{p}{aru(o["e"])}" alt="" loading="lazy"><div><time>{o["hi"]}</time><h3>{o["ji"]}</h3><p>{o["bun"]}</p><div class="l">{li}</div></div></article>'
    OS = "\n".join(map(osh, K["oshirase"]))
    WA = "\n".join(f'<a href="{w["yt"]}"{at(w)}><img src="{p}{aru(L["wa"] % w["n"])}" width="270" height="480" alt="" loading="lazy"><b>{L["ep"].format(w["n"])}</b><span>{w["dai"]}</span></a>' for w in K["wa"])
    HT = "\n".join(f'<figure style="--c:{h["iro"]}"><img src="{p}{aru("c_%s.jpg" % h["e"])}" width="480" height="720" alt="{h["na"]}" loading="lazy"><figcaption>{("<small>" + h["yomi"] + "</small>") if h.get("yomi") else ""}<h3>{h["na"]}</h3><p class="t"><b>{h["chikara"]}</b>{("<i>" + L["lv"] + h["lv"] + "</i>") if h["lv"] else ""}</p><p>{h["bun"]}</p></figcaption></figure>' for h in K["hito"])
    ja = L is JA
    GO = f'<div class="g" role="group" aria-label="{L["langl"]}">' + ('<b aria-current="page">日本語</b><a href="en/" lang="en" hreflang="en">English</a>' if ja else '<a href="../" lang="ja" hreflang="ja">日本語</a><b aria-current="page">English</b>') + '</div>'
    # 時刻が来た物だけ出す。お知らせは、出せる物の一番上の1つだけ
    JS = "" if "data-at" not in OS + WA else '<script>{const d=e=>!e.dataset.at||Date.now()>=Date.parse(e.dataset.at);document.querySelectorAll(".w a").forEach(e=>e.hidden=!d(e));let n=0;document.querySelectorAll(".o").forEach(e=>{e.hidden=!d(e)||n++>0})}</script>'
    return f'''<!DOCTYPE html>
<html lang="{L["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{L["title"]}</title><meta name="description" content="{L["desc"]}"><link rel="canonical" href="{L["url"]}">
<link rel="alternate" hreflang="ja" href="{URL}"><link rel="alternate" hreflang="en" href="{URL}en/">
<meta property="og:title" content="{L["t"]}"><meta property="og:description" content="{L["desc"]}"><meta property="og:type" content="website"><meta property="og:url" content="{L["url"]}"><meta property="og:image" content="{L["og"]}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}icon.jpg"><link rel="apple-touch-icon" href="{p}icon.jpg"><meta name="theme-color" content="#0b1846">
<style>
*{{box-sizing:border-box;margin:0}}
html{{background:#0a0c26;scroll-behavior:smooth}}
body{{overflow-x:hidden;background:linear-gradient(#0b1a4ecc,#1c1c4ecc),url({p}sora.jpg) center/cover fixed;color:#fff;font-family:"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Yu Gothic",Meiryo,sans-serif;-webkit-text-size-adjust:100%}}
main{{position:relative;margin:auto;isolation:isolate;overflow:hidden;width:100%;max-width:max(56svh,430px);height:100svh;min-height:560px;display:flex;flex-direction:column;justify-content:space-between;padding:max(5.5svh,calc(60px + env(safe-area-inset-top))) 20px max(5.4svh,env(safe-area-inset-bottom));text-align:center}}
.e{{position:absolute;inset:-8% 0 auto;z-index:-2;width:100%;height:108%;object-fit:cover;object-position:50% 60%}}
main::before{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(#081240b0,transparent 34%,transparent 66%,#0a0c2ee0)}}
.h{{position:absolute;inset:0;z-index:-1}}
.h i{{position:absolute;bottom:-12px;aspect-ratio:1;border-radius:50%;background:#ffd76a;animation:n linear infinite;opacity:0}}
@keyframes n{{12%{{opacity:.95}}70%{{opacity:.7}}to{{transform:translate(26px,-86svh) scale(.3);opacity:0}}}}
h1{{font-size:min(15.6vw,8.6svh,84px);font-weight:900;line-height:1.12;letter-spacing:-.01em;text-shadow:0 3px 0 #0a1133,0 6px 26px #060b2acc}}
h1 b{{display:inline-block;font-size:1.42em;line-height:1;color:#ffd23a;vertical-align:-.06em;text-shadow:0 0 34px #ff9a1e,0 3px 0 #6b2c00}}
main p{{margin-bottom:2.2svh;font-size:clamp(13px,min(2svh,3.9vw),17px);font-weight:700;line-height:1.7;text-shadow:0 1px 8px #060b2a}}
nav{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
nav a{{display:grid;justify-items:center;gap:9px;color:#fff;text-decoration:none;font-size:14px;font-weight:700;text-shadow:0 1px 6px #060b2a}}
nav b{{display:grid;place-items:center;width:min(100%,88px);aspect-ratio:1;border-radius:26%;box-shadow:0 10px 24px #04061c99,inset 0 1px 0 #ffffff55;transition:transform .16s}}
nav svg{{width:58%;height:58%;overflow:visible}}
nav a:hover b{{transform:translateY(-5px)}}nav a:active b{{transform:scale(.93)}}nav a:focus-visible{{outline:3px solid #ffd23a;outline-offset:5px;border-radius:18px}}
.d{{position:absolute;left:50%;bottom:1.1svh;width:44px;height:26px;margin-left:-22px;display:grid;place-items:center;color:#ffd23a;animation:d 1.6s ease-in-out infinite}}.d svg{{width:26px}}
@keyframes d{{50%{{transform:translateY(5px)}}}}
.s{{background:linear-gradient(#0a0c2e,#10143c 30%,#0a0c26);padding:44px 18px calc(56px + env(safe-area-inset-bottom))}}
.s section{{max-width:860px;margin:0 auto 52px}}
h2{{display:flex;align-items:center;gap:12px;margin-bottom:18px;font-size:24px;font-weight:900;letter-spacing:.04em}}h2::before{{content:"";width:7px;height:26px;border-radius:2px;background:#ffd23a;transform:skewX(-14deg);box-shadow:0 0 14px #ff9a1e}}
.o{{display:grid;grid-template-columns:112px 1fr;gap:16px;align-items:center;padding:14px;border-radius:18px;background:#1b2158;box-shadow:inset 0 0 0 1px #ffffff1f}}.o+.o{{margin-top:12px}}
.o img{{width:100%;aspect-ratio:3/4;object-fit:cover;object-position:50% 12%;border-radius:11px;display:block}}
.o time{{font-size:13px;font-weight:700;color:#ffd23a}}.o h3{{margin:4px 0 6px;font-size:19px;line-height:1.35}}.o p{{font-size:14px;line-height:1.6;color:#d7dcff}}
.l{{display:flex;flex-wrap:wrap;gap:8px;margin-top:11px}}.l a{{padding:10px 13px;border-radius:99px;background:#ffd23a;color:#1a1440;font-size:13px;font-weight:800;text-decoration:none}}
.naga{{grid-template-columns:1fr}}.naga img{{aspect-ratio:16/9;object-position:50%}}.naga h3{{font-size:23px}}
.w{{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x proximity;margin:0 -18px;padding:0 18px 8px;scrollbar-width:none}}.w::-webkit-scrollbar{{display:none}}
.w a{{flex:0 0 132px;scroll-snap-align:center;color:#fff;text-decoration:none}}.w img{{width:100%;height:auto;border-radius:12px;display:block;margin-bottom:8px}}.w b{{color:#ffd23a;font-size:13px;margin-right:7px}}.w span{{font-size:15px;font-weight:800}}
.c{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(46%,190px),1fr));gap:12px}}
.c figure{{position:relative;margin:0;overflow:hidden;border-radius:16px;background:#0a0c26;border-bottom:4px solid var(--c)}}
.c img{{display:block;width:100%;height:auto}}
.c figcaption{{position:relative;margin-top:-64px;padding:34px 13px 15px;background:linear-gradient(transparent,#0a0c26 44px)}}
.c small{{display:block;font-size:11px;font-weight:700;color:#d7dcff;text-shadow:0 1px 6px #000}}.c h3{{font-size:21px;font-weight:900;text-shadow:0 2px 8px #000}}.c p{{font-size:13px;line-height:1.6;color:#d7dcff}}.c .t{{display:flex;flex-wrap:wrap;gap:0 10px;margin:3px 0 5px}}.t b{{color:var(--c)}}.t i{{font-style:normal;font-weight:800;color:#fff}}
.s nav{{max-width:360px;margin:auto}}.s a:focus-visible{{outline:3px solid #ffd23a;outline-offset:3px}}
@media(prefers-reduced-motion:reduce){{.d{{animation:none}}.h{{display:none}}nav b{{transition:none}}}}
[hidden]{{display:none!important}}
.g{{position:absolute;z-index:1;top:calc(12px + env(safe-area-inset-top));right:14px;display:flex;padding:3px;border-radius:99px;background:#0a0c2ec7;box-shadow:inset 0 0 0 1px #ffffff4d}}
.g>*{{display:grid;place-items:center;min-width:72px;height:34px;padding:0 13px;border-radius:99px;font-size:13px;font-weight:800;color:#fff;text-decoration:none}}.g b{{background:#ffd23a;color:#1a1440}}.g a:focus-visible{{outline:3px solid #ffd23a;outline-offset:2px}}
{L["css"]}</style></head><body><main>
<img class="e" src="{p}poster.jpg" width="1260" height="2160" alt="{L["alt"]}"><div class="h" aria-hidden="true">{HI}</div>
{GO}
<h1>{L["h1"]}</h1>
<div><p>{L["lead"]}</p>
<nav aria-label="{L["navl"]}">
{btn}
</nav></div>
<a class="d" href="#oshirase" aria-label="{L["down"]}"><svg viewBox="0 0 24 14" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3l9 8 9-8"/></svg></a>
</main>
<div class="s">
<section id="oshirase"><h2>{h2[0]}</h2>
{OS}
</section>
<section><h2>{h2[1]}</h2><div class="w">
{WA}
</div></section>
<section><h2>{h2[2]}</h2><div class="c">
{HT}
</div></section>
<nav aria-label="{L["navl"]}">
{btn}
</nav>
</div>{JS}</body></html>
'''
os.makedirs(os.path.join(OUT, "en"), exist_ok=True)
for L in (JA, EN): open(os.path.join(OUT, L["out"]), "w", encoding="utf-8", newline="\n").write(page(L))
print("できた", os.listdir(OUT))
import runpy  # 検索に出さない形にする(src/kakusu.py)
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kakusu.py"), run_name="__main__")
