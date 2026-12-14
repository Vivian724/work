# -*- coding: utf-8 -*-
# 不靠 Word 出 PDF：读 build_report.py 里同一份内容，照 Word 档的版面（A4、边界 2.54cm、
# Times New Roman＋宋体 11pt、图宽相同）排成网页，再用 Chrome 无头模式印成 PDF。
# 用法：python3 build_pdf.py 20261210
import os, sys, subprocess, html
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
DATE = sys.argv[1] if len(sys.argv) > 1 else '20261210'
src = open(f'{BASE}/build_report.py', encoding='utf-8').read().split('# ───────────────────────── 组 Word 的零件')[0]
ns = {'__file__': f'{BASE}/build_report.py'}
sys.argv = [sys.argv[0], DATE]
exec(src, ns)
REPORTS, WIDTH, FULL, SHOTS = ns['REPORTS'], ns['WIDTH'], ns['FULL'], ns['SHOTS']
OUT = f'{BASE}/pdfout'
os.makedirs(OUT, exist_ok=True)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
SIMSUN = '/Applications/Microsoft Word.app/Contents/Resources/DFonts/Simsun.ttc'

CSS = '''
@font-face { font-family: "SimSunW"; src: url("file://%s"); }
@page { size: 210mm 297mm; margin: 72pt; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: "Times New Roman", "SimSunW", "Songti SC", serif; font-size: 11pt; line-height: 14.3pt; color: #000; }
p { margin: 0 0 5pt 0; break-inside: avoid; orphans: 3; widows: 3; }
.title { text-align: center; font-weight: bold; color: #31859C; font-size: 16pt; line-height: 20pt; border-bottom: 1pt solid #31859C; padding-bottom: 4pt; margin-bottom: 12pt; }
.h { font-weight: bold; color: #1F6B2C; font-size: 12pt; line-height: 15.6pt; margin: 18pt 0 6pt 0; break-after: avoid; }
.h.pb { break-before: page; margin-top: 0; }
.p, .lbl { break-after: avoid; }
.lbl { margin-top: 6pt; }
.l1 { padding-left: 16.5pt; text-indent: -16.5pt; }
.l2 { padding-left: 38.5pt; text-indent: -22pt; }
.red { color: #FF0000; margin-top: 3pt; }
.keep { break-after: avoid; }
.img { margin: 3pt 0 8pt 0; break-inside: avoid; line-height: 13.2pt; }
.img span { background: #FFFF00; }
.img img { display: block; }
''' % SIMSUN


def build(platform, sections):
    name = f'{platform}_Version report_{DATE}'
    items = [x for sec in sections for x in sec]
    out = [f'<p class="title">{html.escape(name)}</p>']
    n = len(items)
    for i, it in enumerate(items):
        k = it[0]
        nxt = items[i + 1][0] if i + 1 < n else None
        t = html.escape(it[1])
        if k == 'h':
            out.append(f'<p class="h{" pb" if i > 0 else ""}">◆ {t}</p>')
        elif k == 'p':
            out.append(f'<p class="p">{t}</p>')
        elif k == 'lbl':
            out.append(f'<p class="lbl">{t}</p>')
        elif k == '1':
            out.append(f'<p class="l1{" keep" if nxt in ("2", "img") else ""}">{t}</p>')
        elif k == '2':
            out.append(f'<p class="l2{" keep" if nxt == "img" else ""}">{t}</p>')
        elif k == 'red':
            out.append(f'<p class="red">{t}</p>')
        elif k == 'img':
            nm = it[2]
            im = Image.open(f'{SHOTS}/{nm}.png')
            w = WIDTH.get(nm, FULL) / 12700.0
            h = w * im.height / im.width
            out.append(f'<div class="img"><span>{t}</span><img src="file://{SHOTS}/{nm}.png" style="width:{w:.2f}pt;height:{h:.2f}pt"></div>')
        else:
            raise SystemExit('未知类型 ' + k)
    page = f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>{html.escape(name)}</title><style>{CSS}</style></head><body>{"".join(out)}</body></html>'
    hp = f'{OUT}/{name}.html'
    open(hp, 'w', encoding='utf-8').write(page)
    pdf = f'{OUT}/{name}.pdf'
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--allow-file-access-from-files',
                    f'--print-to-pdf={pdf}', 'file://' + hp.replace(' ', '%20')],
                   check=True, capture_output=True, timeout=120)
    print(pdf, f'{os.path.getsize(pdf) / 1e6:.1f}MB')


for plat, secs in REPORTS.items():
    build(plat, secs)
