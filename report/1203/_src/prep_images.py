# -*- coding: utf-8 -*-
# 这支脚本做的事：把刚才截的图，照上周的规矩加框
#   后台图 → 红框标重点
#   前台图 → 青色框，两张手机并排（有点击关系的中间加箭头）
# 处理完的图放到 shots/ 夹，给下一支脚本塞进 Word。
import os, glob
from PIL import Image, ImageDraw

SRC = '/var/folders/w8/wbv5zmzn4l7gv0gqf1v99n480000gn/T/claude-chrome-screenshots-ZOeGZe'
OUT = '/private/tmp/claude-501/s/276223593716/scratchpad/shots'
os.makedirs(OUT, exist_ok=True)

RED = (230, 0, 18)      # 后台重点框的颜色
CYAN = (0, 176, 240)    # 前台重点框的颜色


def src(n):
    """用截图的流水号找到原图（档名尾巴是 -编号.jpg 或 -编号.png）"""
    hits = glob.glob(f'{SRC}/screenshot-*-{n}.jpg') + glob.glob(f'{SRC}/screenshot-*-{n}.png')
    assert hits, f'找不到第 {n} 张截图'
    return Image.open(hits[0]).convert('RGB')


def boxes(img, rects, color, width=3):
    """在图上画框；rects 是一串 (左, 上, 右, 下)"""
    d = ImageDraw.Draw(img)
    for r in rects:
        d.rectangle(r, outline=color, width=width)
    return img


def backend(n, name, rects, crop=None):
    """后台图：画红框、外面加一圈细灰边，存成 PNG"""
    img = boxes(src(n), rects, RED)
    if crop:
        img = img.crop(crop)
    ImageDraw.Draw(img).rectangle((0, 0, img.width - 1, img.height - 1), outline=(190, 190, 190), width=1)
    img.save(f'{OUT}/{name}.png')


def phone(n, rects, crop_h=None):
    """前台手机图：画青色重点框，需要的话把下面空白裁掉"""
    img = boxes(src(n), rects, CYAN, 4)
    if crop_h:
        img = img.crop((0, 0, img.width, min(crop_h, img.height)))
    return img


def frame(img):
    """手机图外面加一圈青色边框"""
    ImageDraw.Draw(img).rectangle((0, 0, img.width - 1, img.height - 1), outline=CYAN, width=4)
    return img


def side_by_side(name, imgs, arrow=False, gap=70):
    """把几张手机图并排放到白底上；arrow=True 时在两张中间画箭头（表示点了会到下一张）"""
    imgs = [frame(i) for i in imgs]
    h = max(i.height for i in imgs)
    w = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
    canvas = Image.new('RGB', (w, h), 'white')
    x = 0
    d = ImageDraw.Draw(canvas)
    for k, i in enumerate(imgs):
        canvas.paste(i, (x, 0))
        x += i.width
        if k < len(imgs) - 1:
            if arrow:
                cy = h // 2
                d.line((x + 10, cy, x + gap - 14, cy), fill=CYAN, width=8)
                d.polygon([(x + gap - 6, cy), (x + gap - 28, cy - 16), (x + gap - 28, cy + 16)], fill=CYAN)
            x += gap
    canvas.save(f'{OUT}/{name}.png')


# ───────── 后台图（红框座标是照 1568×739 的截图量的）─────────
backend(1, 'ndrp_list', [(187, 170, 584, 199), (10, 618, 150, 642), (1163, 20, 1242, 42), (1392, 462, 1462, 494)], crop=(0, 0, 1568, 665))
backend(2, 'ndrp_history', [(270, 170, 375, 199), (741, 256, 1528, 286)], crop=(0, 0, 1568, 650))
backend(3, 'ndrp_cat', [(376, 170, 480, 199), (193, 218, 253, 246), (1376, 282, 1524, 652)])
backend(4, 'ndrp_stat', [(480, 170, 584, 199), (193, 262, 1530, 586)], crop=(0, 0, 1568, 610))
backend(6, 'menu_v2', [(4, 412, 152, 716)])
backend(6, 'bank_dict', [(189, 203, 235, 228), (262, 240, 376, 716), (1161, 240, 1299, 716), (1476, 272, 1504, 716)], crop=(0, 0, 1568, 560))
backend(7, 'bank_cat', [(232, 163, 328, 190), (189, 203, 235, 228)], crop=(0, 0, 1568, 470))
backend(8, 'merchant_list', [(353, 248, 430, 720)], crop=(0, 0, 1568, 600))
backend(9, 'merchant_add', [(520, 176, 850, 202), (520, 292, 850, 319)])
backend(9, 'merchant_add_plain', [], crop=(0, 0, 1568, 620))   # 给「商户# 隐藏」那条用：不画充值改版的红框
backend(10, 'disp_list', [(277, 163, 403, 190), (191, 204, 1531, 245), (1152, 293, 1430, 716)])
backend(13, 'disp_edit', [(196, 197, 412, 223), (250, 238, 1537, 720)])
backend(14, 'product_list', [(549, 194, 684, 221), (1103, 250, 1188, 716)])
backend(17, 'blindbox_cfg', [(266, 286, 530, 331), (244, 340, 572, 386), (226, 440, 1400, 584)], crop=(0, 130, 1568, 620))
backend(19, 'category_list', [(187, 198, 381, 606)], crop=(0, 0, 1568, 640))
backend(20, 'blindbox_record', [(1131, 240, 1535, 720)])
backend(21, 'reward_list_pc', [(181, 163, 327, 190), (188, 246, 362, 271), (455, 292, 558, 716), (1474, 330, 1508, 716)], crop=(0, 0, 1568, 520))
backend(22, 'reward_list_h5', [(288, 246, 362, 271), (1457, 245, 1533, 271), (644, 292, 722, 716)])
backend(23, 'featured_big', [(267, 163, 327, 190), (191, 238, 1532, 318), (1461, 203, 1532, 228)], crop=(0, 0, 1568, 430))
backend(24, 'act_category', [(179, 164, 282, 190), (561, 228, 995, 680)])
backend(25, 'passcode_be', [(290, 458, 742, 521)], crop=(0, 0, 1568, 625))
backend(26, 'lg_list', [(181, 163, 327, 190), (206, 258, 269, 283)], crop=(0, 0, 1568, 500))
backend(27, 'lg_cfg', [(296, 334, 828, 360), (244, 474, 680, 576)], crop=(0, 0, 1568, 620))
backend(28, 'lg_report', [(200, 219, 1268, 245), (207, 258, 1516, 289)], crop=(0, 0, 1568, 430))
backend(32, 'ekyc_be', [(178, 431, 1072, 457)], crop=(0, 0, 1568, 580))
# 代理邀请码列表：这张是需求单上的图（测试站还看不到新栏位），尺寸 1238×703
backend(55, 'invite_be', [(150, 192, 800, 231), (305, 242, 412, 532), (560, 242, 652, 532)], crop=(0, 0, 1238, 575))

# ───────── 前台图（青框座标是照 633×1568 的手机截图量的）─────────
# 奖励中心
side_by_side('fe_rewards', [phone(47, [(14, 126, 618, 654), (178, 672, 452, 804), (22, 836, 618, 904), (14, 930, 618, 1260)], 1272)])
# 积分商城：首页 ＋ 商品页
side_by_side('fe_pm', [phone(35, [(14, 134, 618, 216), (14, 238, 618, 492), (14, 512, 618, 848), (14, 872, 618, 1184), (14, 1208, 618, 1470)]),
                       phone(36, [(8, 90, 620, 158)])])
# Playground → 盲盒
side_by_side('fe_playground', [phone(37, [(22, 332, 612, 582)], 1380), phone(38, [], 1380)], arrow=True)
# 盲盒：Lucky Star ＋ All Prizes
side_by_side('fe_blindbox', [phone(39, [(86, 340, 548, 400), (44, 942, 592, 1026)], 1380),
                             phone(40, [(86, 340, 548, 832)], 1380)])
# 充值页：入口 ＋ Payment Bank
side_by_side('fe_deposit', [phone(42, [(8, 268, 624, 472)], 1100), phone(43, [(8, 268, 624, 472), (8, 512, 624, 662)], 1100)])
# 账户安全 → 授权登录
side_by_side('fe_security', [phone(44, [(14, 96, 618, 394), (14, 410, 618, 486), (380, 824, 602, 884)], 980),
                             phone(45, [(14, 96, 622, 434)], 980)], arrow=True)
# 顶部视觉统一：Rewards／Points Mall／Tourney 三页的上半截
side_by_side('fe_topbar', [phone(47, [(12, 16, 620, 112)], 640), phone(35, [(12, 16, 620, 112)], 640), phone(46, [(12, 16, 620, 112)], 640)], gap=40)
# 体育首页赛事卡
side_by_side('fe_sports', [phone(49, [(8, 314, 508, 642), (8, 1104, 508, 1432)], 1470)])
# Passcode 弹窗（需求单的示意图）、登录有礼弹窗（原型图）
side_by_side('fe_passcode', [src(53)])
side_by_side('fe_logingift', [src(57)])

# ───────── 12/04 第二轮重截的后台图（newshots/，1024×482）─────────
NEW = '/private/tmp/claude-501/s/276223593716/scratchpad/newshots'


def backend_new(fname, name, rects, crop=None):
    """同 backend()，但来源是 newshots/ 里的档案；放大 1.5 倍让字清楚一点"""
    img = Image.open(f'{NEW}/{fname}').convert('RGB')
    img = boxes(img, rects, RED, 2)
    if crop:
        img = img.crop(crop)
    img = img.resize((int(img.width * 1.5), int(img.height * 1.5)), Image.LANCZOS)
    ImageDraw.Draw(img).rectangle((0, 0, img.width - 1, img.height - 1), outline=(190, 190, 190), width=1)
    img.save(f'{OUT}/{name}.png')


backend_new('perm.jpg', 'ndrp_perm', [(716, 200, 866, 404)])
backend_new('h5list.jpg', 'reward_list_h5', [(196, 168, 252, 188), (738, 196, 905, 470)])
backend_new('dispedit_top.jpg', 'disp_edit_top', [(140, 136, 386, 292)], crop=(0, 0, 1024, 300))
backend_new('productlist.jpg', 'product_list', [(352, 133, 444, 153), (728, 172, 782, 345)], crop=(0, 0, 1024, 350))
backend_new('blind_top.jpg', 'blindbox_top', [(170, 214, 726, 246), (170, 352, 780, 386)], crop=(0, 0, 1024, 400))
backend_new('blind_mid.jpg', 'blindbox_cfg', [(176, 194, 262, 228), (160, 232, 392, 266), (150, 300, 916, 404), (804, 140, 834, 158)], crop=(0, 0, 1024, 420))

backend_new('invite_report.jpg', 'invite_report', [(118, 108, 664, 131), (128, 143, 1002, 167), (152, 64, 214, 82)], crop=(0, 0, 1024, 260))

backend_new('invite_list.jpg', 'invite_list', [(118, 108, 294, 131), (874, 158, 942, 284)], crop=(0, 0, 1024, 335))

print('完成，共', len(os.listdir(OUT)), '张')
