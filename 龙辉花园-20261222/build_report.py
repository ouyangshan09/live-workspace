# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

base = os.path.dirname(os.path.abspath(__file__))
doc = Document()

# ---------- 页面与字体 ----------
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2.2)
sec.left_margin = sec.right_margin = Cm(2.2)

def set_cjk(style, name, size=None, bold=None, color=None):
    style.font.name = name
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if color is not None:
        style.font.color.rgb = color
    rpr = style.element.get_or_add_rPr()
    rf = rpr.get_or_add_rFonts()
    rf.set(qn('w:eastAsia'), name)

set_cjk(doc.styles['Normal'], '微软雅黑', 10.5)
doc.styles['Normal'].paragraph_format.line_spacing = 1.25
doc.styles['Normal'].paragraph_format.space_after = Pt(4)
set_cjk(doc.styles['Title'], '微软雅黑', 20, True, RGBColor(0x1F, 0x38, 0x64))
set_cjk(doc.styles['Heading 1'], '微软雅黑', 14.5, True, RGBColor(0x1F, 0x38, 0x64))
set_cjk(doc.styles['Heading 2'], '微软雅黑', 12, True, RGBColor(0x2E, 0x54, 0x96))
doc.styles['Heading 1'].paragraph_format.space_before = Pt(12)
doc.styles['Heading 2'].paragraph_format.space_before = Pt(8)

def p(text, bold=False, size=None):
    r = doc.add_paragraph()
    run = r.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    return r

def bullet(text):
    r = doc.add_paragraph(style='List Bullet')
    r.add_run(text)
    return r

def table(headers, rows, widths, fs=9):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ''
        run = c.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(fs)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            run = cells[i].paragraphs[0].add_run(str(val))
            run.font.size = Pt(fs)
    for i, w in enumerate(widths):
        for row in t.rows:
            row.cells[i].width = Cm(w)
    return t

# ---------- 封面标题 ----------
doc.add_heading('深圳龙辉花园棚改回迁房选房分析报告', level=0)
p('—— A/B 户型多因素对比与最终建议', bold=True, size=12)
p('编制日期：2026-12-22　|　依据：公开规划/招标/环评资料 + 用户提供的户型分布图、户型平面图、标准层平面图', size=9)

# ---------- 1 概况 ----------
doc.add_heading('一、项目与房源概况', level=1)
table(['项目', '内容'], [
    ['位置', '深圳市南山区桃源街道，龙珠大道与龙井路交汇处东南侧'],
    ['回迁房源', '西区 2栋1–6单元，6 栋四叶草蝶形点式塔楼，4梯6户，约50层（限高≤150m），约1728套'],
    ['缓冲布局', '人才房/公共住房（1栋、3栋等）贴铁路布置，隔在回迁塔楼与铁路之间'],
    ['户型面积', 'A≈103㎡、A1≈103㎡、B≈105㎡；均三房两厅两卫，客厅+主卧+次卧朝主采光面，厨/卫/第三房朝另一侧'],
    ['轨道', '7号线珠光站（小区楼下，老小区距站约93m）；29号线在建，预计2028年通车，3站到南山科技园'],
    ['社区指标', '总约5056套，容积率约6.9；车位5083个（>1:1），地下三层车库；自带约4.3万㎡商业'],
], [3.2, 13.4], fs=9.5)

# ---------- 2 环境与噪音源 ----------
doc.add_heading('二、周边环境与噪音源核定（纠正"北面高铁"）', level=1)
bullet('正北：龙珠大道马路车流 + 珠光地铁站 + 深惠城际/29号线（均为地下敷设，噪音振动影响很小）。北侧噪音主体是道路交通，不是高铁。')
bullet('东/南侧：平南铁路走廊 + 西丽枢纽高铁/动车线（含货运共约9条轨道）。2025年招标公告：项目红线距铁道最近38m（最近点在东南角）；新建高铁线以既有平南线为基准向南铺设，货运线再南移；平南旧桥2026年2月已拆除。')
bullet('西北侧：高铁由东向西上跨龙珠大道、大沙河引入西丽站的高架咽喉段，距花园约200–400m，主要影响偏西北的3、4单元。')
bullet('官方降噪：回迁房远离南面高铁线布置，与铁路之间隔4栋公共住房；环评设桥面以上4m/路基4m直立声屏障数千米，另研究半封闭声屏障；绿化带+双层隔声窗。')
bullet('环评量级：既有平南货运平均1小时不足1列；贴线敏感点运营期预测53–66dB(A)。回迁塔楼在100–250m外且有缓冲塔，实际明显更低；西丽枢纽施工期（约2–4年）施工噪音为短期共同成本。')
p('各回迁塔楼到南面铁路的估算距离（总图比例尺换算，误差±20–30m）：', bold=True)
table(['单元', '1单元', '2单元', '3单元', '4单元', '5单元', '6单元'],
      [['距铁路约', '150–180m', '180–210m', '200–230m', '220–250m', '160–190m', '100–130m']],
      [2.2, 2.4, 2.4, 2.4, 2.4, 2.4, 2.4], fs=9)

# ---------- 3 分布与朝向 ----------
doc.add_heading('三、A/B 户型实际分布与朝向（图纸核对）', level=1)
p('标准层图在总图上旋转约45°（图上北翼→实地东北翼，南翼→西南翼，东翼→东南翼），已用1单元B+E、6单元A+D2等组合交叉验证。主采光面=客厅+阳台+主卧朝向。')
table(['选项', '单元', '主采光朝向', '距南面高铁', '备注'], [
    ['B', '2栋1单元', '东南', '≈150–180m', '东北角，近大门/地铁'],
    ['A', '2栋5单元', '东南', '≈160–190m', '小区内部，安静'],
    ['A1', '2栋2单元', '东南', '≈180–210m', '通勤次好'],
    ['A', '2栋4单元', '东南', '≈220–250m', '西北角，靠大沙河'],
    ['B', '2栋2单元', '西南', '≈180–210m', '主采光面背对铁路'],
    ['A', '2栋3单元', '西南', '≈200–230m', '北排中部'],
    ['A', '2栋6单元', '西南', '≈100–130m', '南排，离铁路最近'],
], [1.6, 3.0, 2.6, 3.0, 6.4], fs=9.5)
p('户型分布图（上北下南、左西右东；黄色=A、橙色=B）：', size=9)
doc.add_picture(os.path.join(base, 'jpg副本', '花园户型分布图.jpg'), width=Cm(16.2))
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

# ---------- 4 因素分析 ----------
doc.add_heading('四、七大因素分析', level=1)

doc.add_heading('4.1 深圳天气与气候', level=2)
bullet('夏长冬暖（4–10月炎热潮湿）：西南/西向午后西晒严重、空调能耗高；东南向上午阳光柔和、无西晒，气候适应性最佳。')
bullet('夏季盛行东南风：东南向迎季风、自然通风好；冬季偏北风：北侧厨/卫/次卧充当冷风缓冲，客厅主卧不受北风吹袭。')
bullet('回南天（2–3月）潮湿：中高层通风好、返潮轻；低层潮湿、霉变风险高。')
bullet('台风暴雨（7–9月）：高层风压大、窗边风哨，门窗气密水密是关键；顶层另有隔热/渗漏老化风险。')

doc.add_heading('4.2 日照', level=2)
bullet('深圳纬度约22.5°N，冬至正午太阳高度约44°；150m塔楼影长约150m。回迁塔楼间距约50–60m，南/西南向被邻塔遮挡的户型，约30层以上冬至正午才见太阳；20–30层靠上午/下午斜射获得数小时日照。')
bullet('东南向且前方开阔的1单元B、5单元A：遮挡物在150m外，20层出头日照即不错，不必为日照被迫上顶层区。')
bullet('西南向（B·2、A·3、A·6）：冬季日照被邻塔挡+夏季西晒，双重劣势，需≥30层缓解日照问题。')

doc.add_heading('4.3 楼层（总高约50层）', level=2)
table(['楼层段', '特点', '建议'], [
    ['<12层', '日照被挡、回南天潮、蚊噪/隐私/园景人流', '慎选，除非价格/面积补偿大'],
    ['12–22层', '日照渐好、出行较方便', '预算有限可选，优先东南向'],
    ['22–38层', '日照好、视野开阔、噪音适中、风可控', '甜区，首选'],
    ['38–49层', '视野/日照满，但风噪、铁路/马路噪音更直接、电梯依赖高', '景观偏好者可选'],
    ['顶层', '隔热/渗漏风险、设备层邻层', '尽量避开'],
], [2.6, 8.0, 6.0], fs=9)
bullet('对照楼层表避开避难层/设备层（超高层约每15层设一处，如15/30/45附近）的上下邻层；4梯6户50层，早晚高峰电梯等待需有预期。')

doc.add_heading('4.4 地理位置与景观', level=2)
bullet('1单元：东北角近大门，出入最便利，东南视野越过东区塔楼较开阔；代价是北临马路、近大门人流。')
bullet('5单元：内部安静档，东南朝中心花园/东区，园景+开阔视野；6单元南排但离铁路最近且西南向。')
bullet('4单元：靠西侧大沙河绿带，离铁路最远档，但近西北高架匝道；3单元北排中部，各项中庸。')

doc.add_heading('4.5 通勤', level=2)
bullet('1单元出门即大门、珠光站百米级；2单元次之；5/6单元多走3–6分钟（约500–600m），仍在步行舒适圈。')
bullet('7号线直达福田中心（车公庙等）；29号线（约2028年）通车后3站到科技园，通勤价值再上台阶。')
bullet('自驾依赖龙珠大道/沙河西路/南坪快速/京港澳高速，路网发达但龙珠大道高峰有拥堵；楼下公交龙辉花园站。')

doc.add_heading('4.6 噪音', level=2)
bullet('来源分解：北侧龙珠大道车流（1–4单元北房）；东南侧铁路（东南向户型中高层开窗可闻）；西北高架匝道（3/4单元）；施工期噪音（全体，短期）；大门/商业生活噪（1单元）。')
bullet('缓冲与治理：4栋公共住房缓冲塔+4m声屏障+绿化带+双层隔声窗；关窗室内可控制在舒适范围，开窗/阳台体验东南向中高层会受列车经过影响。')
bullet('选房原则：先保"改不了"的（朝向、通勤、楼间距日照），再治"能治"的（噪音靠隔声窗）。西晒、低层日照被挡、贴铁路是花钱难改的硬伤。')

doc.add_heading('4.7 其它宜居条件（补充）', level=2)
bullet('商业：自带4.3万㎡商业；过马路约200m华润万家；约1km半里·花海生活广场；地铁2站到西丽银座/天虹。')
bullet('教育：项目配套幼儿园/小学，具体学区与开办时间以交付时官方公布为准。')
bullet('医疗：约964m深圳瑞博尔中医院；约2.7km南方科技大学医院。')
bullet('休闲：3km内大沙河生态长廊绿道、塘朗山郊野公园、大沙河公园、桃源群众篮球网球体育公园等。')
bullet('社区：容积率6.9、5000+户高密度大盘，回迁+人才混居，物业服务质量需观察；车位比>1:1是加分项。')
bullet('产权：回迁房房产证性质、转让限制、增购面积价格按棚改政策核实，影响资产流动性。')
bullet('市政心理因素：南侧配套牵引变电所，官方称合规，主要贴线公共住房，对回迁区影响小但存在心理折价。')
bullet('建设期：西丽枢纽/29号线在建，交付前后约2–4年施工噪音与粉尘；建成后枢纽带来商业与交通升值。')

# ---------- 5 总表 ----------
doc.add_heading('五、选项优先级总表', level=1)
table(['优先级', '选项·朝向', '距铁路', '优点', '缺点', '建议楼层'], [
    ['1', 'B·1单元\n东南', '150–180m', '通勤最佳；无西晒通风好；前方开阔日照好；105㎡', '北房路噪；东南向高层开窗可闻列车', '25–38'],
    ['2', 'A·5单元\n东南', '160–190m', '内部最安静；东南开阔日照好；园景', '地铁多走3–6分钟；铁路暴露与1单元相当', '20–35'],
    ['3', 'A1·2单元\n东南', '180–210m', '通勤次好；无西晒', '东南被东区塔楼稍挡；北侧近马路', '25–38'],
    ['4', 'A·4单元\n东南', '220–250m', '离铁路最远档；靠大沙河绿带', '近西北高架匝道；通勤中等', '25–38'],
    ['5', 'B·2单元\n西南', '180–210m', '通勤好；主采光面背对铁路较静', '西晒；西南对5单元塔楼，中低层日照被挡', '≥30'],
    ['6', 'A·3单元\n西南', '200–230m', '安静、离铁路较远', '西晒；视野被挡；通勤中等', '≥30'],
    ['7', 'A·6单元\n西南', '100–130m', '园景', '离铁路最近；西晒；离地铁最远；日照被挡', '≥30'],
], [1.3, 2.6, 2.2, 5.0, 4.6, 1.9], fs=8.5)

# ---------- 6 最终建议 ----------
doc.add_heading('六、最终建议', level=1)
p('最终选择：B · 2栋1单元，25–38层（28–32层左右最佳）。', bold=True, size=12)
bullet('硬指标全优：朝向（东南无西晒）、通勤（百米级地铁）、日照（前方开阔）三项"改不了"的指标均第一；铁路150–180m+声屏障+缓冲塔，关窗室内舒适。')
bullet('短板可治：北侧路噪、东南列车声靠双层中空隔声窗解决；客厅主卧朝东南背对马路，不受路噪直接影响。')
bullet('替代条件①：若对噪音极度敏感、白天长期在家、常开窗用阳台 → 改选 A·5单元 20–35层（同样东南但无马路噪，整体更静）。')
bullet('替代条件②：若手里的B实际在2单元（西南）→ 默认改选 A·5单元；仅当能接受西晒且要≥30层时，才考虑 B·2单元。')
bullet('选层提醒：避开避难层/设备层上下邻层与顶层；1单元北房升级隔声窗。')

# ---------- 7 清单 ----------
doc.add_heading('七、选房核对清单', level=1)
bullet('核对选房资料中A/B对应的具体单元、房号与朝向（本报告朝向为图纸核对结果）。')
bullet('对照楼层表避开避难层/设备层邻层、顶层；索要日照分析表（大寒日/冬至时数）与噪音预测专章。')
bullet('确认隔声窗配置、声屏障与绿化带按规划落实；确认房产证性质/转让限制/学区。')
bullet('有条件的话，高峰时段实地体验龙珠大道噪音与施工噪音，再定楼层。')

# ---------- 8 来源 ----------
doc.add_heading('八、数据来源与说明', level=1)
sources = [
    '龙辉花园棚改施工总承包中标公告（2025-08）：红线距铁道38m、北侧地铁/深惠城际地下。 https://www.concrete365.com/n/56092415633455002.html',
    '深圳枢纽新建西丽站及相关工程环评报告书（2024-04）：4m声屏障、预测53–66dB(A)、平南货运<1列/h。 http://www.gzrailway.com.cn/upload/file/20240423/1713862127688077503.pdf',
    '南方都市报2020-08-11/08-19：南侧9条轨道、北侧城际地下、老小区11.7m、4栋公共住房缓冲、半封闭声屏障。 https://www.163.com/dy/article/FJPCLAA705129QAF.html ；https://www.163.com/dy/article/FKE9EEFT05129QAF.html',
    '专规草案问答（五）2021-05：回迁房远离南面高铁线。 http://mp.weixin.qq.com/s?__biz=Mzg2MDQ1MjY4OA==&mid=2247488262&idx=1&sn=08727630cb683af835a12be258477358',
    '规划设计方案优化稿2023-03：限高≤150m、4梯6户、双层隔声玻璃。 http://mp.weixin.qq.com/s?__biz=Mzg2MDQ1MjY4OA==&mid=2247489970&idx=1&sn=82e24c0319c3199085eed9ff840b446a',
    '回迁住房户型意见回复（一）2023-02。 http://mp.weixin.qq.com/s?__biz=Mzg2MDQ1MjY4OA==&mid=2247489643&idx=1&sn=5fe58cb120cc793aae3168d6e38b40d1',
    '棚改户型分析2025-07：2栋1–6单元回迁、52层4梯6户。 https://mp.weixin.qq.com/s?__biz=Mzk0NTYxMDQxMA==&mid=2247503243&idx=1&sn=b64f41f2f13b1010d77130efd5eff2b8',
    '南山首个大型棚改分析2025-09：珠光站地铁上盖、29号线2028、商业4.3万㎡。 https://mp.weixin.qq.com/s?__biz=MzkyNTcwOTAyNA==&mid=2247484007&idx=1&sn=f4b5eab37b0f785caee0d880ba4697ee',
    '乐有家小区详情：7号线珠光站93m。 https://daqing.leyoujia.com/xq/detail/729.html',
    '信息时报2026-02：平南铁路桥梁拆除、西丽站建设提速。 https://xxsb.gz-cmc.com/pages/2026/02/24/897cc417428e4701bfde83e40ec85651.html',
    '用户提供图纸：花园户型分布图、A/A1/B户型平面图、2栋1–6单元标准层平面图（放大核对）。',
]
for i, s in enumerate(sources, 1):
    p('[%d] %s' % (i, s), size=8.5)
p('说明：塔楼距铁路为总图比例尺估算（±20–30m）；朝向为图纸核对；最终请以官方选房资料、日照分析表与合同为准。', size=8.5)

out = os.path.join(base, '龙辉花园选房分析报告.docx')
doc.save(out)
print('saved', out)
