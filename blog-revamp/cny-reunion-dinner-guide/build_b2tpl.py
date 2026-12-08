# 團年飯開年飯：套用 B2 blog 版型（封面＋右側欄）
import re, json, urllib.parse as up
exec(open('build.py',encoding='utf-8').read().split("out='<style>'")[0])   # 取得 BODY, CSS, FAQ 等
B2=open('/sessions/great-festive-darwin/mnt/Downloads/b2-christmas-food-hong-kong-WORDPRESS.html',encoding='utf-8').read()
i_kv=B2.index('<div class="kvw">'); head=B2[:i_kv]
i_tb=B2.index('<div class="tb">'); kv=B2[i_kv:i_tb]
i_tbend=B2.index('</div></div></div>',i_tb)+18; tb=B2[i_tb:i_tbend]
tail=B2[B2.index('</main>'):]
# ---- KV：避伏指南式雜誌封面（單張相）----
_EK=open('ekv.css',encoding='utf-8').read()+'.ao-ekv.a .ph .lgp{position:absolute;right:2.2cqw;top:2.2cqw;z-index:2;padding:max(5px,.8cqw) max(9px,1.4cqw);border-radius:40px;box-shadow:0 2px 8px rgba(0,0,0,.18)}.ao-ekv.a .ph .lgp .lo{height:max(16px,2.2cqw)!important;width:auto!important;max-width:none!important}.ao-ekv.a .mh{overflow:hidden}.ao-ekv.a .ph .bg{object-position:50% 50%}.ao-ekv.a .h{white-space:nowrap;font-size:8.2cqw;letter-spacing:0}.ao-ekv.a .tg{white-space:nowrap;letter-spacing:0;font-size:max(10.5px,1.75cqw)}@container (max-width:600px){.ao-ekv.a .ph .lgp{right:4cqw;top:4cqw;padding:1.2cqw 2.4cqw}.ao-ekv.a .ph .lgp .lo{height:max(16px,3.6cqw)!important}.ao-ekv.a .tg{font-size:3.4cqw}}'; _LG=open('logo.html',encoding='utf-8').read()
import urllib.parse as _u
_FT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;900&family=Playfair+Display:ital,wght@1,900&display=swap&text='+_u.quote('團年飯開年飯日子寓意款意頭菜式年三十年初二月日｜．5272',safe='')+'">'
kv=(_FT+'<style>'+_EK+'</style><div class="ao-ekv a"><div class="f"><div class="pp"><div class="mh"><span>CHINESE NEW YEAR · 2027</span></div>'
    '<div class="kk">團年飯．開年飯</div><div class="h">日子寓意</div><div class="n"><b>8</b><span>款意頭菜式</span></div>'
    '<div class="tg">年三十 2月5日｜年初二 2月7日</div></div>'
    '<div class="ph"><img class="bg" src="'+UP+'2023/12/20221114_AOKitchen_-321-1024x1024.jpg" alt="2027 團年飯及開年飯全攻略：意頭菜乳豬" fetchpriority="high" decoding="async"><span class="lg lgp">'+_LG+'</span></div></div></div>')
# ---- 新年封面 A2（紅金．圓章）----
KVT=dict(kk='2027 新春飯局',h='團圓開年',nb='8',ns='款意頭菜式',tg='團年飯 2月5日｜開年飯 2月7日')
import importlib.util as _iu
_sp=_iu.spec_from_file_location('kvab','make_kv_ab.py')
_src=open('make_kv_ab.py',encoding='utf-8').read().split("FONT=")[0]
_ns={}; exec(_src.replace("import sys","import sys\nsys.argv=['x']"),_ns)
_T=f'<div class="pp"><div class="mh">CHINESE NEW YEAR · 2027</div><div class="kk">{KVT["kk"]}</div><div class="h">{KVT["h"]}</div><div class="n"><b>{KVT["nb"]}</b><span>{KVT["ns"]}</span></div><div class="tg">{KVT["tg"]}</div></div>'
_IMG='<img class="bg" src="'+_ns['P']+'" alt="2027 團年飯及開年飯全攻略：意頭菜乳豬" fetchpriority="high" decoding="async">'
_sv=_ns['sv']; _L='0 0 60 130'; _F='0 0 60 60'
_txt=''.join(sorted(set(''.join(KVT.values())+'CHINESE NEW YEAR · 2027')))
_FT2='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;900&family=Playfair+Display:ital,wght@1,900&display=swap&text='+_u.quote(_txt,safe='')+'">'
kv=(_FT2+'<style>'+open('kv-ab.css',encoding='utf-8').read()+'</style>'+_ns['DEFS']+
    f'<div class="cnk a2"><div class="f"><div class="dec tex wave"></div>{_T}<div class="ph"><div class="md">{_IMG}</div></div>'+_sv('ln1','cnk-lan',_L)+_sv('ln2','cnk-lan',_L)+_sv('bl1','cnk-blg',_F)+_sv('bl2','cnk-blg',_F)+f'<span class="lg lgr">{_LG}</span></div></div>')
tb=''
# ---- TOC ----
TOC=[('pt','第一部分','團年飯'),('diff','01','團年飯與開年飯分別'),('reunion','02','2027 團年飯日子及習俗'),('dishes','03','團年飯寓意及意頭菜'),('pt','第二部分','開年飯'),('opening','04','開年飯日子及公眾假期'),('company','05','公司開年飯安排'),('pt','第三部分','新年飲食文化'),('poon-choi','06','盆菜的由來'),('faq','07','常見問題'),('next','08','開年飯到會')]
toc=''.join(f'<li class="pt"><small>{b}</small>{c}</li>' if a=='pt' else f'<li><a href="#{a}"><i>{b}</i>{c}</a></li>' for a,b,c in TOC)
mtoc=f'<details class="mtoc" id="mtoc"><summary><span>本篇目錄</span><em>共 8 節</em><i>▾</i></summary><ol class="sb-toc">{toc}</ol></details>'
tail=re.sub(r'(<ol class="sb-toc"[^>]*>).*?(</ol>)',lambda m:m.group(1)+toc+m.group(2),tail,flags=re.S)
# ---- 側欄 ----
tail=tail.replace('<span>2026-12-03</span>','<span>2026-12-07</span>').replace('<span>約 12 分鐘</span>','<span>約 6 分鐘</span>')
a=tail.index('<div class="sb sbx">'); b=tail.index('<div class="sb sb-b2b">')
HOT=[('/product/m0600-whole-spanish-style-crispy-suckling-pig-sliced-or-unsliced/','2023/12/20221114_AOKitchen_-321-600x600.jpg','1','鴻運當頭','全隻乳豬','西班牙脆嫩乳香乳豬','988'),
 ('/product/m0500-honey-glazed-german-salted-pork-knuckle-1-pcs/','2019/06/Posts-25-scaled-600x600.jpg','1','橫財就手','蜜糖德國鹹豬手','開年飯意頭主菜','388'),
 ('/product/m0315-homemade-black-truffle-butter-baked-cornish-hen-1-5-chickens/','2019/06/Posts-21-scaled-600x600.jpg','1','金雞報喜','法國黃油雞','黑松露牛油慢焗（1.5 隻）','428'),
 ('/product-category/party/foot-party/','2026/03/5-6_101-X-KITCHENAO-03-03-300x300.jpg','5–6','新春聚會','美食派對','熱盤主菜配小食及甜品','1,388')]
sbx='<div class="sb sbx hotA"><p class="sb-h">熱門到會套餐</p>'+''.join(f'<a class="sx" href="{U}{h}" {IN}><span class="sx-ph"><img src="{UP}{im}" alt="{n}" loading="lazy"></span><span class="sx-tx"><small>{tg}</small><b>{n}</b><i>{sub}</i><strong>HK$<span>{pr}</span> 起</strong><u>查看套餐</u></span></a>' for h,im,px,tg,n,sub,pr in HOT)+f'<a class="sb-all" href="{U}/corporate-catering-hk/" {IN}>查看公司到會服務</a></div>\n'
tail=tail[:a]+sbx+tail[b:]
for x,y in [('CORPORATE｜公司聖誕派對','CORPORATE｜公司到會'),('<b class="b2-t">年終派對及公司聚餐到會</b>','<b class="b2-t">公司活動及商務到會</b>'),
            ('<li>5 至 100 人，送到辦公室及場地</li>','<li>員工午餐、會議、年會及春茗</li><li>5 至 100 人，送到辦公室及場地</li>'),
            (f'<a class="b2-btn" href="{U}/catering-quote-enquiry/" target="_blank" rel="noopener">索取公司到會報價</a>',f'<a class="b2-btn" href="{U}/corporate-catering-hk/" target="_blank" rel="noopener">香港公司到會服務 ›</a>')]:
    assert x in tail,x; tail=tail.replace(x,y,1)
tail=re.sub(r'<div class="sb sb-eb xbg">.*?</div></div>\n?','',tail,count=1,flags=re.S) if False else re.sub(r'<div class="sb sb-eb xbg">.*?<span>[^<]*</span></div>\n?','',tail,count=1,flags=re.S)
assert 'EARLY88' not in tail
tail=re.sub(r'<div class="sb sb-wa xbg"><b>聖誕派對想配搭菜單？</b>告訴我們日子、人數及預算，客服為你配搭。<a href="[^"]*"',f'<div class="sb sb-wa xbg"><b>新春聚會或開年飯想配搭菜單？</b>告訴我們日子、人數及預算，客服為你配搭。<a href="https://wa.me/85269011987"',tail)
for x in re.findall(r'<script type="application/ld\+json">.*?</script>',B2,re.S): head=head.replace(x,''); tail=tail.replace(x,'')
# ---- 正文 ----
body=BODY.replace('<h2 id=','<h2 class="ao-h2" id=').replace('<p class="k">KITCHEN AO','<p class="kk">KITCHEN AO')
body=body.replace('<div class="aoq">\n','<div class="aoq">\n',1)
i=body.index('<div class="ans">'); body=body[:i]+mtoc+'\n'+body[i:]
css=CSS+'.b2x .hotA{background:#FBF7EE!important;border:1px solid #E8D9B2!important}.b2x .hotA .sb-h{color:#9A7B2E!important}.b2x .hotA .sx{color:#3f3a33!important;border-top:1px solid #EADFC8!important}.b2x .hotA .sx:first-of-type{border-top:0!important}.b2x .hotA .sx-ph img{aspect-ratio:1/1!important;object-fit:cover;border-radius:8px;background:#fff}.b2x .hotA .sx-tx small{color:#9A7B2E!important}.b2x .hotA .sx-tx b{color:#1A1A1A!important}.b2x .hotA .sx-tx i{color:#6b6257!important}.b2x .hotA .sx-tx strong{color:#9A7B2E!important}.b2x .hotA .sx-tx strong span{color:#1A1A1A!important}.b2x .hotA .sx-tx u{color:#9A7B2E!important;border-color:#C8A24A!important}.b2x .hotA .sb-all{color:#9A7B2E!important;border-top:1px solid #EADFC8!important;padding-top:10px}'
css=css.replace('.aoq .card .k{','.aoq .card .kk{')
css=re.sub(r'\.aoq h2\{[^}]*\}\n\.aoq h2 \.no\{[^}]*\}\n','',css)
css=css.replace('.aoq{max-width:860px;margin:0 auto;','.aoq{')
out=head+kv+tb+'<style>'+css+'</style>\n'+body+tail+'<style>'+open('cny-theme.css',encoding='utf-8').read()+'</style>'+LD
m=re.search(r'(&text=)([^"&]+)',out)
old=up.unquote(m.group(2)); add=''.join(sorted(set('團年飯．開年飯 日子寓意 款意頭菜式 年三十 2月5日｜年初二 2月7日')-set(old)))
out=out.replace(m.group(0),m.group(1)+up.quote(old+add,safe=''),1)
open('cny-reunion-dinner-guide-BLOG-WORDPRESS.html','w',encoding='utf-8').write(out)
t=re.sub(r'<style.*?</style>|<script.*?</script>','',out,flags=re.S);t=re.sub('<[^>]+>','',t)
print(len(out),{w:t.count(w) for w in ['揀','唔','嘅','咗','睇','幾多','點樣','——','→','推介','EARLY88','你嘅品牌','酒店級']})
