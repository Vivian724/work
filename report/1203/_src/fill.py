# 量每一页「内容排到页面的百分之几」，找出下半页留白太多的页
import sys, glob
from PIL import Image, ImageOps
for pre in sys.argv[1:]:
    out=[]; n=0
    for f in sorted(glob.glob(f'pg/{pre}_*.jpg')):
        im=Image.open(f).convert('L')
        for k in range(3):
            page=im.crop((k*1400+20, 20, (k+1)*1400-20, im.height-20))
            if page.resize((1,1)).getpixel((0,0))<140: continue   # 灰底＝没有这一页
            n+=1
            box=ImageOps.invert(page).point(lambda v: 255 if v>60 else 0).getbbox()
            out.append(f'{n}:{int(box[3]/page.height*100)}')
    print(pre,' '.join(out))
