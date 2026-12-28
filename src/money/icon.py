# ホーム画面用のアイコン(money/img/icon-180.png・192・512)を、TikTokのアイコンから作る。絵を変えた時だけ動かす。
# 使い方: PYTHONUTF8=1 python src/money/icon.py
import os
from PIL import Image
I = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "money", "img")
im = Image.open("C:/Users/jin24/Documents/第二の脳/AI_ANIME_STUDIO/04_制作素材/お金アニメ/アイコン.png").convert("RGB")
# 元の絵は下が丸く切れているので、丸い線が見えない所で四角く切る(上は背景の黄色を足す)
k = im.width / 512
c = Image.new("RGB", (round(462 * k),) * 2, im.getpixel((im.width // 2, 3)))
c.paste(im, (round(-48 * k), round(27 * k)))
im = c
for s in (180, 192, 512):
    im.resize((s, s), Image.LANCZOS).save(os.path.join(I, f"icon-{s}.png"), optimize=True)
