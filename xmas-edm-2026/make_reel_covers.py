# 用法：將兩張 Reel 封面截圖放入 src/reel-1.(jpg|png)、src/reel-2.(jpg|png) 再執行
# 輸出 img/reel-1.jpg、img/reel-2.jpg（9:16，540x960，正中加播放掣）
import os,glob
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__))
W,HH=540,960
def play(im):
    ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    cx,cy,r=W//2,HH//2,74
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(0,0,0,110),outline=(255,255,255,235),width=5)
    d.polygon([(cx-20,cy-32),(cx-20,cy+32),(cx+34,cy)],fill=(255,255,255,240))
    g=Image.new('RGBA',im.size,(0,0,0,0));gd=ImageDraw.Draw(g)
    for i in range(160):
        a=int(150*(i/160)**1.6);gd.line([(0,HH-160+i),(W,HH-160+i)],fill=(0,0,0,a))
    return Image.alpha_composite(Image.alpha_composite(im.convert('RGBA'),g),ov).convert('RGB')
for n in (1,2,3):
    src=sorted(glob.glob(os.path.join(H,'src',f'reel-{n}.*')))
    if src:
        im=Image.open(src[0]).convert('RGB');w,h=im.size;t=9/16
        if w/h>t: nw=int(h*t);im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
        else: nh=int(w/t);im=im.crop((0,(h-nh)//2,w,(h-nh)//2+nh))
        im=im.resize((W,HH),Image.LANCZOS)
    else:
        im=Image.new('RGB',(W,HH),(26,26,26))
    play(im).save(os.path.join(H,'img',f'reel-{n}.jpg'),quality=80,optimize=True,progressive=True)
    print(n,'from',src[0] if src else 'placeholder')
