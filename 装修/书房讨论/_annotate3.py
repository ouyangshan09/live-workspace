from PIL import Image, ImageDraw, ImageFont

base = Image.open(r'F:\workaround\office-workspec\装修\装修平面图-105平方.png').convert('RGBA')
ov = Image.new('RGBA', base.size, (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
f1 = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 12)
f2 = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 11)
f3 = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 13)


def zone(box, color, label, sub):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=color + (55,), outline=color + (255,), width=2)
    d.rectangle((x0 + 2, y0 + 2, x0 + 66, y0 + 34), fill=color + (225,))
    d.text((x0 + 4, y0 + 3), label, font=f1, fill=(255, 255, 255, 255))
    d.text((x0 + 3, y0 + 19), sub, font=f2, fill=(255, 255, 255, 255))


zone((402, 705, 568, 793), (0, 140, 70), '工位+设备', '1.8m桌+0.6m架')
zone((570, 705, 712, 793), (90, 90, 90), '通道', '客厅门保留')
zone((714, 705, 783, 793), (110, 110, 110), '储物', '')

d.line((418, 699, 556, 699), fill=(200, 30, 30, 255), width=4)
d.rectangle((420, 668, 548, 690), fill=(200, 30, 30, 230))
d.text((424, 670), '卧室2 窗（保留）', font=f3, fill=(255, 255, 255, 255))
d.line((548, 690, 556, 698), fill=(200, 30, 30, 255), width=2)

d.rectangle((150, 855, 830, 932), fill=(255, 255, 255, 235), outline=(110, 110, 110, 255))
d.text((160, 859), '净深约 1.55m：桌深 0.6 + 椅位 0.7 = 1.3m，只剩 0.25m，桌子后面不能走人（侧身上座）', font=f2, fill=(30, 90, 160, 255))
d.text((160, 877), '净宽约 2.69m：1.8m 桌 + 0.6m 机架 = 2.4m，只剩 0.29m；封窗框还会再吃 5-10cm', font=f2, fill=(30, 110, 60, 255))
d.text((160, 895), '结论：1.8m 桌能塞下，但是“满铺”；升降桌/0.7m 深/带侧柜就放不下，建议 1.5-1.6m 或 L 形', font=f2, fill=(170, 70, 0, 255))

out = Image.alpha_composite(base, ov).convert('RGB')
out.save(r'F:\workaround\office-workspec\装修\阳台书房-1.8米桌校验.png')
print('ok')
