from PIL import Image, ImageDraw, ImageFont

base = Image.open(r'F:\workaround\office-workspec\装修\装修平面图-105平方.png').convert('RGBA')
ov = Image.new('RGBA', base.size, (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
f1 = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 14)
f2 = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 12)


def dashed(box, color, width=3, dash=9, gap=6):
    x0, y0, x1, y1 = box
    for x in range(x0, x1, dash + gap):
        d.line((x, y0, min(x + dash, x1), y0), fill=color, width=width)
        d.line((x, y1, min(x + dash, x1), y1), fill=color, width=width)
    for y in range(y0, y1, dash + gap):
        d.line((x0, y, x0, min(y + dash, y1)), fill=color, width=width)
        d.line((x1, y, x1, min(y + dash, y1)), fill=color, width=width)


def tag(x, y, color, label, sub, w=186):
    d.rectangle((x, y, x + w, y + 40), fill=color)
    d.text((x + 5, y + 3), label, font=f1, fill=(255, 255, 255, 255))
    d.text((x + 5, y + 21), sub, font=f2, fill=(255, 255, 255, 255))


# A 餐厅（推荐）
A = (543, 290, 700, 450)
d.rectangle(A, fill=(0, 150, 80, 50), outline=(0, 150, 80, 255), width=3)
tag(548, 296, (0, 150, 80), 'A 餐厅改书房 6.9㎡', '2.55 × 2.72 m  ★推荐')

# B 阳台西段（不推荐）
B = (402, 705, 565, 793)
d.rectangle(B, fill=(210, 90, 0, 26))
dashed(B, (210, 90, 0, 255))
tag(410, 752, (210, 90, 0), 'B 阳台西段 4.3㎡', '2.7 × 1.6 m  ×不推荐', w=172)

# 底部图例
d.rectangle((150, 878, 830, 930), fill=(255, 255, 255, 230), outline=(120, 120, 120, 255))
d.text((160, 882), '★ A 推荐：餐厅改书房，唯一不动外立面、不牺牲卧室和采光的独立房间', font=f2, fill=(0, 110, 60, 255))
d.text((160, 902), '× B 不推荐：正对卧室2窗户，封后卧室2变暗房；且深圳多数小区禁止封景观阳台', font=f2, fill=(170, 70, 0, 255))

out = Image.alpha_composite(base, ov).convert('RGB')
out.save(r'F:\workaround\office-workspec\装修\书房方案-标注.png')
print('ok')
