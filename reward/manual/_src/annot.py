# Annotate a backend screenshot: red boxes + numbered badges placed in blank margins (never over content).
# usage: python3 annot.py spec.json
# spec: {"src":..., "out":..., "region":[sx0,sy0,sx1,sy1] (screenshot px), "boxes":[{"r":[x,y,w,h] (css px), "n":"1", "side":"L|R|T|B", "pad":6}]}
import json, sys
from PIL import Image, ImageDraw, ImageFont

S = 1568 / 1968.0   # screenshot px per css px
RED = (220, 38, 38)
M = 84              # margin width (image px)
R = 30              # badge radius

def font(sz):
    for p in ['/System/Library/Fonts/Helvetica.ttc', '/System/Library/Fonts/Supplemental/Arial Bold.ttf']:
        try:
            return ImageFont.truetype(p, sz, index=1) if p.endswith('.ttc') else ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()

def run(spec):
    im = Image.open(spec['src']).convert('RGB')
    sx0, sy0, sx1, sy1 = spec['region']
    S_ = spec.get('S', S)
    k = im.width / ((sx1 - sx0) / S_)         # image px per css px
    cx0, cy0 = sx0 / S_, sy0 / S_
    if spec.get('crop'):
        x, y, w, h = spec['crop']
        bx = [max(0, int((x - cx0) * k)), max(0, int((y - cy0) * k)), min(im.width, int((x + w - cx0) * k)), min(im.height, int((y + h - cy0) * k))]
        im = im.crop(bx); cx0 += bx[0] / k; cy0 += bx[1] / k
    boxes = spec.get('boxes', [])
    sides = {b.get('side', 'L') for b in boxes}
    ml = M if 'L' in sides else 0
    mr = M if 'R' in sides else 0
    mt = M if 'T' in sides else 0
    mb = M if 'B' in sides else 0
    W, H = im.width + ml + mr, im.height + mt + mb
    cv = Image.new('RGB', (W, H), (255, 255, 255))
    cv.paste(im, (ml, mt))
    d = ImageDraw.Draw(cv)
    d.rectangle([ml, mt, ml + im.width - 1, mt + im.height - 1], outline=(209, 213, 219), width=2)
    f = font(34)
    used = {'L': [], 'R': [], 'T': [], 'B': []}
    for b in boxes:
        x, y, w, h = b['r']
        p = b.get('pad', 6)
        x0 = max(ml + 3, ml + (x - cx0) * k - p); y0 = max(mt + 3, mt + (y - cy0) * k - p)
        x1 = min(ml + im.width - 4, ml + (x + w - cx0) * k + p); y1 = min(mt + im.height - 4, mt + (y + h - cy0) * k + p)
        d.rounded_rectangle([x0, y0, x1, y1], radius=8, outline=RED, width=5)
        side = b.get('side', 'L')
        if side in 'LR':
            by = min(max((y0 + y1) / 2 if (y1 - y0) < 200 else y0 + R + 4, R + 4), H - R - 4)
            for u in used[side]:
                if abs(u - by) < 2 * R + 6: by = u + 2 * R + 8
            used[side].append(by)
            bx = ml / 2 if side == 'L' else W - mr / 2
            ex = x0 if side == 'L' else x1
            d.line([bx, by, ex, by], fill=RED, width=4)
        else:
            bx = min(max((x0 + x1) / 2 if (x1 - x0) < 300 else x0 + R + 4, R + 4), W - R - 4)
            for u in used[side]:
                if abs(u - bx) < 2 * R + 6: bx = u + 2 * R + 8
            used[side].append(bx)
            by = mt / 2 if side == 'T' else H - mb / 2
            ey = y0 if side == 'T' else y1
            d.line([bx, by, bx, ey], fill=RED, width=4)
        d.ellipse([bx - R, by - R, bx + R, by + R], fill=RED)
        t = str(b['n'])
        tb = d.textbbox((0, 0), t, font=f)
        d.text((bx - (tb[0] + tb[2]) / 2, by - (tb[1] + tb[3]) / 2), t, fill=(255, 255, 255), font=f)
    cv.save(spec['out'], optimize=True)
    print(spec['out'], cv.size, 'k=%.3f' % k)

for s in json.load(open(sys.argv[1])):
    run(s)
