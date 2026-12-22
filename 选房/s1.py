# -*- coding: utf-8 -*-
from PIL import Image
import os, sys

os.makedirs('out', exist_ok=True)
im = Image.open('花园楼栋图.jpg').convert('RGB')

lines = []
# sample legend swatch colors (left column inside legend)
for y in [555, 563, 570, 580, 589, 597, 606, 615, 623, 632, 641, 649, 658, 667, 675, 684, 693, 701, 710, 719, 727]:
    lines.append('legend y=%d -> %s' % (y, im.getpixel((948, y))))
open('out/sample.txt','w',encoding='utf-8').write('\n'.join(lines))
print('ok')
