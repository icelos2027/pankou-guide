#!/usr/bin/env python3
"""生成主屏幕图标：燕麦底色上的一块地面、几根柱子和一条虚线光标（线描），和其他几个 app 的图标同一风格。
用法：python3 tools/icons.py  → icons/apple-touch-icon.png（180）、icon-192.png、icon-512.png"""
import pathlib
from PIL import Image, ImageDraw

BG = (242, 237, 229)      # --bg 燕麦
INK = (126, 100, 71)      # --accent
SOFT = (226, 214, 196)    # 地面的浅色
S = 2048                  # 先画大图再缩小，边缘更平滑
out = pathlib.Path(__file__).resolve().parent.parent / 'icons'
out.mkdir(exist_ok=True)

img = Image.new('RGB', (S, S), BG)
d = ImageDraw.Draw(img)
u = S / 180               # 以 180 像素的设计稿为单位
w = round(5 * u)          # 线宽


def P(x, y):
    return (round(x * u), round(y * u))


def dot(pt, r):
    d.ellipse([pt[0] - r, pt[1] - r, pt[0] + r, pt[1] + r], fill=INK)


# 地面：一块斜放的平面
ground = [P(26, 136), P(122, 136), P(154, 104), P(58, 104)]
d.polygon(ground, fill=SOFT)
d.line(ground + [ground[0]], fill=INK, width=w, joint='curve')
for pt in ground:
    dot(pt, w / 2)

# 柱子：站在地面中线上，高低不一
for x, h in ((44, 34), (60, 56), (76, 26), (92, 46)):
    d.rounded_rectangle([P(x, 122 - h), P(x + 10, 122)], radius=round(1.5 * u), fill=INK)

# 光标：柱子右边的一条竖虚线，右边不画
x = 112
y = 46
while y < 128:
    d.line([P(x, y), P(x, min(y + 8, 128))], fill=INK, width=round(3.6 * u))
    y += 14

for name, size in (('apple-touch-icon.png', 180), ('icon-192.png', 192), ('icon-512.png', 512)):
    img.resize((size, size), Image.LANCZOS).save(out / name, optimize=True)
    print(out / name)
