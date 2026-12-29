# お金のカラクリ研究所の解説ページ（mocchima.com/money/）を作る。
# 使い方: PYTHONUTF8=1 python src/money/build.py
import datetime
import os
import re
import sys
from html import escape as e

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from episodes import CHANNEL, EPISODES as ALL_EPISODES  # noqa: E402
from cards import CARDS, CATS  # noqa: E402
# draft=True の話は、動画の公開前なのでページも一覧も作らない
# posted が明日より先の話も作らない(予約した動画のページを先に書いておける。その日に build.py を動かして push すれば出る)
TODAY = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)).strftime("%Y-%m-%d")
EPISODES = [ep for ep in ALL_EPISODES if not ep.get("draft") and ep["posted"] <= TODAY]


def posted_label(ep):
    # 2026-12-18 ジン: 「第N話」ではなく、何日に投稿した動画かで書く(TikTokのプロフィールには話数が出ないため)
    y, m, d = ep["posted"].split("-")
    return f"{y}年{int(m)}月{int(d)}日に投稿"
from build import analytics_tag, BASE_URL  # noqa: E402  (src/build.py。__main__ で守られている)

OUT = os.path.join(ROOT, "money")

CSS = """
:root{--y:#ffe600;--ink:#17141a;--sub:#5b5560;--paper:#fffdf0;--card:#fff;--soft:#fff7b8;--red:#e0211b;--wine:#8f1d2c;--blue:#6f96e6}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Hiragino Kaku Gothic ProN","Yu Gothic Medium","Yu Gothic","Meiryo",sans-serif;font-size:16px;line-height:1.85;overflow-wrap:anywhere}
h1,h2,h3,.f{font-family:"M PLUS 1p","Hiragino Kaku Gothic ProN","Meiryo",sans-serif;font-weight:900;line-height:1.4;line-break:strict;word-break:auto-phrase}
img{display:block}
a{color:inherit}
:focus-visible{outline:4px solid var(--blue);outline-offset:3px}
.w{max-width:1040px;margin:0 auto;padding:0 max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px))}
.n{max-width:760px}
.hero{background:var(--y);border-bottom:4px solid var(--ink);overflow:hidden;position:relative}
.hero::before{content:"";position:absolute;inset:-60% -40%;background:repeating-conic-gradient(from 0deg at 68% 62%,#fff27a 0 7deg,transparent 7deg 15deg)}
.hero .w{position:relative}
.bar{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 0}
.bar a{font-weight:700;font-size:14px;text-decoration:none}
.bar a.home{display:flex;align-items:center;gap:8px}
.bar img{width:38px;height:38px;border-radius:50%;border:2.5px solid var(--ink);object-fit:cover}
.bar a.tt{background:var(--ink);color:#fff;border-radius:99px;padding:6px 14px}

.top{display:grid;grid-template-columns:minmax(0,1fr)}
.top h1{margin:14px 0 0;font-size:clamp(38px,12.4vw,70px);line-height:1.16;letter-spacing:-.01em}
.top h1 span{display:block}
.top p{margin:12px 0 0;font-weight:700;max-width:27em}
.cast4{display:flex;align-items:flex-end;justify-content:center;margin-top:18px;height:min(78vw,350px)}
.cast4 img{width:auto;flex:none}
.cast4 .k{height:100%}
.cast4 .s{height:47%;margin-left:-2%}
.cast4 .s:nth-child(2){margin-left:-5%}
@media(min-width:800px){.top{grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);align-items:end}.top>div:first-child{padding:26px 0 54px}.cast4{height:400px;margin:0}}

.h{font-size:24px;margin:44px 0 16px}
.new{display:grid;border:3px solid var(--ink);border-radius:18px;overflow:hidden;background:var(--card);text-decoration:none;margin-top:28px}
.new .t{padding:18px 18px 22px}
.new h2{margin:8px 0;font-size:21px}
.new p{margin:0;color:var(--sub);font-size:14.5px;line-height:1.75}
.tag{display:inline-block;background:var(--red);color:#fff;font-size:13px;font-weight:700;padding:2px 10px;border-radius:4px}
.go{display:inline-block;margin-top:14px;background:var(--y);border:2.5px solid var(--ink);border-radius:99px;padding:6px 18px;font-weight:700}
.new:hover .go{background:var(--ink);color:#fff}
@media(min-width:700px){.new{grid-template-columns:320px 1fr}.new .t{padding:28px;align-self:center}.new h2{font-size:26px}}

.find{display:grid;gap:12px;margin-bottom:18px}
.find input{font:inherit;width:100%;max-width:420px;border:2.5px solid var(--ink);border-radius:99px;padding:8px 18px;background:#fff;color:var(--ink)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips button{font:inherit;font-size:14px;font-weight:700;min-height:40px;border:2.5px solid var(--ink);border-radius:99px;background:#fff;color:var(--ink);padding:3px 14px;cursor:pointer}
.chips button[aria-pressed=true]{background:var(--ink);color:var(--y)}
.grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(155px,1fr));gap:22px 14px}
@media(min-width:700px){.grid{grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:30px 20px}}
.grid[hidden],.grid li[hidden]{display:none}
.c{display:block;text-decoration:none}
.pic{position:relative;aspect-ratio:9/10;border:3px solid var(--ink);border-radius:14px;overflow:hidden;background:#241b33;container-type:inline-size;transition:transform .15s}
.new .pic{border:0;border-radius:0}
.pic>img.cv{width:100%;height:100%;object-fit:cover}
.c:hover .pic{transform:translateY(-4px) rotate(-.6deg)}
.tile{background:radial-gradient(circle at 50% 78%,#ffd94a 0,#d9821f 26%,#5a2a46 56%,#201a35 82%);height:100%;text-align:center;padding-top:9cqw;color:#fff}
.tile b{display:inline-block;background:var(--red);font-size:8cqw;line-height:1.5;padding:0 3cqw;font-weight:900}
.tile strong{display:block;margin-top:2.5cqw;line-height:1.25;white-space:nowrap;-webkit-text-stroke:1.8cqw #000;paint-order:stroke fill}
.tile strong i{font-style:normal;color:var(--y)}
.tile img{position:absolute;left:50%;transform:translateX(-50%)}
.tile img.kn{top:43cqw;width:56cqw;height:auto}
.tile img.sm{bottom:-6cqw;height:66cqw;width:auto}
.d{display:flex;justify-content:space-between;gap:6px;font-size:12.5px;color:var(--sub);margin-top:8px}
.c h3{word-break:normal;margin:2px 0 0;font-size:14.5px;font-weight:700;line-height:1.55;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.c:hover h3{text-decoration:underline;text-decoration-thickness:2px}
.none{display:none;align-items:center;gap:14px;font-weight:700}
.none img{width:92px}
.more{display:block;margin:28px auto 0;font:inherit;font-weight:700;background:var(--y);border:3px solid var(--ink);border-radius:99px;padding:10px 30px;cursor:pointer;color:var(--ink)}

.cast{background:var(--y);border-block:4px solid var(--ink);margin-top:60px;padding:8px 0 36px}
.cast ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:22px 14px}
@media(min-width:800px){.cast ul{grid-template-columns:repeat(4,1fr)}}
.cast li{text-align:center}
.cast .r{height:170px;overflow:hidden;border-bottom:4px solid var(--ink);display:flex;justify-content:center;align-items:flex-end}
.cast .r img{height:160px;width:auto}
.cast .r.k{align-items:flex-start}.cast .r.k img{height:400px}
.cast h3{margin:10px 0 0;font-size:18px}
.cast p{margin:2px 0 0;font-size:14px;line-height:1.65}

.ep{padding-bottom:0}
.ep h1{font-size:clamp(24px,6.4vw,36px);margin:12px 0 0}
.ep .meta{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center;font-size:14px;font-weight:700;margin-top:14px}
.say{display:grid;grid-template-columns:100px 1fr;gap:16px;align-items:end;margin-top:16px}
.say .k{height:190px;overflow:hidden}
.say .k img{width:100px;height:auto}
.bub{position:relative;background:#fff;border:3px solid var(--ink);border-radius:18px;padding:12px 16px;margin-bottom:22px;font-weight:700;font-size:15.5px;line-height:1.75}
.bub::before{content:"";position:absolute;left:-13px;bottom:34px;width:20px;height:20px;background:#fff;border:solid var(--ink);border-width:0 0 3px 3px;transform:rotate(45deg) skew(12deg,12deg)}
@media(min-width:700px){.say{grid-template-columns:160px 1fr;gap:26px}.say .k{height:240px}.say .k img{width:160px}.bub{font-size:17px;margin-bottom:44px}}
section.s{margin-top:40px}
section.s h2{font-size:21px;margin:0 0 10px}
section.s h2 span{background:linear-gradient(transparent 62%,var(--y) 62%)}
section.s p{margin:10px 0}
.box{position:relative;border:3px solid var(--ink);border-radius:18px;background:var(--soft);padding:20px 18px;margin-top:64px!important}
.box h2{padding-right:96px}
.box>img{position:absolute;right:16px;top:-64px;height:112px;width:auto}
.box.wh{background:#fff}
ul.ck{list-style:none;margin:0;padding:0;display:grid;gap:10px}
ul.ck li{position:relative;padding-left:34px}
ul.ck li::before{content:"";position:absolute;left:0;top:.32em;width:20px;height:20px;border:2.5px solid var(--ink);border-radius:5px;background:#fff}
ul.pt li::before{border-radius:50%;background:var(--ink)}
ul.pt li::after{content:"";position:absolute;left:7px;top:.56em;width:6px;height:10px;border:solid var(--y);border-width:0 3px 3px 0;transform:rotate(42deg)}
.src{font-size:13px;color:var(--sub);line-height:1.7}
.qa{margin:0;display:grid;gap:12px}
.qa div{display:grid;gap:10px}
.qa dt,.qa dd{margin:0;display:flex;gap:10px;align-items:flex-start}
.qa dd{flex-direction:row-reverse}
.qa i{flex:none;width:52px;height:52px;border-radius:50%;border:2.5px solid var(--ink);background:#cfe0ff no-repeat 50% 0/118%}
.qa i.wa{background-color:#ffd9cf}
.qa dd i{background-color:var(--y);background-size:112%;background-position:60% 2%}
.qa p{margin:0!important;border-radius:16px;padding:10px 14px;line-height:1.75}
.qa dt p{background:#fff;border:2.5px solid var(--ink);font-weight:700}
.qa dd p{background:var(--soft);border:2.5px solid var(--ink)}
.note{font-size:13.5px;color:var(--sub);margin-top:40px}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0 0}
.btns a{text-decoration:none;font-weight:700;border:3px solid var(--ink);border-radius:99px;padding:8px 20px;background:var(--ink);color:#fff}
.btns a+a{background:var(--y);color:var(--ink)}
footer{margin-top:56px;background:var(--ink);color:#fff;font-size:13px;padding:24px 0 34px;text-align:center}
.cast~footer{margin-top:0}
footer a{display:inline-block;padding:4px 8px}
@media(prefers-reduced-motion:reduce){.pic{transition:none}}
"""

JS = """
(function(){var g=document.querySelector('.grid'),L=[].slice.call(g.children),q=document.getElementById('q'),B=[].slice.call(document.querySelectorAll('.chips button')),
m=document.querySelector('.more'),z=document.querySelector('.none'),cat='',all=false,N=24;
function n(s){return s.normalize('NFKC').toLowerCase().replace(/[,、\\s]/g,'')}
L.forEach(function(l){l._t=n(l.dataset.t)});
function r(){var w=n(q.value),k=0,h=0;L.forEach(function(l){var ok=(!cat||l.dataset.c===cat)&&(!w||l._t.indexOf(w)>=0);if(ok)k++;var s=ok&&(all||k<=N);if(ok&&!s)h++;l.hidden=!s});
m.hidden=!h;m.style.display=h?'':'none';m.textContent='もっと見る(あと'+h+'本)';z.style.display=k?'none':'flex'}
B.forEach(function(b){b.onclick=function(){cat=b.dataset.c;all=false;B.forEach(function(x){x.setAttribute('aria-pressed',x===b)});r()}});
q.oninput=function(){all=false;r()};m.onclick=function(){all=true;r()};document.querySelector('.find').hidden=false;r()})();
"""

# キャラの絵(money/img/名前.webp)の大きさ。読みこみ中に画面がずれないように書いておく
SIZE = {"kane1": (322, 860), "kane2": (317, 860), "kane3": (352, 860), "kane4": (318, 860),
        "tameko1": (244, 420), "tameko2": (246, 420), "tameko3": (227, 420), "tameko4": (236, 420),
        "wan1": (301, 420), "wan2": (274, 420), "wan3": (285, 420), "wan4": (347, 420), "mochi": (332, 420)}


def chara(name, cls="", alt="", lazy=True):
    w, h = SIZE[name]
    return (f'<img src="img/{name}.webp" width="{w}" height="{h}" alt="{e(alt)}"'
            + (f' class="{cls}"' if cls else "") + (' loading="lazy"' if lazy else "") + ">")


def card_of(ep):
    c = CARDS.get(ep["slug"], ())
    cat = ep.get("cat") or (c[0] if c else "くらし")
    return cat, c


def picture(ep, lazy=True):
    if os.path.exists(os.path.join(OUT, "img", "ep", ep["slug"] + ".webp")):
        return (f'<div class="pic"><img class="cv" src="img/ep/{e(ep["slug"])}.webp" width="540" height="600" alt=""'
                + (' loading="lazy"' if lazy else "") + "></div>")
    c = card_of(ep)[1]
    # 表紙もカードの文字もない話は、題名の頭を使う
    label, big, who = c[1:] if len(c) == 4 else (posted_label(ep)[5:], "【" + re.split("[：、。]", ep["title"])[0][:9] + "】", "kane1")
    plain = re.sub("[【】]", "", big)
    fs = min(13.5, 90 / sum(.62 if ch.isascii() else 1 for ch in plain))  # はみ出さない大きさ
    big = re.sub("【(.+?)】", r"<i>\1</i>", e(big))
    return (f'<div class="pic f"><div class="tile" aria-hidden="true"><b>{e(label)}</b><strong style="font-size:{fs:.1f}cqw">{big}</strong>'
            f'{chara(who, "kn" if who.startswith("kane") else "sm")}</div></div>')


def card(ep, tag="li"):
    cat, _ = card_of(ep)
    y, m, d = ep["posted"].split("-")
    text = " ".join([ep["title"], ep["short"], cat])
    return (f'<{tag} data-c="{e(cat)}" data-t="{e(text)}"><a class="c" href="{e(ep["slug"])}.html">{picture(ep)}'
            f'<span class="d"><time datetime="{ep["posted"]}">{int(m)}月{int(d)}日に投稿</time><span>{e(cat)}</span></span>'
            f'<h3>{e(ep["title"])}</h3></a></{tag}>')


def page(path, title, desc, body):
    canonical = BASE_URL + "money/" + path
    return f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canonical}">
<meta property="og:type" content="website"><meta property="og:image" content="{BASE_URL}money/og.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffe600"><link rel="icon" href="img/icon.webp">
<link rel="apple-touch-icon" sizes="180x180" href="/money/img/icon-180.png"><link rel="manifest" href="/money/app.webmanifest">
<meta name="apple-mobile-web-app-title" content="お金のカラクリ"><meta name="application-name" content="お金のカラクリ">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=M+PLUS+1p:wght@700;900&display=swap">{analytics_tag()}
<style>{CSS}</style></head>
<body>
{body}
<footer><div class="w">{e(CHANNEL['name'])}<br><a href="./">解説ページの一覧</a><a href="/about.html">運営者情報</a><a href="/privacy.html">プライバシーポリシー</a></div></footer>
</body></html>
"""


def bar():
    return (f'<div class="bar"><a class="home" href="./"><img src="img/icon.webp" width="96" height="96" alt="">{e(CHANNEL["name"])}</a>'
            f'<a class="tt" href="{e(CHANNEL["tiktok"])}" target="_blank" rel="noopener">TikTok</a></div>')


def src_links(links):
    if not links:
        return ""
    return '<p class="src">出典：' + "／".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in links) + "</p>"


def newest(eps):
    return sorted(eps, key=lambda x: (x["posted"], x["no"]), reverse=True)


def related(ep, k=4):
    cat = card_of(ep)[0]
    same = [x for x in EPISODES if x is not ep and card_of(x)[0] == cat]
    return newest(sorted(same, key=lambda x: abs(x["no"] - ep["no"]))[:k])


def episode_page(ep):
    cat, _ = card_of(ep)
    pose = ["kane1", "kane3", "kane2"][ep["no"] % 3]
    summary = "".join(f"<li>{e(s)}</li>" for s in ep["summary"])
    secs = "".join(
        f'<section class="s"><h2><span>{e(h)}</span></h2>{"".join(f"<p>{e(p)}</p>" for p in ps)}{src_links(links)}</section>'
        for h, ps, links in ep["sections"])
    check = "".join(f"<li>{e(c)}</li>" for c in ep.get("checklist", []))
    check_sec = (f'<section class="s box wh">{chara("wan1")}<h2>{e(ep.get("checklist_title", "出す前のチェックリスト"))}</h2>'
                 f'<ul class="ck">{check}</ul></section>') if check else ""
    # 聞く役は、ためことわんちまんが交代。答えるのはカーネ先生
    faq = "".join(
        f'<div><dt><i class="{"wa" if i % 2 else ""}" style="background-image:url(img/{"wan1" if i % 2 else "tameko1"}.webp)" aria-hidden="true"></i><p>{e(q)}</p></dt>'
        f'<dd><i style="background-image:url(img/kane1.webp)" aria-hidden="true"></i><p>{e(a)}</p></dd></div>'
        for i, (q, a) in enumerate(ep.get("faq", [])))
    faq_sec = f'<section class="s"><h2><span>よくある質問</span></h2><dl class="qa">{faq}</dl></section>' if faq else ""
    rel = "".join(card(x) for x in related(ep))
    rel_sec = f'<section class="w"><h2 class="h">「{e(cat)}」のほかの解説</h2><ul class="grid">{rel}</ul></section>' if rel else ""
    src_note = ep.get("sources_note", "国税庁のページ")
    # 2026-12-18 から YouTube には出さない(TikTokだけ)。YouTube の動画は非公開になるので、埋めこみはしない
    body = f"""<header class="hero ep"><div class="w n">{bar()}
<div class="meta"><span class="tag">{e(cat)}</span><span>{posted_label(ep)}の動画の解説</span></div>
<h1>{e(ep['title'])}</h1>
<div class="say"><div class="k">{chara(pose, alt="カーネ先生", lazy=False)}</div><div class="bub">{e(ep['short'])}</div></div></div></header>
<main><div class="w n">
<section class="s box">{chara("tameko3")}<h2>まとめると</h2><ul class="ck pt">{summary}</ul></section>
{secs}
{check_sec}
{faq_sec}
<p class="note">このページは、お金のしくみを分かりやすく説明するためのもので、特定の商品や制度をすすめるものではありません。一人ひとりの状況で結果は変わります。くわしくは公式の窓口に確認してください。制度の内容は {e(ep['checked'])} に{e(src_note)}で確認しました。</p>
<div class="btns"><a href="{e(CHANNEL['tiktok'])}" target="_blank" rel="noopener">TikTok でほかの動画を見る</a><a href="./">解説ページの一覧</a></div></div>
{rel_sec}</main>"""
    return page(ep["slug"] + ".html", f"{ep['title']}｜{CHANNEL['name']}", ep["short"], body)


CAST = [("kane1", "カーネ先生", "お金を教えるカラス"), ("tameko3", "ためこ", "ためたいハムスター"),
        ("wan1", "わんちまん", "すぐつっこむチワワ"), ("mochi", "もっちま", "ときどき出てくるカエル")]


def index_page():
    eps = newest(EPISODES)
    ep = eps[0]
    used = {card_of(x)[0] for x in eps}
    chips = '<button type="button" data-c="" aria-pressed="true">ぜんぶ</button>' + "".join(
        f'<button type="button" data-c="{c}" aria-pressed="false">{c}</button>' for c in CATS if c in used)
    cast = "".join(f'<li><div class="r{" k" if k.startswith("kane") else ""}">{chara(k)}</div><h3>{n}</h3><p>{t}</p></li>' for k, n, t in CAST)
    body = f"""<header class="hero"><div class="w">{bar()}
<div class="top"><div><h1><span>お金の</span><span>カラクリ研究所</span></h1>
<p>TikTok のお金アニメで話したことを、数字と出典つきで、もう少しくわしく説明します。</p></div>
<div class="cast4">{chara("kane1", "k", "カーネ先生", False)}{chara("tameko1", "s", "ためこ", False)}{chara("mochi", "s", "もっちま", False)}{chara("wan1", "s", "わんちまん", False)}</div></div></div></header>
<main class="w">
<a class="new" href="{e(ep['slug'])}.html">{picture(ep, False)}<div class="t"><span class="tag">いちばん新しい解説</span><h2>{e(ep['title'])}</h2><p>{posted_label(ep)}</p><span class="go">読む</span></div></a>
<h2 class="h">動画の解説をさがす</h2>
<div class="find" hidden><input id="q" type="search" placeholder="例：相続税、NISA、ローン" aria-label="言葉でさがす"><div class="chips">{chips}</div></div>
<ul class="grid">{"".join(card(x) for x in eps)}</ul>
<div class="none">{chara("wan4")}<span>見つからなかった。ほかの言葉でさがしてみて。</span></div>
<button class="more" type="button" style="display:none">もっと見る</button>
<h2 class="h">このページについて</h2>
<p>動画は1分ほどなので、細かい条件や数字は入りきりません。ここでは、動画の内容を国税庁などの公式の情報で確かめて、もう少しくわしく書いています。新しい順に並んでいます。</p>
</main>
<section class="cast"><div class="w"><h2 class="h">研究所のメンバー</h2><ul>{cast}</ul></div></section>
<script>{JS}</script>"""
    return page("", f"{CHANNEL['name']}｜お金のしくみ 解説ページ", "ショート動画で話したお金のしくみを、1話ずつ、数字と出典つきでくわしく説明しています。", body)


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {"index.html": index_page()}
    for ep in EPISODES:
        files[ep["slug"] + ".html"] = episode_page(ep)
    for name, html in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
    urls = "".join(f"<url><loc>{BASE_URL}money/{'' if n == 'index.html' else n}</loc></url>\n" for n in files)
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:  # 検索に出すページの一覧
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    print(f"built money: {len(files)} pages")


if __name__ == "__main__":
    main()
    import runpy  # 検索に出さない形にする(src/kakusu.py)
    runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kakusu.py"), run_name="__main__")
