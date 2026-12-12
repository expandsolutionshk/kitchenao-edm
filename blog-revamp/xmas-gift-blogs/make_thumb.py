# B3／B4 精選圖片 1600x900（雜誌封面版面，跟公司活動指南）
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
HERE=pathlib.Path(__file__).parent; W,H=1600,900
SB='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'; SR='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; ITAL='/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf'
f=lambda p,s,i=0: ImageFont.truetype(p,s,index=i)
IMG='/sessions/great-festive-darwin/mnt/kitchenao-edm/pillar-templates/img/'
def make(src,base,mh,kk,h,nb,ns,tg,cen=(.5,.5),hs=132):
    s=Image.open(IMG+src).convert('RGB'); cv=Image.new('RGB',(W,H),'#ffffff'); pw=int(W*.44)
    cv.paste(ImageOps.fit(s,(W-pw,H),Image.LANCZOS,centering=cen),(pw,0)); d=ImageDraw.Draw(cv); ink='#141414'
    x0,y0=58,52; x=x0
    for ch in mh: d.text((x,y0+8),ch,font=f(SANS,16,3),fill=ink); x+=d.textlength(ch,font=f(SANS,16,3))+4.5
    d.rectangle((x0,y0+52,pw-58,y0+55),fill=ink)
    lg=Image.open(HERE.parent.parent/'halloween-edm-2026'/'img'/'logo-header-pill.png').convert('RGBA').crop((40,21,508,99))
    lh=34; lg=lg.resize((int(lg.width*lh/lg.height),lh),Image.LANCZOS); px,py=W-48-lg.width-36,40
    pill=Image.new('RGBA',(lg.width+36,lh+22)); ImageDraw.Draw(pill).rounded_rectangle((0,0,pill.width-1,pill.height-1),radius=pill.height//2,fill='white')
    cv.paste(pill,(px,py),pill); cv.paste(lg,(px+18,py+11),lg)
    d.text((x0,330),kk,font=f(SR,38,3),fill=ink); d.text((x0-4,385),h,font=f(SB,hs,3),fill=ink)
    d.rectangle((x0,600,pw-58,601),fill=ink); d.text((x0,612),nb,font=f(ITAL,96),fill='#A8322A')
    d.text((x0+40+62*len(nb),646),ns,font=f(SB,44,3),fill=ink); d.text((x0,745),tg,font=f(SR,26,3),fill='#4a443d')
    d.rectangle((0,0,W-1,H-1),outline=ink,width=2)
    cv.save(HERE/'img'/f'{base}.jpg','JPEG',quality=88,optimize=True,progressive=True)
make('xmas-lp-hero-open-v2.jpg','christmas-gift-ideas-hong-kong','CHRISTMAS GIFT GUIDE · 2026','聖 誕 禮 物 推 薦','送禮指南','50','款實用聖誕禮物','女生｜男生｜父母｜小朋友｜同事',(.5,.55))
make('xmas-lp-hero-box-v2.jpg','christmas-gift-exchange-ideas','CHRISTMAS GIFT EXCHANGE · 2026','聖 誕 交 換 禮 物','推薦清單','16','款 $100–500 實用之選','MUJI｜IKEA｜LOG-ON｜Donki',(.5,.6))
print('ok')
