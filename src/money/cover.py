# 一覧に出す表紙の絵を作る。TikTok の表紙(第N話/サムネ.png)の、題名とキャラの所だけを切り出す。
# 使い方: PYTHONUTF8=1 python src/money/cover.py ohaka-souzokuzei 80   (ページの slug と、制作の話の番号)
import os
import sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "money", "img", "ep")
A = "C:/Users/jin24/Documents/第二の脳/AI_ANIME_STUDIO/04_制作素材/お金アニメ/第%s話/サムネ.png"


def make(slug, n):
    im = Image.open(A % n).convert("RGB")
    im = im.resize((1080, 1920)).crop((0, 320, 1080, 1520)).resize((540, 600), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    im.save(os.path.join(OUT, slug + ".webp"), quality=80, method=6)
    print("cover:", slug, n)


if __name__ == "__main__":
    a = sys.argv[1:]
    for s, n in zip(a[::2], a[1::2]):
        make(s, n)
