from PIL import Image, ImageDraw, ImageFont

W, H = 900, 470
im = Image.new('RGB', (W, H), (250, 250, 248))
d = ImageDraw.Draw(im)
f1 = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 16)
f3 = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 12)

GLASS = (60, 120, 200)
WALL = (110, 110, 110)
WIN = (200, 40, 40)
DESK = (150, 105, 65)
SUN = (235, 170, 0)
BAD = (190, 40, 40)
OK = (20, 130, 70)

PW, PH = 400, 232


def panel(x0, y0, title, title_color):
    d.rectangle((x0, y0, x0 + PW, y0 + PH), outline=(80, 80, 80), width=2)
    d.rectangle((x0, y0, x0 + PW, y0 + 10), fill=WALL)
    d.rectangle((x0 + 70, y0, x0 + 300, y0 + 6), fill=WIN)
    d.rectangle((x0, y0 + PH - 10, x0 + PW, y0 + PH), fill=GLASS)
    d.text((x0, y0 - 30), title, font=f1, fill=title_color)


def sun_arrows(x0, y0, xs):
    for x in xs:
        d.line((x, y0 + PH + 45, x, y0 + PH + 12), fill=SUN, width=3)
        d.polygon([(x, y0 + PH + 10), (x - 6, y0 + PH + 20), (x + 6, y0 + PH + 20)], fill=SUN)


# ---- A 贴窗 ----
ax, ay = 40, 80
panel(ax, ay, 'A  桌贴窗：显示器背对光  ×', BAD)
d.rectangle((ax + 66, ay + PH - 100, ax + 334, ay + PH - 10), fill=DESK)
d.rectangle((ax + 166, ay + PH - 42, ax + 234, ay + PH - 18), fill=(40, 40, 40))
sun_arrows(ax, ay, (ax + 120, ax + 200, ax + 280))
d.text((ax + 6, ay + PH + 48), '阳光直晒桌面和显示器背板：45℃+', font=f3, fill=BAD)
d.text((ax + 6, ay + PH + 66), '人眼背景是整面亮窗：屏幕发灰、刺眼', font=f3, fill=BAD)
d.text((ax + 6, ay + 14), '卧室2 窗', font=f3, fill=WIN)

# ---- B 侧光 ----
bx, by = 470, 80
panel(bx, by, 'B  桌垂直窗：侧光  √', OK)
d.rectangle((bx, by + 18, bx + 90, by + 227), fill=DESK)
d.rectangle((bx + 46, by + 90, bx + 78, by + 160), fill=(40, 40, 40))
d.ellipse((bx + 110, by + 100, bx + 150, by + 140), outline=(60, 60, 60), width=2)
sun_arrows(bx, by, (bx + 25, bx + 55, bx + 85))
d.text((bx + 6, by + PH + 48), '窗在左侧：屏幕不逆光、桌面少直射', font=f3, fill=OK)
d.text((bx + 6, by + PH + 66), '1.4m 桌沿进深摆，光从侧前方来', font=f3, fill=OK)
d.text((bx + 104, by + 14), '卧室2 窗', font=f3, fill=WIN)

d.text((40, 12), '阳台工位两种摆法（俯视示意，阳台净 2.69 × 1.55m）', font=f1, fill=(40, 40, 40))
d.text((40, H - 26), '蓝色＝封窗玻璃　红色＝卧室2 原窗　黄色＝阳光方向（假设阳台朝南；若朝西，A 的痛苦成倍增加）', font=f3, fill=(90, 90, 90))

im.save(r'F:\workaround\office-workspec\装修\阳台工位光影示意.png')
print('ok')
