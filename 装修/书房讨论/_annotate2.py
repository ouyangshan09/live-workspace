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
    d.rectangle((x0 + 2, y0 + 2, x0 + 62, y0 + 34), fill=color + (225,))
    d.text((x0 + 4, y0 + 3), label, font=f1, fill=(255, 255, 255, 255))
    d.text((x0 + 3, y0 + 19), sub, font=f2, fill=(255, 255, 255, 255))


# 阳台全封三段
zone((402, 705, 568, 793), (95, 60, 180), '设备间', '4.3㎡ 机架')
zone((570, 705, 712, 793), (0, 145, 75), '工位', '3.7㎡ 书桌')
zone((714, 705, 783, 793), (110, 110, 110), '储物', '1.8㎡')

# 卧室2 窗
d.line((418, 699, 556, 699), fill=(200, 30, 30, 255), width=4)
d.rectangle((420, 668, 548, 690), fill=(200, 30, 30, 230))
d.text((424, 670), '卧室2 窗（保留）', font=f3, fill=(255, 255, 255, 255))
d.line((548, 690, 556, 698), fill=(200, 30, 30, 255), width=2)

# 图例
d.rectangle((150, 855, 830, 930), fill=(255, 255, 255, 235), outline=(110, 110, 110, 255))
d.text((160, 859), '封景观阳台后：西段设备间（机架靠外侧、窗前留通道）+ 中段工位（原客厅门保留）', font=f2, fill=(60, 40, 130, 255))
d.text((160, 876), '东段储物/空调位；卧室2 原窗保留，书房侧加磨砂或内置百叶玻璃隔断，采光透、隔音好', font=f2, fill=(30, 110, 60, 255))
d.text((160, 893), '前提：物业书面同意封阳台；设备间要另做排风或 1 匹空调，否则夏天 40℃+', font=f2, fill=(170, 70, 0, 255))

out = Image.alpha_composite(base, ov).convert('RGB')
out.save(r'F:\workaround\office-workspec\装修\阳台书房方案-标注.png')
print('ok')
