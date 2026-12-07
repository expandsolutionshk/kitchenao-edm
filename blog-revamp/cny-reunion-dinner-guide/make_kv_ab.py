# 團年飯 blog：A、B 各兩款新年封面（同一頁比較）
import sys
CSS=open('kv-ab.css',encoding='utf-8').read()
LOGO=open('logo.html',encoding='utf-8').read().strip()
if '--preview' in sys.argv: LOGO='<b style="font:800 12px Arial;letter-spacing:.08em">KITCHEN AO</b>'
P='https://aoaodelivery.com/wp-content/uploads/2023/12/20221114_AOKitchen_-321-1024x1024.jpg'
DEFS='''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="cnk-lan" viewBox="0 0 60 130"><line x1="30" y1="0" x2="30" y2="20" stroke="#E9C46A" stroke-width="2"/><rect x="19" y="18" width="22" height="7" rx="2" fill="#E9C46A"/><ellipse cx="30" cy="55" rx="27" ry="31" fill="#D7263D"/><path d="M30 25Q12 55 30 86M30 25Q48 55 30 86M30 25V86M8 55h44" stroke="#F7CE46" stroke-width="1.6" fill="none" opacity=".75"/><rect x="19" y="84" width="22" height="7" rx="2" fill="#E9C46A"/><path d="M23 91h14l-2 34h-10z" fill="#F7CE46"/></symbol>
<symbol id="cnk-cld" viewBox="0 0 160 60"><path d="M8 50h120c10 0 18-8 18-18s-8-18-18-18c-3 0-6 1-8 2-3-8-11-14-20-14-10 0-18 6-21 15-3-2-7-3-11-3-11 0-20 9-20 20 0 1 0 2 .2 3-1-.2-2-.3-3-.3-8 0-14 6-14 13M110 30c0-6 5-10 10-10s9 4 9 9-4 8-8 8-7-3-7-6M66 34c0-5 4-8 8-8s7 3 7 7" fill="none" stroke="#E9C46A" stroke-width="3" stroke-linecap="round"/></symbol>
<symbol id="cnk-blg" viewBox="0 0 60 60"><g fill="#F7CE46"><circle cx="30" cy="17" r="11"/><circle cx="42.4" cy="26" r="11"/><circle cx="37.7" cy="40.5" r="11"/><circle cx="22.3" cy="40.5" r="11"/><circle cx="17.6" cy="26" r="11"/></g><circle cx="30" cy="30" r="7" fill="#C8102E"/></symbol>
<symbol id="cnk-blr" viewBox="0 0 60 60"><g fill="#C8102E"><circle cx="30" cy="17" r="11"/><circle cx="42.4" cy="26" r="11"/><circle cx="37.7" cy="40.5" r="11"/><circle cx="22.3" cy="40.5" r="11"/><circle cx="17.6" cy="26" r="11"/></g><circle cx="30" cy="30" r="7" fill="#F7CE46"/></symbol>
<symbol id="cnk-gar" viewBox="0 0 460 120" preserveAspectRatio="xMidYMin meet"><path d="M0 6Q230 60 460 6" stroke="#C8A24A" stroke-width="2" fill="none"/><use href="#cnk-lan" x="88" y="22" width="30" height="65"/><use href="#cnk-lan" x="215" y="32" width="34" height="74"/><use href="#cnk-lan" x="345" y="22" width="30" height="65"/></symbol>
<symbol id="cnk-cn" viewBox="0 0 60 60"><path d="M2 58V2h56M10 58V10h40v24H26V26h16" fill="none" stroke="#A3122A" stroke-width="3"/></symbol>
</defs></svg>'''
T='<div class="pp"><div class="mh">CHINESE NEW YEAR · 2027</div><div class="kk">團年飯．開年飯</div><div class="h">日子寓意</div><div class="n"><b>8</b><span>款意頭菜式</span></div><div class="tg">年三十 2月5日｜年初二 2月7日</div></div>'
IMG=f'<img class="bg" src="{P}" alt="團年飯及開年飯意頭菜：乳豬寓意鴻運當頭" decoding="async">'
LG=f'<span class="lg">{LOGO}</span>'
def sv(cls,sym,vb): return f'<svg class="dec {cls}" viewBox="{vb}" aria-hidden="true"><use href="#{sym}"/></svg>'
V={
'a1':('A1 紅金．燈籠',f'<div class="cnk a1"><div class="f">{T}<div class="ph">{IMG}</div><div class="dec wv wave"></div>{sv("ln1","cnk-lan","0 0 60 130")}{sv("ln2","cnk-lan","0 0 60 130")}{sv("cl","cnk-cld","0 0 160 60")}{LG}</div></div>'),
'a2':('A2 紅金．圓章',f'<div class="cnk a2"><div class="f"><div class="dec tex wave"></div>{T}<div class="ph"><div class="md">{IMG}</div></div>{sv("ln1","cnk-lan","0 0 60 130")}{sv("ln2","cnk-lan","0 0 60 130")}{sv("bl1","cnk-blg","0 0 60 60")}{sv("bl2","cnk-blg","0 0 60 60")}<span class="lg lgr">{LOGO}</span></div></div>'),
'b1':('B1 米白．拱門',f'<div class="cnk b1"><div class="f"><div class="dec wv wave"></div>{T}<div class="ph">{IMG}</div>{sv("bl1","cnk-blr","0 0 60 60")}{sv("bl2","cnk-blr","0 0 60 60")}{LG}</div></div>'),
'b2':('B2 米白．燈籠串',f'<div class="cnk b2"><div class="f">{T}<div class="ph">{IMG}</div>{sv("gar","cnk-gar","0 0 460 120")}{sv("cn","cnk-cn","0 0 60 60")}{sv("cn2","cnk-cn","0 0 60 60")}{sv("bl1","cnk-blr","0 0 60 60")}{LG}</div></div>'),
}
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;900&family=Playfair+Display:ital,wght@1,900&display=swap">'
page=('<!doctype html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>團年飯 blog 封面方案 A1 A2 B1 B2</title>'+FONT+
 '<style>body{margin:0;background:#EEE9E0;font-family:-apple-system,"PingFang HK",sans-serif;color:#222}.wrap{max-width:1240px;margin:0 auto;padding:24px}h1{font-size:22px;margin:0 0 6px}.note{color:#666;font-size:14px;margin:0 0 24px}.opt{background:#fff;border-radius:14px;padding:18px;margin:0 0 26px}.opt h2{font-size:18px;margin:0 0 12px}.row{display:flex;gap:24px;align-items:flex-start;flex-wrap:wrap}.dk{flex:1 1 640px;max-width:780px}.mb{flex:0 0 375px}.lbl{font-size:12px;color:#888;margin:0 0 6px;letter-spacing:.1em}'+CSS+'</style></head><body>'+DEFS+
 '<div class="wrap"><h1>團年飯 vs 開年飯 2027｜封面方案</h1><p class="note">A 紅金系列、B 米白系列各兩款；左為電腦版，右為手機版。新年元素（燈籠、梅花、祥雲、海浪紋）均為原創 SVG。</p>'+
 ''.join(f'<div class="opt"><h2>{t}</h2><div class="row"><div class="dk"><p class="lbl">DESKTOP</p>{h}</div><div class="mb"><p class="lbl">MOBILE</p>{h}</div></div></div>' for t,h in V.values())+
 '</div></body></html>')
out='kv-ab-options-preview.html' if '--preview' in sys.argv else 'kv-ab-options.html'
open(out,'w',encoding='utf-8').write(page); print(out,len(page))
