# -*- coding: utf-8 -*-
# 自动排版：找出「下半页留白、下一页开头是一张图」的地方，
# 把那张图缩到刚好能留在上一页（最多缩到原来的 62%），写进 autofit_ok.json / autofit_wow.json。
# 用法：python3 autofit.py   （跑完再跑 run.sh 重新产生；重复几次直到没有可调的）
import glob, json, os, sys
from PIL import Image
BASE = os.path.dirname(os.path.abspath(__file__))
PAGE_EMU_H = 10692000          # A4 高度
MINR = 0.62                    # 图最多缩到原来的 62%
changed = 0
for pre in ('ok', 'wow'):
    imgs = json.load(open(f'{BASE}/out/{pre}_images.json'))
    ovf = f'{BASE}/autofit_{pre}.json'
    ovr = json.load(open(ovf)) if os.path.exists(ovf) else {}
    pages = []
    for f in sorted(glob.glob(f'{BASE}/pg/{pre}_*.jpg')):
        im = Image.open(f).convert('RGB')
        for k in range(3):
            pg = im.crop((k*1400+20, 20, (k+1)*1400-20, im.height-20))
            if pg.convert('L').resize((1, 1)).getpixel((0, 0)) < 140: continue
            pages.append(pg)
    H = pages[0].height
    info = []; gi = 0
    for pg in pages:
        px = pg.load(); W = pg.width
        rows_ink = []; rows_yel = []
        for y in range(H):
            ink = yel = 0
            for x in range(0, W, 3):
                r, g, b = px[x, y]
                if r + g + b < 600: ink += 1
            # 黄底路径一定从左边界开始：只看左边界往右一小段是不是纯黄
            for x in range(int(W*0.125), int(W*0.20), 2):
                r, g, b = px[x, y]
                if r > 235 and g > 235 and b < 100: yel += 1
            rows_ink.append(ink); rows_yel.append(yel)
        top = next((y for y in range(H) if rows_ink[y] or rows_yel[y] > 3), 0)
        bot = max((y for y in range(H) if rows_ink[y] or rows_yel[y] > 3), default=0)
        labels = []; y = 0; lastend = -99; lastpage = False
        while y < H:
            if rows_yel[y] > 25:
                y0 = y
                while y < H and rows_yel[y] > 25: y += 1
                if y - y0 >= 8:
                    if labels and labels[-1][0] == len(info) * 0 + labels[-1][0] and y0 - lastend < 16 and lastpage:
                        pass   # 路径太长折成两行：算同一条
                    else:
                        labels.append((y0, gi)); gi += 1
                    lastend = y; lastpage = True
            y += 1
        info.append((top, bot, labels))
    assert gi == len(imgs), (pre, gi, len(imgs))
    usable = max(b for _, b, _ in info) + 4
    for n in range(len(info) - 1):
        top, bot, _ = info[n]
        if bot / H > 0.80: continue
        ntop, nbot, nlabels = info[n + 1]
        if not nlabels: continue
        y1, k = nlabels[0]
        name, cx = imgs[k]
        src = Image.open(f'{BASE}/shots/{name}.png')
        cy_px = cx * src.height / src.width / PAGE_EMU_H * (H + 40)
        need = (y1 - ntop) + 26 + cy_px
        avail = usable - bot - 26
        d = need - avail
        if d <= 0: print(pre, n + 1, name, '量不出原因，略过'); continue
        ratio = (cy_px - d) / cy_px
        if ratio < MINR: print(pre, f'第{n+1}页留白：{name} 要缩到 {ratio:.2f} 才放得下，不调'); continue
        ovr[name] = int(cx * ratio * 0.97); changed += 1
        print(pre, f'第{n+1}页留白：{name} 缩到 {ratio*0.97:.2f}')
    json.dump(ovr, open(ovf, 'w'), indent=1)
print('changed', changed)
