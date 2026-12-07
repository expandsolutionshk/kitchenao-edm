# 公司活動到會籌備指南｜精選圖片（雜誌封面版面，跟避伏指南）
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
HERE=pathlib.Path(__file__).parent
W,H=1600,900
SB='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'; SR='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; ITAL='/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf'
def f(p,s,i=0): return ImageFont.truetype(p,s,index=i)
src=Image.open('/sessions/great-festive-darwin/mnt/Downloads/thumbsrc-corporate-event.jpg').convert('RGB')
cv=Image.new('RGB',(W,H),'#ffffff'); pw=int(W*.44)
ph=ImageOps.fit(src,(W-pw,H),Image.LANCZOS,centering=(.5,.3)); cv.paste(ph,(pw,0))
d=ImageDraw.Draw(cv); ink='#141414'
def sp(xy,t,font,fill,ls):
    x,y=xy
    for ch in t: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+ls
x0,y0=58,52
sp((x0,y0+8),'CORPORATE EVENT · 2027',f(SANS,16,3),ink,4.5)
d.rectangle((x0,y0+52,pw-58,y0+55),fill=ink)
# logo on photo (white pill)
logo=Image.open(HERE.parent.parent/'halloween-edm-2026'/'img'/'logo-header-pill.png').convert('RGBA').crop((40,21,508,99))
lh=34; logo=logo.resize((int(logo.width*lh/logo.height),lh),Image.LANCZOS)
px,py=W-48-logo.width-36,40
pill=Image.new('RGBA',(logo.width+36,lh+22),(0,0,0,0)); ImageDraw.Draw(pill).rounded_rectangle((0,0,pill.width-1,pill.height-1),radius=pill.height//2,fill=(255,255,255,255))
cv.paste(pill,(px,py),pill); cv.paste(logo,(px+18,py+11),logo)
d.text((x0,330),'公 司 活 動 到 會',font=f(SR,38,3),fill=ink)
d.text((x0-4,385),'籌備指南',font=f(SB,132,3),fill=ink)
d.rectangle((x0,600,pw-58,601),fill=ink)
d.text((x0,612),'5',font=f(ITAL,96),fill='#A8322A')
d.text((x0+78,646),'個籌備步驟',font=f(SB,48,3),fill=ink)
d.text((x0,745),'春茗｜年會｜會議茶點｜Team Building',font=f(SR,26,3),fill='#4a443d')
d.rectangle((0,0,W-1,H-1),outline=ink,width=2)
base='company-event-catering-guide-2027'
cv.save(HERE/'img'/f'{base}.jpg','JPEG',quality=88,optimize=True,progressive=True)
for w,h in [(1200,675),(800,450)]:
    cv.resize((w,h),Image.LANCZOS).save(HERE/'img'/f'{base}-{w}x{h}.jpg','JPEG',quality=86,optimize=True,progressive=True)
print('ok')
