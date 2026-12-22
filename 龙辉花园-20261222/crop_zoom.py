# -*- coding: utf-8 -*-
import os
from PIL import Image

base = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(base, 'jpg副本')
out = os.path.join(base, 'zoom')
os.makedirs(out, exist_ok=True)

def crop(name, box, scale, tag):
    im = Image.open(os.path.join(src, name + '.jpg')).convert('RGB')
    c = im.crop(box)
    c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS)
    p = os.path.join(out, tag + '.png')
    c.save(p)
    print(tag, c.size)

# 分布图：左侧塔楼群、图例、顶部道路
crop('花园户型分布图', (100, 130, 530, 440), 3, 'dist_towers')
crop('花园户型分布图', (800, 340, 1010, 550), 3, 'dist_legend')
crop('花园户型分布图', (0, 0, 1080, 140), 2, 'dist_top')

# 各单元标准层：四个翼
wings = {
    'n': (420, 90, 630, 300),
    'w': (260, 300, 470, 470),
    'e': (610, 220, 800, 510),
    's': (370, 450, 690, 650),
}
for u in range(1, 7):
    name = '2栋%d单元标准层平面图' % u
    for w, box in wings.items():
        crop(name, box, 4, 'u%d_%s' % (u, w))
print('done')
