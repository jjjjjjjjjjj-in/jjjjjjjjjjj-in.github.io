# キャラの表の絵から、背景を抜いた絵(money/img/*.webp)を作る。絵を変えた時だけ動かす。
# 使い方: PYTHONUTF8=1 python src/money/chara.py
import os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "money", "img")
A = "C:/Users/jin24/Documents/第二の脳/AI_ANIME_STUDIO/04_制作素材/お金アニメ/"


# 腕と体のすき間など、線で囲まれて残る白い所(元の絵の座標)
HOLES = {"キャラ表/カーネ先生_表.png": [(958, 365), (1278, 350), (1440, 200), (1435, 215)]}


def cut(im, holes=()):
    a = np.asarray(im.convert("RGB")).astype(int)
    mx, mn = a.max(2), a.min(2)
    light = ((mn > 232) & (mx - mn < 12)) | ((mn > 170) & (mx - mn < 7))
    lab, n = nd.label(light)
    edge = set(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]) - {0}
    bg = np.isin(lab, list(edge))
    fg = nd.binary_fill_holes(~bg)
    for x, y in holes:
        near = lab[y - 6:y + 7, x - 6:x + 7]
        ids = near[near > 0]
        if len(ids):
            hole = lab == np.bincount(ids).argmax()
            print("hole", x, y, int(hole.sum()))
            fg &= ~nd.binary_dilation(hole, iterations=1)
    fg = nd.binary_opening(fg, iterations=1)
    return fg


def save(im, fg, name, h):
    al = Image.fromarray((nd.binary_erosion(fg, iterations=1) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8))
    r = im.convert("RGBA")
    r.putalpha(al)
    r = r.crop(al.getbbox())
    r = r.resize((round(r.width * h / r.height), h), Image.LANCZOS)
    r.save(os.path.join(OUT, name + ".webp"), quality=86, method=6)
    print(name, r.size)


def sheet(path, names, h):
    im = Image.open(A + path)
    fg = cut(im, HOLES.get(path, ()))
    lab, n = nd.label(fg)
    sz = nd.sum(fg, lab, range(1, n + 1))
    big = [i + 1 for i in np.argsort(sz)[::-1][:5]]
    big.sort(key=lambda i: nd.center_of_mass(lab == i)[1])
    for i, nm in zip(big, names):
        if nm:
            save(im, lab == i, nm, h)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    sheet("キャラ表/カーネ先生_表.png", ["kane1", None, "kane2", "kane3", "kane4"], 860)
    sheet("キャラ表/ためこ_表.png", ["tameko1", None, "tameko2", "tameko3", "tameko4"], 420)
    sheet("キャラ表/わんちまん_表.png", ["wan1", None, "wan2", "wan3", "wan4"], 420)
    im = Image.open(A + "新キャラ/もっちま_正面.png")
    fg = cut(im)
    lab, n = nd.label(fg)
    save(im, lab == (1 + int(np.argmax(nd.sum(fg, lab, range(1, n + 1))))), "mochi", 420)
