# -*- coding: utf-8 -*-
# 把 raw/ 里的截图加框后放进 shots/：后台图红框、前台图青色框
import os
from PIL import Image, ImageDraw
B = os.path.dirname(os.path.abspath(__file__))
RAW, OUT = f'{B}/raw', f'{B}/shots'
os.makedirs(OUT, exist_ok=True)
RED, CYAN = (230, 0, 18), (0, 176, 240)

def backend(name, rects, crop=None):
    """后台图：画红框 → 裁掉下方空白 → 放大 1.5 倍让字清楚 → 加细灰边"""
    img = Image.open(f'{RAW}/{name}.jpg').convert('RGB')
    d = ImageDraw.Draw(img)
    for r in rects:
        d.rectangle(r, outline=RED, width=2)
    if crop:
        img = img.crop(crop)
    img = img.resize((int(img.width * 1.5), int(img.height * 1.5)), Image.LANCZOS)
    ImageDraw.Draw(img).rectangle((0, 0, img.width - 1, img.height - 1), outline=(190, 190, 190), width=1)
    img.save(f'{OUT}/{name}.png')

def phone(src, name, rects, crop=None):
    """前台手机图：裁切 → 青色重点框 → 外面一圈青色边"""
    img = Image.open(f'{RAW}/{src}').convert('RGB')
    if crop:
        img = img.crop(crop)
    d = ImageDraw.Draw(img)
    for r in rects:
        d.rectangle(r, outline=CYAN, width=4)
    d.rectangle((0, 0, img.width - 1, img.height - 1), outline=CYAN, width=4)
    img.save(f'{OUT}/{name}.png')

W = 1024
backend('station_add', [(194, 357, 990, 399)], crop=(0, 0, W, 470))
backend('station_detail', [(272, 568, 752, 623)])
backend('station_edit', [(272, 498, 752, 553)], crop=(0, 0, W, 670))
backend('ndrp_check', [(655, 373, 775, 398), (868, 374, 920, 400)])
backend('user_edit', [(520, 249, 606, 268)], crop=(0, 0, W, 480))
backend('user_list', [(402, 488, 510, 521), (742, 676, 819, 702)], crop=(0, 0, W, 704))
backend('status_log', [(876, 488, 992, 520)], crop=(0, 0, W, 690))
backend('dd_remind', [(182, 135, 930, 492)], crop=(0, 0, W, 505))
backend('featured_big', [(257, 166, 324, 198), (181, 245, 971, 330)], crop=(0, 0, W, 365))
backend('payloro_wd', [(191, 452, 961, 539)], crop=(0, 60, W, 680))
backend('payloro_rech', [(191, 335, 961, 440)], crop=(0, 0, W, 446))
backend('okplay_cat', [(478, 166, 578, 198), (190, 275, 962, 373), (4, 232, 158, 296)], crop=(0, 0, W, 400))
backend('okplay_member', [(378, 166, 479, 198), (190, 255, 962, 335)], crop=(0, 0, W, 420))
backend('dc_mail', [(178, 344, 975, 431)], crop=(0, 0, W, 505))

# 前台：存款页 banner（截图当下右上角有浏览器的尺寸提示盖住「Record」，所以从标题列下方开始裁）
phone('fe_deposit_banner_full.jpg', 'fe_dd_banner', [(14, 190, 712, 280)], crop=(0, 96, 725, 1045))
# 前台：NDRP提款 提示弹窗（规格书的静态图）
for src, name in (('ndrp_pop_ok.jpeg', 'fe_ndrp_ok'), ('ndrp_pop_wow.jpeg', 'fe_ndrp_wow')):
    im = Image.open(f'{RAW}/{src}').convert('RGB')
    ImageDraw.Draw(im).rectangle((0, 0, im.width - 1, im.height - 1), outline=CYAN, width=4)
    im.save(f'{OUT}/{name}.png')

# 前台：奖励页的大精选（实际画面）、投注站页（实际画面）
phone('fe_featured.jpg', 'fe_featured', [(22, 176, 838, 886)], crop=(0, 0, 860, 1250))
phone('fe_station.jpg', 'fe_station', [(24, 1082, 836, 1520)], crop=(0, 0, 860, 1560))
phone('fe_station_wow.jpg', 'fe_station_wow', [(24, 1082, 836, 1520)], crop=(0, 0, 860, 1560))
phone('fe_evo.jpg', 'fe_evo', [(30, 390, 830, 1494)], crop=(0, 0, 860, 1560))

# Payloro 两张图：商户号那一格遮掉（那串同时是第三方后台的登录账号，不放进报告）
from PIL import Image as _I, ImageDraw as _D
for _n, _box in (('payloro_rech', (783, 545, 889, 618)), ('payloro_wd', (697, 616, 788, 684))):
    _im = _I.open(os.path.join(OUT, _n + '.png')); _D.Draw(_im).rectangle(_box, fill=(255, 255, 255)); _im.save(os.path.join(OUT, _n + '.png'))
# Payloro 提款商户：其他商户那一栏的商户号也整栏遮掉（红色停用那列用同底色）
_im = _I.open(os.path.join(OUT, 'payloro_wd.png')); _d = _D.Draw(_im)
_d.rectangle((696, 42, 789, 720), fill=(255, 255, 255)); _d.rectangle((696, 796, 789, 893), fill=(255, 255, 255))
_d.rectangle((696, 724, 789, 792), fill=_im.getpixel((600, 780)))
_d.rectangle((288, 590, 1441, 717), outline=RED, width=3)
_im.save(os.path.join(OUT, 'payloro_wd.png'))
# NDRP 审核弹窗：规格书示意图，红框「结果账号状态」
_im = _I.open(os.path.join(RAW, 'ndrp_review_spec.jpeg')).convert('RGB'); _d = _D.Draw(_im)
_d.rectangle((60, 306, 380, 342), outline=RED, width=2)
_d.rectangle((0, 0, _im.width - 1, _im.height - 1), outline=(190, 190, 190), width=1)
_im.save(os.path.join(OUT, 'ndrp_review_spec.png'))
print(sorted(os.listdir(OUT)))
