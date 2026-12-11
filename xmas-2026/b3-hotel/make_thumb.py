# B3 酒店到會 2026｜精選圖片 1600x900（雜誌封面版面，深色聖誕）
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
HERE=pathlib.Path(__file__).parent
W,H=1600,900
SB='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'; SR='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; ITAL='/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf'
def f(p,s,i=0): return ImageFont.truetype(p,s,index=i)
src=Image.open('/sessions/great-festive-darwin/mnt/Downloads/weekendweekly-第2位-素材/03-食物原圖/原隻烤黃油雞.jpg').convert('RGB')
cv=Image.new('RGB',(W,H),'#161210'); pw=int(W*.46)
ph=ImageOps.fit(src,(W-pw,H),Image.LANCZOS,centering=(.5,.5)); cv.paste(ph,(pw,0))
d=ImageDraw.Draw(cv); ink='#F3E6C8'; gold='#C8A24A'; red='#C0392B'
for y in range(H):  # 左欄深紅漸變
    t=y/H; d.line([(0,y),(pw,y)],fill=(int(22+38*t),int(16+4*t),int(14+4*t)))
def sp(xy,t,font,fill,ls):
    x,y=xy
    for ch in t: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+ls
x0,y0=58,52
sp((x0,y0+8),'HOTEL CHRISTMAS · 2026',f(SANS,16,3),gold,4.5)
d.rectangle((x0,y0+52,pw-58,y0+54),fill=gold)
logo=Image.open(HERE.parent.parent/'halloween-edm-2026'/'img'/'logo-header-pill.png').convert('RGBA').crop((40,21,508,99))
lh=34; logo=logo.resize((int(logo.width*lh/logo.height),lh),Image.LANCZOS)
px,py=W-48-logo.width-36,40
pill=Image.new('RGBA',(logo.width+36,lh+22),(0,0,0,0)); ImageDraw.Draw(pill).rounded_rectangle((0,0,pill.width-1,pill.height-1),radius=pill.height//2,fill=(255,255,255,255))
cv.paste(pill,(px,py),pill); cv.paste(logo,(px+18,py+11),logo)
d.text((x0,300),'酒 店 到 會 2 0 2 6',font=f(SR,38,3),fill=gold)
d.text((x0-4,355),'聖誕火雞',font=f(SB,132,3),fill=ink)
d.text((x0-2,505),'訂購比較',font=f(SB,84,3),fill=ink)
d.rectangle((x0,630,pw-58,631),fill=gold)
d.text((x0,640),'10',font=f(ITAL,96),fill=red)
d.text((x0+128,674),'間香港酒店',font=f(SB,48,3),fill=ink)
d.text((x0,775),'派對套餐｜原隻火雞｜價錢｜截單｜送貨',font=f(SR,26,3),fill='#CDBF9F')
cv.save(HERE/'img'/'hotel-christmas-turkey-hong-kong-2026.jpg','JPEG',quality=88,optimize=True,progressive=True)
cv.resize((800,450)).save('/sessions/great-festive-darwin/mnt/outputs/b3thumb.jpg')
print('ok')
