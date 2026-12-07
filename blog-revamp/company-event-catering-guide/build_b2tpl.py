# 公司活動到會指南：套用 B2 blog 版型（封面＋右側欄）
import re, json, urllib.parse as up
exec(open('build.py',encoding='utf-8').read().split("out='<style>'")[0])   # 取得 BODY, CSS, FAQ 等
B2=open('/sessions/great-festive-darwin/mnt/Downloads/b2-christmas-food-hong-kong-WORDPRESS.html',encoding='utf-8').read()
i_kv=B2.index('<div class="kvw">'); head=B2[:i_kv]
i_tb=B2.index('<div class="tb">'); kv=B2[i_kv:i_tb]
i_tbend=B2.index('</div></div></div>',i_tb)+18; tb=B2[i_tb:i_tbend]
tail=B2[B2.index('</main>'):]
# ---- KV：避伏指南式雜誌封面（單張相）----
_EK=open('ekv.css',encoding='utf-8').read()+'.ao-ekv.a .ph .lgp{position:absolute;right:2.2cqw;top:2.2cqw;z-index:2;padding:max(5px,.8cqw) max(9px,1.4cqw);border-radius:40px;box-shadow:0 2px 8px rgba(0,0,0,.18)}.ao-ekv.a .ph .lgp .lo{height:max(16px,2.2cqw)!important;width:auto!important;max-width:none!important}.ao-ekv.a .mh{overflow:hidden}.ao-ekv.a .ph .bg{object-position:50% 30%}.ao-ekv.a .h{white-space:nowrap;font-size:8.2cqw;letter-spacing:0}.ao-ekv.a .tg{white-space:nowrap;letter-spacing:0;font-size:max(10.5px,1.75cqw)}@container (max-width:600px){.ao-ekv.a .ph .lgp{right:4cqw;top:4cqw;padding:1.2cqw 2.4cqw}.ao-ekv.a .ph .lgp .lo{height:max(16px,3.6cqw)!important}.ao-ekv.a .tg{font-size:3.4cqw}}'; _LG=open('logo.html',encoding='utf-8').read()
import urllib.parse as _u
_FT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;900&family=Playfair+Display:ital,wght@1,900&display=swap&text='+_u.quote('公司活動到會籌備指南個步驟春茗｜年會會議茶點5Team Building',safe='')+'">'
kv=(_FT+'<style>'+_EK+'</style><div class="ao-ekv a"><div class="f"><div class="pp"><div class="mh"><span>CORPORATE EVENT · 2027</span></div>'
    '<div class="kk">公司活動到會</div><div class="h">籌備指南</div><div class="n"><b>5</b><span>個籌備步驟</span></div>'
    '<div class="tg">春茗｜年會｜會議茶點｜Team Building</div></div>'
    '<div class="ph"><img class="bg" src="'+UP+'2026/11/catering-hongkong-corporate-opt.jpg" alt="公司活動到會指南 2027：Kitchen AO 公司活動到會現場" fetchpriority="high" decoding="async"><span class="lg lgp">'+_LG+'</span></div></div></div>')
tb=''
# ---- TOC ----
TOC=[('pt','第一部分','規劃及預算'),('types','01','活動類型及到會形式'),('budget','02','每位預算及額外費用'),('pt','第二部分','餐單配搭'),('menu','03','按活動選菜式'),('diet','04','素食及飲食需要'),('pt','第三部分','落實及執行'),('checklist','05','報價核對清單'),('onday','06','活動當日安排'),('timeline','07','2027 旺季預訂時間表'),('faq','08','常見問題'),('next','09','安排公司活動到會')]
toc=''.join(f'<li class="pt"><small>{b}</small>{c}</li>' if a=='pt' else f'<li><a href="#{a}"><i>{b}</i>{c}</a></li>' for a,b,c in TOC)
mtoc=f'<details class="mtoc" id="mtoc"><summary><span>本篇目錄</span><em>共 9 節</em><i>▾</i></summary><ol class="sb-toc">{toc}</ol></details>'
tail=re.sub(r'(<ol class="sb-toc"[^>]*>).*?(</ol>)',lambda m:m.group(1)+toc+m.group(2),tail,flags=re.S)
# ---- 側欄 ----
tail=tail.replace('<span>2026-12-03</span>','<span>2026-12-07</span>').replace('<span>約 12 分鐘</span>','<span>約 8 分鐘</span>')
a=tail.index('<div class="sb sbx">'); b=tail.index('<div class="sb sb-b2b">')
HOT=[('/product-category/%e5%95%86%e5%8b%99%e6%b4%bb%e5%8b%95/commercial-lunch-box/','2025/04/CAB-Commercial-Meal-Lv2_%E9%A0%81%E9%9D%A2_1-1-724x1024-1-600x600.jpg','1','員工午餐．每人一盒','商務餐盒','會議及員工午餐','108'),
 ('/product-category/%e5%95%86%e5%8b%99%e6%b4%bb%e5%8b%95/executive-premium-meal-box/','2025/04/%E8%9E%A2%E5%B9%95%E6%88%AA%E5%9C%96-2026-10-17-%E4%B8%8B%E5%8D%885.20.08-592x600.png','1','客戶會議及貴賓','高級餐盒','董事會及貴賓接待','248'),
 ('/product-category/party/refreshment-set/','2023/11/refreshmentparty-03-300x300.jpg','12–16','茶會及酒會首選','輕食宴會','Finger Food 及冷熱小食','2,688'),
 ('/product-category/party/foot-party/','2026/03/5-6_101-X-KITCHENAO-03-03-300x300.jpg','5–6','春茗及聚會','美食派對','熱盤主菜配小食及甜品','1,388')]
sbx='<div class="sb sbx hotA"><p class="sb-h">熱門到會套餐</p>'+''.join(f'<a class="sx" href="{U}{h}" {IN}><span class="sx-ph"><img src="{UP}{im}" alt="{n}" loading="lazy"></span><span class="sx-tx"><small>{tg}</small><b>{n}</b><i>{sub}</i><strong>HK$<span>{pr}</span> 起</strong><u>查看套餐</u></span></a>' for h,im,px,tg,n,sub,pr in HOT)+f'<a class="sb-all" href="{U}/corporate-catering-hk/" {IN}>查看公司到會服務</a></div>\n'
tail=tail[:a]+sbx+tail[b:]
for x,y in [('CORPORATE｜公司聖誕派對','CORPORATE｜公司到會'),('<b class="b2-t">年終派對及公司聚餐到會</b>','<b class="b2-t">公司活動及商務到會</b>'),
            ('<li>5 至 100 人，送到辦公室及場地</li>','<li>員工午餐、會議、年會及春茗</li><li>5 至 100 人，送到辦公室及場地</li>'),
            (f'<a class="b2-btn" href="{U}/catering-quote-enquiry/" target="_blank" rel="noopener">索取公司到會報價</a>',f'<a class="b2-btn" href="{U}/corporate-catering-hk/" target="_blank" rel="noopener">香港公司到會服務 ›</a>')]:
    assert x in tail,x; tail=tail.replace(x,y,1)
tail=re.sub(r'<div class="sb sb-eb xbg">.*?</div></div>\n?','',tail,count=1,flags=re.S) if False else re.sub(r'<div class="sb sb-eb xbg">.*?<span>[^<]*</span></div>\n?','',tail,count=1,flags=re.S)
assert 'EARLY88' not in tail
tail=re.sub(r'<div class="sb sb-wa xbg"><b>聖誕派對想配搭菜單？</b>告訴我們日子、人數及預算，客服為你配搭。<a href="[^"]*"',f'<div class="sb sb-wa xbg"><b>公司活動想配搭菜單？</b>告訴我們日子、人數及預算，客服為你配搭。<a href="https://wa.me/85269011987"',tail)
for x in re.findall(r'<script type="application/ld\+json">.*?</script>',B2,re.S): head=head.replace(x,''); tail=tail.replace(x,'')
# ---- 正文 ----
body=BODY.replace('<h2 id=','<h2 class="ao-h2" id=').replace('<p class="k">KITCHEN AO','<p class="kk">KITCHEN AO')
body=body.replace('<div class="aoq">\n','<div class="aoq">\n',1)
i=body.index('<div class="ans">'); body=body[:i]+mtoc+'\n'+body[i:]
css=CSS+'.b2x .hotA{background:#FBF7EE!important;border:1px solid #E8D9B2!important}.b2x .hotA .sb-h{color:#9A7B2E!important}.b2x .hotA .sx{color:#3f3a33!important;border-top:1px solid #EADFC8!important}.b2x .hotA .sx:first-of-type{border-top:0!important}.b2x .hotA .sx-ph img{aspect-ratio:1/1!important;object-fit:cover;border-radius:8px;background:#fff}.b2x .hotA .sx-tx small{color:#9A7B2E!important}.b2x .hotA .sx-tx b{color:#1A1A1A!important}.b2x .hotA .sx-tx i{color:#6b6257!important}.b2x .hotA .sx-tx strong{color:#9A7B2E!important}.b2x .hotA .sx-tx strong span{color:#1A1A1A!important}.b2x .hotA .sx-tx u{color:#9A7B2E!important;border-color:#C8A24A!important}.b2x .hotA .sb-all{color:#9A7B2E!important;border-top:1px solid #EADFC8!important;padding-top:10px}'
css=css.replace('.aoq .card .k{','.aoq .card .kk{')
css=re.sub(r'\.aoq h2\{[^}]*\}\n\.aoq h2 \.no\{[^}]*\}\n','',css)
css=css.replace('.aoq{max-width:860px;margin:0 auto;','.aoq{')
out=head+kv+tb+'<style>'+css+'</style>\n'+body+tail+LD
m=re.search(r'(&text=)([^"&]+)',out)
old=up.unquote(m.group(2)); add=''.join(sorted(set('公司活動到會籌備指南 個步驟 春茗｜年會會議茶點')-set(old)))
out=out.replace(m.group(0),m.group(1)+up.quote(old+add,safe=''),1)
open('company-event-catering-guide-BLOG-WORDPRESS.html','w',encoding='utf-8').write(out)
t=re.sub(r'<style.*?</style>|<script.*?</script>','',out,flags=re.S);t=re.sub('<[^>]+>','',t)
print(len(out),{w:t.count(w) for w in ['揀','唔','嘅','咗','睇','幾多','點樣','——','→','推介','EARLY88','你嘅品牌','酒店級']})
