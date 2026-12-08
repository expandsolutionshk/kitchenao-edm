# 團年飯 blog 精選圖片 1600x900（A2 紅金．圓章）
import pathlib, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageOps
HERE=pathlib.Path(__file__).parent
W,H=1600,900
SB='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'; SR='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; ITAL='/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf'
def f(p,s,i=3): return ImageFont.truetype(p,s,index=i) if p.endswith('.ttc') else ImageFont.truetype(p,s)
SRC=sys.argv[1] if len(sys.argv)>1 else '/sessions/great-festive-darwin/mnt/Downloads/thumbsrc-cny-pig.jpg'
RED=(163,18,42); GOLD=(233,196,106); GOLD2=(247,206,70); CREAM=(243,221,176)
cv=Image.new('RGB',(W,H),RED); d=ImageDraw.Draw(cv,'RGBA')
# 海浪紋底紋
for row,y in enumerate(range(0,H+40,24)):
    off=24 if row%2 else 0
    for x in range(-48+off,W+48,48):
        for r,wd in [(22,3),(14,3),(6,3)]:
            d.arc((x-r,y-r,x+r,y+r),180,360,fill=(233,196,106,26),width=wd)
# 圓章相片
src=Image.open(SRC).convert('RGB')
D=600; cx,cy=1160,450
ph=ImageOps.fit(src,(D,D),Image.LANCZOS,centering=(.5,.5))
m=Image.new('L',(D,D),0); ImageDraw.Draw(m).ellipse((0,0,D-1,D-1),fill=255)
d.ellipse((cx-D//2-34,cy-D//2-34,cx+D//2+34,cy+D//2+34),fill=(233,196,106,46))
cv.paste(ph,(cx-D//2,cy-D//2),m)
d.ellipse((cx-D//2-8,cy-D//2-8,cx+D//2+8,cy+D//2+8),outline=GOLD,width=10)
# 燈籠
def lantern(x,y,s):
    d.line((x,y,x,y+20*s),fill=GOLD,width=max(2,int(2*s)))
    d.rounded_rectangle((x-11*s,y+18*s,x+11*s,y+25*s),radius=2*s,fill=GOLD)
    d.ellipse((x-27*s,y+24*s,x+27*s,y+86*s),fill=(215,38,61))
    for k in (-14,0,14): d.arc((x+k*s-14*s,y+25*s,x+k*s+14*s,y+85*s),0,360,fill=(247,206,70,150),width=max(1,int(1.5*s)))
    d.line((x-27*s,y+55*s,x+27*s,y+55*s),fill=(247,206,70,150),width=max(1,int(1.5*s)))
    d.rounded_rectangle((x-11*s,y+84*s,x+11*s,y+91*s),radius=2*s,fill=GOLD)
    d.polygon([(x-7*s,y+91*s),(x+7*s,y+91*s),(x+5*s,y+125*s),(x-5*s,y+125*s)],fill=GOLD2)
lantern(1510,-10,1.7); lantern(1395,-10,1.2)
# 梅花
def blossom(x,y,s):
    for a in range(5):
        t=math.radians(-90+72*a); px,py=x+11*s*math.cos(t),y+11*s*math.sin(t)
        d.ellipse((px-11*s,py-11*s,px+11*s,py+11*s),fill=GOLD2)
    d.ellipse((x-7*s,y-7*s,x+7*s,y+7*s),fill=(200,16,46))
blossom(840,740,2.2); blossom(915,800,1.3)
# 文字
def sp(xy,t,font,fill,ls):
    x,y=xy
    for ch in t: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+ls
x0=72
sp((x0,70),'CHINESE NEW YEAR · 2027',f(SANS,20),GOLD,5)
d.rectangle((x0,116,720,119),fill=GOLD)
sp((x0,330),'2027 新春飯局',f(SR,40),(255,255,255),10)
d.text((x0-6,392),'團圓開年',font=f(SB,150),fill=GOLD2)
d.rectangle((x0,600,720,602),fill=GOLD)
d.text((x0,612),'8',font=f(ITAL,104),fill=GOLD2)
d.text((x0+86,650),'款意頭菜式',font=f(SB,54),fill=(255,255,255))
d.text((x0,760),'團年飯 2月5日｜開年飯 2月7日',font=f(SR,32),fill=CREAM)
# logo
logo=Image.open(HERE.parent.parent/'halloween-edm-2026'/'img'/'logo-header-pill.png').convert('RGBA').crop((40,21,508,99))
lh=36; logo=logo.resize((int(logo.width*lh/logo.height),lh),Image.LANCZOS)
px,py=W-56-logo.width-40,H-56-lh-24
pill=Image.new('RGBA',(logo.width+40,lh+24),(0,0,0,0)); ImageDraw.Draw(pill).rounded_rectangle((0,0,pill.width-1,pill.height-1),radius=pill.height//2,fill=(255,255,255,255))
cv.paste(pill,(px,py),pill); cv.paste(logo,(px+20,py+12),logo)
base='cny-reunion-dinner-guide-2027'; (HERE/'img').mkdir(exist_ok=True)
cv.save(HERE/'img'/f'{base}.jpg','JPEG',quality=88,optimize=True,progressive=True)
for w,h in [(1200,675),(800,450)]:
    cv.resize((w,h),Image.LANCZOS).save(HERE/'img'/f'{base}-{w}x{h}.jpg','JPEG',quality=86,optimize=True,progressive=True)
print('ok')
