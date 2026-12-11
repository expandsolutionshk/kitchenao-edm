# B3 KV 轉成精選圖片 1600x900（照網頁 KV 桌面版比例重畫）
import io, re, cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
exec(open('build_b3_blog.py',encoding='utf-8').read().split("KV=(")[0].split("XM=(")[0][:0])  # no-op
src=open('build_b3_blog.py',encoding='utf-8').read()
XMS=re.findall(r"<svg class=\"xm (xm-[a-z]+)[^\"]*\" (viewBox=\"[^\"]+\") aria-hidden=\"true\">(.*?)</svg>", src.split("XM=(")[1].split("KV=(")[0].replace("'+''.join(f'","").replace("{c}",""))
W,H=1600,900; cq=W/100
DL='/sessions/great-festive-darwin/mnt/Downloads/'
SB='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F=lambda s:ImageFont.truetype(SB,int(s),index=4)
R,Y,K,CREAM=(210,50,31),(247,206,70),(26,26,26),(255,248,234)
cv=Image.new('RGBA',(W,H),(255,255,255,255))
bnH=1.8*cq+5.6*cq*1.15+1.2*cq+(2.2*cq*1.2+1.4*cq+0.8*cq)
PH=int(H-bnH+5.6*cq)
def panel(img,pos,x0,w,poly,cx,name,dish,price,scale=1.0):
    im=Image.open(img).convert('RGB')
    if scale!=1.0: im=im.resize((int(im.width*scale),int(im.height*scale)))
    ph=ImageOps.fit(im,(int(w),PH),Image.LANCZOS,centering=pos).convert('RGBA')
    ov=Image.new('RGBA',ph.size); od=ImageDraw.Draw(ov)
    def a(t):
        for s,e,v0,v1 in [(0,.2,.3,0),(.2,.5,0,0),(.5,.82,0,.55),(.82,1,.55,.35)]:
            if s<=t<=e: return v0+(v1-v0)*(t-s)/(e-s)
    for y in range(PH): od.line([(0,y),(w,y)],fill=(0,0,0,int(255*a(y/PH))))
    ph=Image.alpha_composite(ph,ov)
    m=Image.new('L',ph.size,0); ImageDraw.Draw(m).polygon(poly,fill=255)
    cv.paste(ph,(int(x0),0),m)
    d=ImageDraw.Draw(cv); by=PH-9*cq
    fe=F(2.2*cq); tw=d.textlength(price,font=fe); eh=2.2*cq*1.25+0.7*cq
    ey=by-eh; d.rounded_rectangle((cx-tw/2-1.4*cq,ey,cx+tw/2+1.4*cq,by),radius=.5*cq,fill=Y)
    d.text((cx,ey+eh/2),price,font=fe,fill=K,anchor='mm')
    fs=F(1.7*cq); sy=ey-.7*cq-1.7*cq*1.2; d.text((cx,sy+1.7*cq*.6),dish,font=fs,fill='white',anchor='mm')
    fb=F(3*cq); ny=sy-.3*cq-3*cq*1.2
    sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).text((cx,ny+1.8*cq+3),name,font=fb,fill=(0,0,0,150),anchor='mm')
    cv.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(cv).text((cx,ny+1.8*cq),name,font=fb,fill='white',anchor='mm')
c5=5*cq
w1=37*cq; panel(DL+'b3-hotel-images/hotel-christmas-turkey-2026-four-seasons.jpg',(.35,.7),0,w1,[(0,0),(w1,0),(w1-c5,PH),(0,PH)],(w1-c5)/2,'四季酒店','原隻火雞','HK$3,980')
x2,w2=32.8*cq,37.4*cq; panel(DL+'b3-hotel-images/hotel-christmas-turkey-2026-mandarin-oriental.jpg',(.22,.5),x2,w2,[(c5,0),(w2,0),(w2-c5,PH),(0,PH)],x2+.5*cq+(w2-5*cq)/2,'文華東方','原隻火雞','HK$2,988')
x3=66*cq; w3=W-x3; panel(DL+'weekendweekly-第2位-素材/03-食物原圖/原隻烤黃油雞.jpg',(.5,.45),x3,w3,[(c5,0),(w3,0),(w3,PH),(0,PH)],x3+cq+(w3-cq)/2,'Kitchen AO','原隻黃油雞套餐','HK$1,688 起')
d=ImageDraw.Draw(cv)
# tag
ft=F(1.8*cq); t='2026 聖誕限定'; tw=d.textlength(t,font=ft)+.08*1.8*cq*len(t)
d.rounded_rectangle((2.2*cq,2.2*cq,2.2*cq+tw+5.4*cq,2.2*cq+1.8*cq*1.2+1.4*cq),radius=.6*cq,fill=R)
x=2.2*cq+3.6*cq
for ch in t: d.text((x,2.2*cq+.7*cq),ch,font=ft,fill='white'); x+=d.textlength(ch,font=ft)+.08*1.8*cq
# logo pill
lg=Image.open(DL+'kitchen-ao-logo-h50@2x.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); lh=int(2.4*cq); lg=lg.resize((int(lg.width*lh/lg.height),lh),Image.LANCZOS)
pw=lg.width+3.6*cq; ph_=4.6*cq; px=W-2.2*cq-pw; py=2.2*cq
d.rounded_rectangle((px,py,px+pw,py+ph_),radius=ph_/2,fill='white'); cv.alpha_composite(lg,(int(px+1.8*cq),int(py+(ph_-lh)/2)))
# banner area
bt=H-bnH; d=ImageDraw.Draw(cv); d.rectangle((0,bt+3.4*cq,W,H),fill=CREAM)
fl=F(5.6*cq); a='酒店到會 2026！'; b='10 間聖誕外賣比較'
wa=d.textlength(a,font=fl); wb=d.textlength(b,font=fl); gap=1.2*cq; tot=wa+gap+wb; lx=(W-tot)/2; ly=bt+5.6*cq*1.15/2
sw=int(1.4*cq/2)
m=Image.new('L',(W,H),0); md=ImageDraw.Draw(m)
md.text((lx,ly),a,font=fl,fill=255,anchor='lm'); md.text((lx+wa+gap,ly),b,font=fl,fill=255,anchor='lm')
def dil(mask,r):
    x=mask.filter(ImageFilter.GaussianBlur(r*0.6)).point(lambda v:255 if v>10 else 0)
    return x.filter(ImageFilter.GaussianBlur(1))
om=dil(m,sw)
shm=Image.new('L',(W,H),0); shm.paste(om,(0,int(.45*cq)))
cv.paste((0,0,0,46),(0,0),shm.point(lambda v:int(v*46/255)))
cv.paste((255,255,255,255),(0,0),om)
d=ImageDraw.Draw(cv)
d.text((lx,ly),a,font=fl,fill=R,anchor='lm'); d.text((lx+wa+gap,ly),b,font=fl,fill=K,anchor='lm')
# l2 pill
fp=F(2.2*cq); s1='4 間派對套餐＋6 間火雞連配菜'; s2='附價錢、截單日、送貨方法'
w1_=d.textlength(s1,font=fp); w2_=d.textlength(s2,font=fp)+.03*2.2*cq*len(s2); pwid=w1_+2*cq+w2_+5.6*cq; phh=2.2*cq*1.2+1.4*cq
ccx=(3*cq+W-3*cq-17*cq)/2; pt=bt+5.6*cq*1.15+1.2*cq+.7*cq
o=.3*cq+.4*cq
d.rounded_rectangle((ccx-pwid/2-o,pt-o,ccx+pwid/2+o,pt+phh+o),radius=phh,fill=K)
d.rounded_rectangle((ccx-pwid/2-.4*cq,pt-.4*cq,ccx+pwid/2+.4*cq,pt+phh+.4*cq),radius=phh,fill='white')
d.rounded_rectangle((ccx-pwid/2,pt,ccx+pwid/2,pt+phh),radius=phh,fill=K)
x=ccx-pwid/2+2.8*cq; d.text((x,pt+phh/2),s1,font=fp,fill=Y,anchor='lm'); x+=w1_+2*cq
for ch in s2: d.text((x,pt+phh/2),ch,font=fp,fill='white',anchor='lm'); x+=d.textlength(ch,font=fp)+.03*2.2*cq
# sticker
fk=F(1.5*cq); st='早鳥優惠陸續截止！'; sw_=d.textlength(st,font=fk)+2.6*cq+.6*cq; sh_=1.5*cq+1.4*cq+.6*cq
sk=Image.new('RGBA',(int(sw_+20),int(sh_+20))); kd=ImageDraw.Draw(sk)
kd.rounded_rectangle((5.6+3,5.6+3,sw_+5.6,sh_+5.6),radius=.8*cq,fill=R)
kd.rounded_rectangle((3,3,sw_,sh_),radius=.8*cq,fill='white',outline=R,width=int(.3*cq))
kd.text(((sw_+3)/2,(sh_+3)/2),st,font=fk,fill=R,anchor='mm')
sk=sk.rotate(4,resample=Image.BICUBIC,expand=True)
cv.alpha_composite(sk,(int(W-2*cq-sk.width+8),int(H-1.6*cq-sk.height+8)))
# xmas svgs
def svg(name,w):
    for n,vb,body in XMS:
        if n==name:
            s=f'<svg xmlns="http://www.w3.org/2000/svg" {vb}>{body}</svg>'
            return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=int(w)))).convert('RGBA')
hat=svg('xm-hat',5*cq).rotate(18,resample=Image.BICUBIC,expand=True); cv.alpha_composite(hat,(int(.2*cq)-6,int(.3*cq)-10))
for x,y,w in [(27,9,3.4),(58,14,2.6),(93,16,3.4),(7,20,2.4)]:
    s=svg('xm-sf',w*cq); s.putalpha(s.split()[3].point(lambda v:int(v*.9))); cv.alpha_composite(s,(int(x*cq),int(y*cq)))
tr=svg('xm-tree',5.4*cq); cv.alpha_composite(tr,(int(1.6*cq),int(H-1.4*cq-tr.height)))
gf=svg('xm-gift',4.6*cq); cv.alpha_composite(gf,(int(W-19.5*cq-gf.width),int(H-1.2*cq-gf.height)))
out='img/hotel-christmas-turkey-hong-kong-2026-kv.jpg'
cv.convert('RGB').save(out,'JPEG',quality=90,optimize=True,progressive=True)
cv.convert('RGB').resize((800,450)).save('/sessions/great-festive-darwin/mnt/outputs/b3kv.jpg')
print('ok',PH, len(XMS),[x[0] for x in XMS])
