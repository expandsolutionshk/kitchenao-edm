# 精選圖片 1600x900：跟新 KV（聖誕插畫版）
import io, cairosvg, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from design import illustration
W,H=1600,900
SB='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'; SR='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; ITAL='/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf'
f=lambda p,s,i=4: ImageFont.truetype(p,s,index=i)
def bg(c0,c1,c2):
    im=Image.new('RGB',(W,H),c2); px=im.load()
    import math
    for y in range(H):
        for x in range(0,W):
            d=math.hypot((x-W*.72)/W,(y-H*.42)/H)/0.9
            t=min(1,d); c=[int(c0[i]+(c1[i]-c0[i])*min(1,t*2)) if t<.5 else int(c1[i]+(c2[i]-c1[i])*(t-.5)*2) for i in range(3)]
            px[x,y]=tuple(c)
    return im
def make(variant,out,eb,kk,h,nb,ns,tags):
    cols=((194,51,42),(142,27,27),(74,13,13)) if variant=='red' else ((46,107,80),(31,77,58),(15,42,31))
    im=bg(*cols).convert('RGBA'); d=ImageDraw.Draw(im); random.seed(4)
    for _ in range(170):
        x,y=random.randint(0,W),random.randint(0,H); r=random.choice([1,1,2]); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,random.randint(60,140)))
    d.rounded_rectangle((26,26,W-26,H-26),radius=18,outline=(200,162,74,150),width=2)
    svg=illustration(variant).replace('<svg class="ill"','<svg xmlns="http://www.w3.org/2000/svg"')
    il=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=900))).convert('RGBA')
    im.alpha_composite(il,(W-900-20,H-il.height-10))
    d=ImageDraw.Draw(im); x0=96
    d.line((x0,250,x0+50,250),fill=(233,196,106),width=2); xx=x0+66
    for ch in eb: d.text((xx,238),ch,font=f(SANS,20),fill=(233,196,106)); xx+=d.textlength(ch,font=f(SANS,20))+5
    xx=x0
    for ch in kk: d.text((xx,290),ch,font=f(SR,42,3),fill=(251,243,228)); xx+=d.textlength(ch,font=f(SR,42,3))+14
    d.text((x0-4,350),h,font=f(SB,138,3),fill='white')
    d.text((x0,540),nb,font=ImageFont.truetype(ITAL,110),fill=(233,196,106)); d.text((x0+40+68*len(nb),578),ns,font=f(SB,44,3),fill='white')
    xx=x0
    for t in tags:
        w=d.textlength(t,font=f(SANS,26))+40; d.rounded_rectangle((xx,700,xx+w,746),radius=23,outline=(233,196,106),width=2); d.text((xx+20,707),t,font=f(SANS,26),fill=(251,243,228)); xx+=w+12
    lg=Image.open('/sessions/great-festive-darwin/mnt/kitchenao-edm/halloween-edm-2026/img/logo-header-pill.png').convert('RGBA').crop((40,21,508,99))
    lh=34; lg=lg.resize((int(lg.width*lh/lg.height),lh),Image.LANCZOS); px,py=W-60-lg.width-36,56
    d.rounded_rectangle((px,py,px+lg.width+36,py+lh+22),radius=28,fill='white'); im.alpha_composite(lg,(px+18,py+11))
    im.convert('RGB').save('img/'+out,'JPEG',quality=88,optimize=True,progressive=True)
make('red','christmas-gift-ideas-hong-kong.jpg','CHRISTMAS GIFT GUIDE 2026','聖誕禮物推薦','送禮指南','63','款實用聖誕禮物',['女生','男生','父母','小朋友','同事'])
make('green','christmas-gift-exchange-ideas.jpg','CHRISTMAS GIFT EXCHANGE 2026','聖誕交換禮物','推薦清單','16','款 $100–500 實用之選',['MUJI','IKEA','LOG-ON','Donki'])
print('ok')
