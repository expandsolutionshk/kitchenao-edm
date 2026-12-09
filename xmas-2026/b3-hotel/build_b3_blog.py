# B3 酒店到會 blog：沿用 B2 blog 版型（christmas-food-hong-kong）重新組裝
import re, json, os, urllib.parse as up
D=os.path.dirname(os.path.abspath(__file__))
B2=open('/sessions/great-festive-darwin/mnt/Downloads/b2-christmas-food-hong-kong-WORDPRESS.html',encoding='utf-8').read()
exec(open(os.path.join(D,'build_b3.py'),encoding='utf-8').read().split("def money")[0])  # 取得 H 資料（酒店列表）
H=sorted(H,key=lambda h:0 if h['t']=='set' else 1)
HNO={h['k']:i+1 for i,h in enumerate(H)}
U='https://aoaodelivery.com'; UP=U+'/wp-content/uploads/'
import re as _re2
for _h in H:
    _mx=int(_re2.findall(r'\d+',_h['pax'])[-1]); _h['per']=f"HK${_h['price']//_mx:,} 起"
IN='target="_blank" rel="noopener"'; NF='target="_blank" rel="nofollow noopener"'
IMG={'isl':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-island-shangri-la.jpg','rgke':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-royal-garden.jpg','ren':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-renaissance-harbour-view.jpg','icon':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-hotel-icon.jpg','fs':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-four-seasons.jpg','rw':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-rosewood.jpg','mo':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-mandarin-oriental.jpg','mira':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-the-mira.jpg','regal':'https://aoaodelivery.com/wp-content/uploads/2026/12/hotel-christmas-turkey-2026-regal-hotels.jpg','lh':'https://aoaodelivery.com/wp-content/uploads/2026/12/img_17961818668823.png'}
C={'isl':'派對套餐（多款主菜）','rgke':'派對套餐（多款主菜）','icon':'派對套餐（多款主菜）','ren':'火雞＋配菜','rw':'火雞＋配菜','lh':'火雞＋配菜','fs':'火雞＋配菜','mo':'火雞＋配菜','mira':'火雞＋配菜','regal':'派對套餐 A／B'}
MENU={'isl':'<b>主菜：</b>聖誕火雞（4 公斤）、蜜餞火腿（2 公斤）<br><b>海鮮：</b>阿拉斯加帝王蟹腳、法式雞尾酒龍蝦<br><b>其他：</b>法式龍蝦濃湯、忌廉小椰菜、薯蓉、紫椰菜、栗子、蘋果派','rgke':'<b>主菜：</b>聖誕火雞配栗子餡料、香烤黑毛豬扒配桃肉紅酒汁<br><b>其他：</b>三文魚刺身、凍肉芝士拼盤、芒果拿破崙、栗子樹頭蛋糕、餐酒','icon':'<b>主菜：</b>法國原隻迷你聖誕火雞（2.5 公斤）<br><b>海鮮：</b>冰鎮蟹腳、熟蝦、藍青口、熟蜆<br><b>其他：</b>GODIVA 黑朱古力聖誕小屋、氣泡酒 2 支'}
def KM(k): return (' class="kmenu"','<small>'+MENU[k]+'</small>') if k in MENU else ('','')
def EN(h): return '' if h['en']==h['name'] else '<small class="en">'+h['en']+'</small>'
NOTE={'icon':'4 至 6','ren':'5 至 8','fs':'6 至 8'}
def NT(k): return f'<small class="nt">※ 未有 8 至 10 人套餐，最大套餐為 {NOTE[k]} 人</small>' if k in NOTE else ''
def money(n): return 'HK$'+format(n,',')
def hotel(h):
    src=h['name']+(' '+h['en'] if h['en']!=h['name'] else '')
    info=[('酒店',f"{h['name']} {h['en'] if h['en']!=h['name'] else ''}（{h['area']}）".replace(' （','（')),('套餐',h['item']+(f"<br><small class=\"nt\">※ 未有 8 至 10 人套餐，最大套餐為 {NOTE[h['k']]} 人；人數較多可多訂一套或加配單點菜式。</small>" if h['k'] in NOTE else '')),('價錢',f"<b>{money(h['price'])}</b>"+(f"｜{h['offer']}" if h['offer'] else '')),('每位',h['per']),('訂購',h['order']),('送貨／自取',h['get'])]
    li=''.join(f'<li><span>{k}：</span>{v}</li>' for k,v in info)+f'<li><span>訂購頁：</span><a href="{h["url"]}" {NF}>按此前往酒店網站</a></li>'
    return (f'<h4 class="ao-h3 b3hh" id="{h["k"]}"><span class="hno">{HNO[h["k"]]}</span><span class="hl">{h["title"]}</span></h4><div class="hk-list one"><article class="hk"><h5>{h["item"]}</h5><p class="hk-d">{h["desc"]}</p>'
            f'<figure class="hk-fig"><img src="{IMG[h["k"]].replace("&","&amp;")}" alt="{h["item"]}｜{src}" loading="lazy" referrerpolicy="no-referrer"><figcaption>（圖片來源：<a href="{h["url"]}" {NF}>{src}</a>）</figcaption></figure><ul class="hk-info">{li}</ul></article></div>')
SF='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M12 5l-2-2M12 5l2-2M12 19l-2 2M12 19l2 2" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
HOLLY='<svg viewBox="0 0 48 24" aria-hidden="true"><path d="M24 12c-6-8-14-8-20-4 4 1 6 4 6 7 4-3 9-4 14-3zM24 12c6-8 14-8 20-4-4 1-6 4-6 7-4-3-9-4-14-3z" fill="#2F5D3A"/><circle cx="21" cy="13" r="3" fill="#B03426"/><circle cx="27" cy="13" r="3" fill="#B03426"/><circle cx="24" cy="9" r="3" fill="#C9372A"/></svg>'
def opt(k,h4,pics,items,cta_href,cta_txt):
    p=''.join(f'<figure><img src="{UP}{i}" alt="{n}" loading="lazy"><figcaption>{n}</figcaption></figure>' for i,n in pics)
    XS='<span class="xs">'+SF+'XMAS SPECIAL</span>'
    li=''.join(f'<li>{XS if x else ""}<a href="{h}" {IN}>{n}</a><span>{d}</span></li>' for n,d,h,x in items)
    return f'<div class="optA"><div class="a-in"><div class="a-top">{HOLLY}</div><p class="a-k">{k}</p><h4>{h4}</h4><p class="a-orn">— ✧ —</p><div class="a-pics n2">{p}</div><div class="a-sec"><ul class="">{li}</ul></div><a class="a-cta" href="{cta_href}" {IN}>{cta_txt}</a></div></div>'

# ---- 每間酒店後：酒店 vs Kitchen AO 比較框（Option C）----
TIER={'5':('5–6 人',1688,'5-6pax','20_26xmas-chick-5-6-600x600.jpg'),'8':('8–10 人',2788,'8-10pax','20_26xmas-chick-8-10-600x600.jpg')}
HT={'isl':'8','rgke':'8','ren':'5','icon':'5','fs':'8','rw':'8','mo':'8','mira':'8','regal':'8','lh':'8'}
SHORT={'isl':'港島香格里拉','rgke':'東帝苑','ren':'萬麗海景','icon':'唯港薈','fs':'四季酒店','rw':'瑰麗','mo':'文華東方','mira':'美麗華','regal':'富豪酒店','lh':'朗廷'}
GET={'可送貨':'可送貨或自取','只限自取':'只限酒店自取','須查詢':'外送須向酒店查詢'}
LINE=['Kitchen AO 是專注到會及活動餐飲的團隊，已為超過 500 間企業及機構服務。',
      '由菜單配搭、送貨時間到現場擺放，Kitchen AO 團隊可按活動需要一併安排。',
      '公司聖誕派對亦可安排服務生、飲品及 Cocktail 服務，並提供正式報價及收據。']
def vs(h,i):
    t=TIER[HT[h['k']]]; sh=SHORT[h['k']]
    if h['deliv']=='只限自取': why=f'{sh}的{"套餐" if h["t"]=="set" else "火雞"}只限自取；如派對在家中或辦公室舉行，可考慮 Kitchen AO 聖誕到會，按人數配好整套聖誕菜單，熱食保溫送到。'
    elif h['deliv']=='可送貨': why=f'{sh}可以送貨；如同時需要前菜、主食及甜品，或是公司活動要安排擺枱及服務人員，可考慮交由 Kitchen AO 聖誕到會一站式處理。'
    else: why=f'{sh}的外送安排須向酒店查詢；如想一次過確定送貨時間及整套菜單，可考慮 Kitchen AO 聖誕到會。'
    imgs=[t[3],'20_26xmas-chicken-2-768x768.jpg','20_26xmas-beef-box-768x768.jpg','20_26xmas-bowl-jai-600x600.jpg']
    fd=''.join(f'<img src="{UP}2026/11/{im}" alt="Kitchen AO 聖誕到會套餐" loading="lazy" style="animation-delay:{k*3}s">' for k,im in enumerate(imgs))
    rows=[('人數',f'{h["pax"]} 人',t[0]),('價錢',money(h['price']),f'HK${t[1]:,}'),('內容',C[h['k']],'原隻黃油雞配前菜、沙律、主食及甜品'),('取貨',GET[h['deliv']],'熱食保溫送到（12 月 12 日至 27 日）')]
    tb=''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in rows)
    return (f'<div class="b3c"><div class="fd">{fd}<span class="dt"><i></i><i></i><i></i><i></i></span></div><div class="tx">'
      f'<p class="kk">聖誕到會比較</p><p class="hh">{sh}還是 Kitchen AO 聖誕到會？</p>'
      f'<table class="cmp"><thead><tr><th></th><td>{sh}</td><td>Kitchen AO</td></tr></thead><tbody>{tb}</tbody></table>'
      f'<p class="why">{why}{LINE[i%3]}</p>'
      f'<div class="bt"><a class="cta" href="{U}/product/{t[2]}-christmas-set-golden-roast-chicken/" {IN}>查看 {t[0]}聖誕套餐 ›</a><a class="gh" href="{U}/catering-quote-enquiry/" {IN}>活動到會查詢</a></div></div></div>')
_hotel=hotel
_cnt=[0]
def hotel(h):
    i=_cnt[0]; _cnt[0]+=1
    if h['k'] in ('fs','lh','icon','mo'):
        return _hotel(h)+vs(h,i)
    T={'isl':'只限自取？8–10 人聖誕到會 HK$2,788，熱食送到',
       'rgke':'整套聖誕菜單一次配好，8–10 人 HK$2,788 起',
       'ren':'只限自取？Kitchen AO 聖誕到會直接送到家中',
       'rw':'想連前菜及甜品一併處理？8–10 人整套菜單 HK$2,788',
       'mira':'平安夜要自取？Kitchen AO 聖誕到會 12 月 12 至 27 日送貨',
       'regal':'同樣 HK$1,688，5–6 人整套聖誕菜單熱食送到'}
    D=[('20_26xmas-chicken-2-768x768.jpg','燒南乳香慢煮原隻黃油雞'),('20_26xmas-beef-box-768x768.jpg','寶箱煙燻慢煮美國牛翼板肉'),('20_26xmas-bowl-jai-600x600.jpg','雙重龍蝦三重芝士煲仔鍋飯'),('20_26xmas-korea-rice-768x768.jpg','玫瑰醬泡菜海蝦意大利飯'),('20_26xmas-prawn-salad-768x768.jpg','紅寶神石榴煙火雞胸蜜桃沙律')]
    th=''.join(f'<a href="{U}/catering/christmas/#ao-dish-details" {IN}><img src="{UP}2026/11/{im}" alt="{n}" loading="lazy"><span>{n}</span></a>' for im,n in D)
    return _hotel(h)+(f'<div class="b3oa"><div class="tx"><p class="kk">KITCHEN AO · 聖誕到會</p><p class="hh">{T[h["k"]]}</p></div>'
      f'<a class="cta" href="{U}/catering/christmas/" {IN}>查看聖誕到會套餐 ›</a><div class="sl">{th}</div></div>')
G2='#C8A24A'
VSCSS=('<style>.b2x .b3oa{display:grid;grid-template-columns:1fr auto;gap:14px 18px;align-items:center;margin:4px 0 34px;padding:18px 18px 20px;background:#FBF7EE;border-top:1px solid #C8A24A;border-bottom:1px solid #C8A24A;font-family:-apple-system,\"PingFang HK\",\"Microsoft JhengHei\",sans-serif}.b2x .b3oa p{margin:0!important}.b2x .b3oa a{text-decoration:none!important}.b2x .b3oa .kk{font-size:11px!important;letter-spacing:.24em;color:#C8A24A;font-weight:800;line-height:1.4!important}.b2x .b3oa .hh{font:900 18px/1.4 \"Songti TC\",\"Noto Serif TC\",serif!important;color:#2b2420;margin-top:4px!important}.b2x .b3oa .cta{display:inline-block;background:#1A1A1A;color:#F7CE46!important;font-weight:800;font-size:14px;padding:11px 20px;border-radius:30px;white-space:nowrap}.b2x .b3oa .sl{grid-column:1/-1;display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch}.b2x .b3oa .sl::-webkit-scrollbar{display:none}.b2x .b3oa .sl a{flex:0 0 112px;scroll-snap-align:start;text-align:center;color:#3f3a33!important;font-size:12.5px;line-height:1.35}.b2x .b3oa .sl img{width:96px!important;height:96px!important;object-fit:cover;border-radius:50%!important;display:block;margin:0 auto 8px!important;border:2px solid #fff;box-shadow:0 0 0 1px #C8A24A}@media(max-width:640px){.b2x .b3oa{grid-template-columns:1fr}.b2x .b3oa .cta{order:4;text-align:center}.b2x .b3oa .sl{order:3}}.b2x .b3c{display:grid;grid-template-columns:34% 1fr;gap:0;margin:16px 0 34px;background:#FFFBF2;border-radius:14px;overflow:hidden;border:1px solid #E8D9B2;box-shadow:0 4px 18px rgba(120,90,30,.08);color:#3f3a33;font-family:-apple-system,"PingFang HK","Microsoft JhengHei",sans-serif;container-type:inline-size}'
 '.b2x .b3c p{margin:0!important}.b2x .b3c a{text-decoration:none!important}'
 '.b2x .b3c .fd{position:relative;align-self:start;aspect-ratio:1/1;margin:18px 0 18px 18px;border-radius:10px;overflow:hidden;background:#f1e8d6}'
 '.b2x .b3c .fd img{position:absolute;inset:0;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover;margin:0!important;border-radius:0!important;box-shadow:none!important;opacity:0;animation:b3f 12s infinite}'
 '@keyframes b3f{0%{opacity:0}4%{opacity:1}25%{opacity:1}29%{opacity:0}100%{opacity:0}}'
 '.b2x .b3c .dt{position:absolute;left:0;right:0;bottom:8px;display:flex;justify-content:center;gap:6px}.b2x .b3c .dt i{width:6px;height:6px;border-radius:50%;background:rgba(255,255,255,.6)}'
 '.b2x .b3c .tx{padding:18px 20px 20px}'
 '.b2x .b3c .kk{font-size:11px!important;letter-spacing:.22em;color:#9A7B2E;font-weight:800;line-height:1.4!important}'
 '.b2x .b3c .hh{font:900 19px/1.35 -apple-system,"PingFang HK","Microsoft JhengHei",sans-serif!important;color:#1A1A1A;margin-top:4px!important}'
 '.b2x .b3c .cmp{width:100%;border-collapse:collapse;margin:12px 0 10px!important;font-size:13.5px!important;line-height:1.5;background:none!important;border:0!important}'
 '.b2x .b3c .cmp th,.b2x .b3c .cmp td{border:0!important;border-bottom:1px solid #EFE3C6!important;padding:8px 10px!important;text-align:left;vertical-align:top;background:none!important;color:#3f3a33}'
 '.b2x .b3c .cmp tr>th:first-child{color:#9A7B2E;font-weight:700;width:3.4em;white-space:nowrap;padding-left:0!important}'
 '.b2x .b3c .cmp thead,.b2x .b3c .cmp tr,.b2x .b3c .cmp thead th,.b2x .b3c .cmp thead td{background:none!important;background-color:transparent!important}.b2x .b3c .cmp thead td{font-weight:800;color:#1A1A1A!important;font-size:13px}.b2x .b3c .cmp thead td:last-child,.b2x .b3c .cmp tbody td:last-child{background:#FBEFCF!important;color:#5A3E0E!important;font-weight:700}.b2x .b3c .cmp thead td:last-child{border-radius:8px 8px 0 0}'
 '.b2x .b3c .why{font-size:14px!important;line-height:1.75!important;color:#5c544a}'
 '.b2x .b3c .bt{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}'
 '.b2x .b3c .cta{display:inline-block;background:#1A1A1A;color:#F7CE46!important;font-weight:800;font-size:14px;padding:10px 18px;border-radius:30px}'
 '.b2x .b3c .gh{display:inline-block;border:1px solid #1A1A1A;color:#1A1A1A!important;background:#fff;font-weight:700;font-size:14px;padding:9px 16px;border-radius:30px}'
 '@media(max-width:640px){.b2x .b3c{grid-template-columns:1fr}.b2x .b3c .fd{margin:14px 14px 0;width:auto}.b2x .b3c .tx{padding:14px 14px 18px}.b2x .b3c .cmp{font-size:12.5px!important}.b2x .b3c .cmp th,.b2x .b3c .cmp td{padding:6px 5px!important}.b2x .b3c .bt a{flex:1 1 auto;text-align:center}}'
 '</style>')


# ---- 首頁式聖誕套餐區（3 套餐＋聖誕樹拼盤）----
PU=U+'/product/'
XS=[('2026-XMAS-IG-11-768x960.jpg','聖誕寶藏箱','煙燻慢煮美國牛翼板肉盛宴','5-40 人．全港限量 100 個','以復古寶箱原箱送上',
     [('5–6','5-6pax-christmas-set-treasure-box-beef','1,928'),('8–10','8-10pax-christmas-set-treasure-box-beef','3,028'),('12–16','12-16pax-christmas-set-treasure-box-beef','4,588'),('18–22','18-22pax-christmas-set-treasure-box-beef','5,888'),('26–30','26-30pax-christmas-set-treasure-box-beef','7,888'),('35–40','35-40pax-christmas-set-treasure-box-beef','9,888')],'立即配搭菜式','人'),
    ('2026-XMAS-IG-10-768x960.jpg','聖誕金雞獻禮','燒南乳香慢煮原隻黃油雞','5-40 人．全港限量 100 個','以專屬木箱原盒送上',
     [('5–6','5-6pax-christmas-set-golden-roast-chicken','1,688'),('8–10','8-10pax-christmas-set-golden-roast-chicken','2,788'),('12–16','12-16pax-christmas-set-golden-roast-chicken','4,248'),('18–22','18-22pax-christmas-set-golden-roast-chicken','5,588'),('26–30','26-30pax-christmas-set-golden-roast-chicken','7,388'),('35–40','35-40pax-christmas-set-golden-roast-chicken','9,288')],'立即配搭菜式','人'),
    ('2026-XMAS-IG-16-768x960.jpg','聖誕開箱雙寶','燒南乳香慢煮原隻黃油雞 × 煙燻慢煮美國牛翼板肉','48-100 人．年尾大型派對首選','兩大主菜同場，以寶箱及專屬木箱送上',
     [('48–54','48-54pax-christmas-set-twin-treasures-chicken-beef','12,418'),('63–68','63-68pax-christmas-set-twin-treasures-chicken-beef','15,368'),('78–85','78-85pax-christmas-set-twin-treasures-chicken-beef','19,548'),('90–100','90-100pax-christmas-set-twin-treasures-chicken-beef','22,888')],'立即配搭菜式','人'),
    ('IMG_3545-600x600.jpg','聖誕樹芝士火腿拼盤','Coppa・Salame・Pepperoni','聖誕神秘單品．所有聖誕套餐均可加配','三款火腿配迷你水牛芝士、生果及橄欖，砌成立體聖誕樹',
     [('M','christmas-tree-cold-cut-cheese-platter','1,188'),('L','christmas-tree-cold-cut-cheese-platter','1,888'),('XL','christmas-tree-cold-cut-cheese-platter','4,288')],'立即加配','')]
def xrow(im,nm,sub,tag,desc,tiers,cta,unit):
    z0,s0,p0=tiers[0]; ad=' ad' if unit=='' else ''
    btn=''.join(f'<button type="button" class="xt{" on" if i==0 else ""}" data-u="{PU}{sl}/" data-p="{pr}" data-z="{z}">{z}{(" "+unit) if unit else ""}</button>' for i,(z,sl,pr) in enumerate(tiers))
    return (f'<div class="se{ad}"><a class="ph" href="{PU}{s0}/" {IN}><img src="{UP}2026/11/{im}" alt="{nm}．{sub}" loading="lazy"><span class="px"><b>{z0}</b><i>{"pax" if unit else "size"}</i></span></a>'
            f'<div><span class="tag">{tag}</span><b>{nm}．<i>{sub}</i></b><p>{desc}</p><div class="pr">HK$<em>{p0}</em></div>'
            f'<div class="sz n{len(tiers) if len(tiers)!=4 else 4}">{btn}</div><p class="go"><a class="xgo" href="{PU}{s0}/" {IN}>{cta} ›</a></p></div></div>')
XSEC=('<div class="b3x"><div class="hd"><small>KITCHEN AO · CHRISTMAS 2026</small><p class="ttl">Kitchen AO 聖誕到會套餐</p><p class="sub">三大聖誕套餐系列，每款均可配八款 XMAS SPECIAL 全新菜式；12 月 12 日至 27 日熱食保溫送到全港。</p></div>'
      +''.join(xrow(*x) for x in XS)
      +f'<div class="ft"><a class="lp" href="{U}/catering/christmas/" {IN}>查看聖誕套餐系列介紹 ›</a></div></div>')
XCSS=('<style>.b2x .b3x{background:#111;color:#EDE6D8;border-radius:14px;padding:26px 26px 20px;margin:22px 0 34px;font-family:-apple-system,"PingFang HK","Microsoft JhengHei",sans-serif}'
 '.b2x .b3x p{margin:0!important}.b2x .b3x a{text-decoration:none!important}'
 '.b2x .b3x .hd{text-align:center;margin-bottom:12px}.b2x .b3x .hd small{display:block;font-size:11px;letter-spacing:.28em;color:#C8A24A;font-weight:600}'
 '.b2x .b3x .ttl{font:600 24px/1.4 "Songti TC","Noto Serif TC",serif!important;color:#fff;margin-top:6px!important;letter-spacing:.08em}'
 '.b2x .b3x .sub{font-size:13.5px!important;color:#9b948a;line-height:1.8!important;margin-top:6px!important}'
 '.b2x .b3x .se{display:grid;grid-template-columns:170px 1fr;gap:20px;align-items:center;border-top:1px solid rgba(200,162,74,.35);padding:18px 0}'
 '.b2x .b3x .ph{position:relative;display:block;overflow:hidden;background:#000}'
 '.b2x .b3x .ph img{width:100%!important;aspect-ratio:4/5;object-fit:cover;display:block;margin:0!important;border-radius:0!important;transition:transform .5s,opacity .35s}.b2x .b3x .ph:hover img{transform:scale(1.04)}'
 '.b2x .b3x .px{position:absolute;top:0;right:0;z-index:2;display:flex;align-items:baseline;gap:4px;background:#fff;border-left:1px solid #111;border-bottom:1px solid #111;padding:6px 8px 5px;line-height:1}'
 '.b2x .b3x .px b{display:inline!important;margin:0!important;font:italic 400 14px/1 Baskerville,Georgia,serif!important;color:#9A7B2E!important}.b2x .b3x .px i{font:700 8.5px/1 "Helvetica Neue",Arial,sans-serif;font-style:normal;letter-spacing:.08em;color:#111}'
 '.b2x .b3x .tag{display:inline-block;font-size:10.5px;font-weight:600;letter-spacing:.2em;color:#C8A24A}'
 '.b2x .b3x .se>div>b{display:block;font:600 18px/1.45 "Songti TC","Noto Serif TC",serif;color:#fff;margin:6px 0 4px;letter-spacing:.06em}.b2x .b3x .se>div>b i{display:block;font-style:normal;font-size:.82em;color:#EDE6D8;font-weight:500;margin-top:2px}'
 '.b2x .b3x .se p{font-size:13px!important;color:#9b948a;line-height:1.7!important}'
 '.b2x .b3x .pr{font-size:12px;color:#C8A24A;margin:8px 0 0;letter-spacing:.08em}.b2x .b3x .pr em{font-style:normal;font-size:17px;color:#fff;letter-spacing:.04em}'
 '.b2x .b3x .sz{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:6px;margin:10px 0 0}.b2x .b3x .sz.n4{grid-template-columns:repeat(4,minmax(0,1fr))}.b2x .b3x .sz.n3{grid-template-columns:repeat(3,minmax(0,72px))}'
 '.b2x .b3x .xt{font:500 11.5px/1.2 "Helvetica Neue","PingFang HK",Arial,sans-serif;color:#EDE6D8;background:transparent;border:1px solid rgba(237,230,216,.35);padding:7px 2px;text-align:center;cursor:pointer;border-radius:0}'
 '.b2x .b3x .xt:hover{border-color:#C8A24A;color:#E4C77E}.b2x .b3x .xt.on{background:#C8A24A;border-color:#C8A24A;color:#111}'
 '.b2x .b3x .go{margin-top:12px!important}.b2x .b3x .xgo{font:400 15px/1.4 Baskerville,"Songti TC",Georgia,serif;color:#E4C77E!important;border-bottom:1px solid #C8A24A;padding-bottom:3px;letter-spacing:.06em}'
 '.b2x .b3x .ft{border-top:1px solid rgba(200,162,74,.35);padding-top:16px;text-align:center}.b2x .b3x .lp{display:inline-block;background:#C8A24A;color:#111!important;font-weight:700;font-size:14px;padding:11px 22px;letter-spacing:.06em}'
 '@media(max-width:640px){.b2x .b3x{padding:20px 16px 16px}.b2x .b3x .se{grid-template-columns:120px 1fr;gap:14px;align-items:start}.b2x .b3x .se>div>b{font-size:16px}.b2x .b3x .sz{grid-template-columns:repeat(3,minmax(0,1fr))}.b2x .b3x .sz.n4{grid-template-columns:repeat(2,minmax(0,1fr))}.b2x .b3x .sz.n3{grid-template-columns:repeat(3,minmax(0,1fr))}}'
 '</style>')
XJS='<script>(function(){document.querySelectorAll(".b3x .se").forEach(function(r){var bs=r.querySelectorAll(".xt"),em=r.querySelector(".pr em"),px=r.querySelector(".px b"),ls=r.querySelectorAll("a.ph,a.xgo");bs.forEach(function(b){b.addEventListener("click",function(){bs.forEach(function(x){x.classList.toggle("on",x===b)});em.textContent=b.getAttribute("data-p");px.textContent=b.getAttribute("data-z");ls.forEach(function(a){a.href=b.getAttribute("data-u")})})})})})();</script>'

XD=U+'/catering/christmas/#ao-dish-details'
cta1=opt('KITCHEN AO · CHRISTMAS MENU','想一次配齊主菜、小食及甜品？',
 [('2026/11/20_26xmas-chicken-2-768x768.jpg','燒南乳香慢煮原隻黃油雞'),('2026/11/20_26xmas-korea-rice-768x768.jpg','玫瑰醬泡菜海蝦意大利飯')],
 [('燒南乳香慢煮原隻黃油雞','本地黃油雞經南乳醃製、低溫慢煮及高溫炙燒，皮脆肉嫩，配聖誕玫瑰金巴利汁',U+'/product-category/christmas-party-catering-set/golden-roast-chicken/',True),
  ('芒果粟子蓉冬日酥盒','日本栗子蓉盛於酥盒，綴以鮮芒果粒',XD,True),
  ('紅寶神石榴煙火雞胸蜜桃沙律','煙火雞胸配石榴、蜜桃及青瓜乳酪醬，清新解膩',XD,True),
  ('玫瑰醬泡菜海蝦意大利飯','韓式玫瑰醬及泡菜融入意大利飯，香濃微辣',XD,True)],
 U+'/product-category/christmas-party-catering-set/golden-roast-chicken/','查看聖誕金雞獻禮（5 至 40 人）')
cta2=opt('KITCHEN AO · PARTY ADD-ONS','想換個主角？煙燻牛肉聖誕套餐',
 [('2026/11/2026-XMAS-IG-11-768x960.jpg','寶箱煙燻慢煮美國牛翼板肉'),('2026/11/20_26xmas-bowl-jai-600x600.jpg','雙重龍蝦三重芝士煲仔鍋飯')],
 [('寶箱煙燻慢煮美國牛翼板肉','下肩胛翼板肉慢煮後煙燻炙烤，外層焦香、內裏軟嫩，以復古寶箱盛載',U+'/product-category/christmas-party-catering-set/treasure-box-beef/',True),
  ('明太子芝士忌廉牛角酥','明太子融入忌廉芝士，一口份量適合暖場',XD,True),
  ('油香煙三文魚特調凱撒沙律','煙三文魚配清脆生菜及特調凱撒醬',U+'/product/s0300-smoked-salmon-caesar-salad/',False),
  ('雙重龍蝦三重芝士煲仔鍋飯','飯粒吸滿龍蝦汁，再拌入流心布袋芝士',XD,True),
  ('聖誕馴鹿脆脆開心果朱古力撻','開心果白朱古力醬配果仁碎及朱古力曲奇鹿角',XD,True)],
 U+'/product-category/christmas-party-catering-set/treasure-box-beef/','查看聖誕寶藏箱（5 至 40 人）')
def BAN(img,tag,title,sub,href,btn,alt):
    return (f'<a class="b3ban" href="{href}" {IN}><span class="bi"><img src="{UP}{img}" alt="{alt}" loading="lazy"></span>'
            f'<span class="bt"><small>{tag}</small><b>{title}</b><i>{sub}</i><u>{btn} ›</u></span></a>')
cta1=BAN('2026/11/20_26xmas-chicken-2-768x768.jpg','KITCHEN AO · 聖誕到會','聖誕金雞獻禮｜8 至 10 人 HK$2,788 起','燒南乳香慢煮原隻黃油雞配 8 款聖誕新菜，熱食保溫送到',U+'/product-category/christmas-party-catering-set/golden-roast-chicken/','查看套餐','Kitchen AO 聖誕金雞獻禮：燒南乳香慢煮原隻黃油雞')
cta2=BAN('2026/11/2026-XMAS-IG-11-768x960.jpg','KITCHEN AO · 聖誕到會','聖誕寶藏箱｜5 至 6 人 HK$1,928 起','寶箱煙燻慢煮美國牛翼板肉，配前菜、沙律、意粉及甜品',U+'/product-category/christmas-party-catering-set/treasure-box-beef/','查看套餐','Kitchen AO 聖誕寶藏箱：寶箱煙燻慢煮美國牛翼板肉')
def badge(d): return {'可送貨':'✓ 可送貨','只限自取':'酒店自取','須查詢':'須查詢'}[d]
kao_row='<tr class="kao" data-t="kao" data-d="1"><td class="rh"><small class="pick">🎄 編輯私心之選</small><br><a href="#alt">Kitchen AO</a></td><td data-label="內容" class="kmenu">酒店級聖誕到會套餐（多款主菜）<small><b>主菜（牛或雞二選一）：</b>燒南乳香慢煮原隻黃油雞／寶箱煙燻慢煮美國牛翼板肉<br><b>加配主菜：</b>「香港燒」烤燶邊香草蜜糖鹿兒島叉燒扒（3 磅）<br><b>前菜：</b>芒果粟子蓉冬日酥盒、明太子芝士忌廉牛角酥、西班牙辣肉腸熔岩芝士杯<br><b>沙律：</b>紅寶神石榴沙律<br><b>意粉及飯：</b>雙重龍蝦三重芝士煲仔鍋飯、玫瑰醬泡菜海蝦意大利飯</small></td><td data-label="人數">8–10 人</td><td data-label="價錢"><b>HK$2,788 起</b><br><small>早鳥優惠碼 EARLY88（至 12 月 13 日）<br>另有 5 至 100 人套餐，HK$1,688 起</small></td><td data-label="每位">HK$279 起</td><td data-label="送貨">✓ 熱食送到</td></tr>'
def ROW(h):
    if h['k']=='regal':
        return (f'<tr data-t="set" data-d="0"><td class="rh"><a href="#regal">{h["name"]}</a>{EN(h)}</td>'
            '<td data-label="內容">派對套餐 A／B<small class="nt" style="color:#9A7B2E!important;font-weight:600!important">官網未有列明人數及菜式；另有原隻火雞 HK$1,688 起</small></td>'
            '<td data-label="人數">官網未列明</td>'
            '<td data-label="價錢"><b>HK$2,575–4,480</b><br><small>早鳥價 HK$2,060–3,584（12 月 19 日前）</small></td>'
            '<td data-label="每位">—</td><td data-label="送貨">酒店自取</td></tr>')
    return (f'<tr data-t="{h["t"]}" data-d="{"1" if h["deliv"]=="可送貨" else "0"}"><td class="rh"><a href="#{h["k"]}">{h["name"]}</a>{EN(h)}</td><td data-label="內容"{KM(h["k"])[0]}>{C[h["k"]]}{KM(h["k"])[1]}{NT(h["k"])}</td><td data-label="人數">{h["pax"]} 人</td><td data-label="價錢"><b>{money(h["price"])}</b>{("<br><small>"+h["offer"]+"</small>") if h["offer"] else ""}</td><td data-label="每位">{h["per"]}</td><td data-label="送貨">{badge(h["deliv"])}</td></tr>')
rows=''.join(ROW(h) for h in H)
faq=[('香港酒店聖誕火雞要提早多久訂購？','大部分酒店要求最少提前 3 天或 72 小時訂購。部分設有截單日，例如文華東方 12 月 10 日截單，瑰麗及唯港薈 12 月 24 日截止預訂；早鳥優惠亦各有期限（唯港薈 12 月 9 日、文華東方 12 月 10 日、富豪 12 月 19 日）。平安夜及聖誕節的取貨時段較快額滿，建議盡早預訂。'),
 ('哪些酒店聖誕火雞可以送貨？','本文 10 間酒店中，香港瑰麗酒店（12 月 19 日至 27 日）、香港文華東方酒店、香港美麗華酒店（12 月 24 及 25 日只限自取）及九龍東帝苑酒店（運費 HK$200 至 400）提供外送；港島香格里拉、四季、朗廷、唯港薈、萬麗海景及富豪酒店只限自取。'),
 ('一隻火雞夠多少人吃？','一般可按每人約 1 磅（約 450 克）生火雞計算：6 公斤火雞約夠 6 至 10 人，7 至 8 公斤約夠 7 至 10 人。如另有其他主菜及配菜，份量可以再減。'),
 ('酒店火雞取回家後如何翻熱？','以香港瑰麗酒店的建議為例：焗爐預熱至攝氏 200 度，火雞加熱約 20 至 25 分鐘，中心溫度達攝氏 72 至 75 度即可；配菜可與火雞一同放入焗爐，肉汁則以爐具加熱至滾。實際做法請以各酒店附上的說明為準。'),
 ('酒店聖誕火雞適合配搭甚麼美食？','傳統配搭有栗子餡料、紅莓醬、薯蓉及烤蔬菜。想令餐桌更豐富，可加入煙燻牛肉、海鮮沙律、特色飯類及一口甜品，例如 Kitchen AO 的聖誕寶藏箱及聖誕樹芝士火腿拼盤，全港送貨。')]
faq_html=''.join(f'<details class="ao-faq"{" open" if i==0 else ""}><summary>{q}</summary><div class="a">{a}</div></details>' for i,(q,a) in enumerate(faq))
TOC=[('pt','第一部分','聖誕到會選擇'),('hotels','01','10 間酒店詳細介紹'),('alt','02','Kitchen AO 聖誕到會'),('pt','第二部分','一表比較'),('compare','03','酒店到會比較表'),('pt','第三部分','訂購前須知'),('guide','04','份量、送貨及翻熱'),('faq','05','常見問題'),('summary','06','編輯總結')]
def toc_li(): return ''.join(f'<li class="pt"><small>{b}</small>{c}</li>' if a=='pt' else f'<li><a href="#{a}"><i>{b}</i>{c}</a></li>' for a,b,c in TOC)
main=f'''
<p><strong>酒店到會</strong>是不少香港人聖誕派對的首選：原隻烤火雞由酒店廚房烤好，加上節日冷盤、配菜及甜品，親友圍坐分享，就是一年一度的節日儀式。不過，每間酒店的人數、價錢、截單日及送貨安排都不同，訂購前最好先比較清楚。</p>
<p>以下由 Kitchen AO 小編整理 2026 年 10 間酒店的<strong>聖誕火雞訂購</strong>選擇，包括 4 間酒店派對套餐及 6 間酒店原隻火雞連配菜，一表看清人數、每位價錢、早鳥截單及送貨或自取，並分享火雞以外的配菜建議。資料於 2026 年 12 月 6 日按各酒店網店核對。</p>
<details class="mtoc" id="mtoc"><summary><span>本篇目錄</span><em>共 6 節</em><i>▾</i></summary><ol class="sb-toc">{toc_li()}</ol></details>
<div class="ans b3sum"><h2 class="ans-h">2026 酒店到會重點</h2><ol><li><b>最平：</b>香港朗廷酒店原隻火雞 HK$1,388；8 至 10 人套餐以香港美麗華酒店 HK$2,288 起最相宜。</li><li><b>可送貨：</b>香港瑰麗酒店、香港文華東方酒店、香港美麗華酒店及九龍東帝苑酒店，其餘只限自取。</li><li><b>不想自取：</b>可選 <a href="{U}/catering/christmas/" {IN}>Kitchen AO 聖誕到會套餐</a>，8 至 10 人 HK$2,788 起，主菜、小食及甜品已配好，熱食保溫送到家中或辦公室。</li></ol></div>
<h2 class="ao-h2" id="hotels">10 間酒店聖誕到會詳細介紹：派對套餐及火雞連配菜</h2>
<p>10 間酒店按套餐內容分為兩類：派對套餐除火雞外，另有其他主菜或海鮮；火雞連配菜則以原隻火雞為主角，配薯蓉、餡料及時菜等，沒有其他主菜。文末比較表的「內容」一欄亦已註明分別。</p>
<h3 class="b3sec" id="sets">聖誕酒店到會：4 間酒店派對套餐，火雞以外有多款主菜</h3>
<p>港島香格里拉、九龍東帝苑酒店、唯港薈及富豪酒店的派對套餐，除火雞外另有火腿、豬扒、海鮮等，適合想一次過配齊主菜的派對。</p>
{''.join(hotel(h) for h in H if h['t']=='set')}
{cta1}
<h3 class="b3sec" id="turkey">聖誕火雞外賣：6 間酒店原隻火雞連配菜</h3>
<p>同樣是聖誕火雞，產地、烤焗火候、餡料及醬汁不同，就有截然不同的節日滋味。以下 6 間酒店的火雞均附配菜，可再自行加配其他菜式。</p>
{''.join(hotel(h) for h in H if h['t']=='turkey')}

<h2 class="ao-h2" id="alt">酒店以外的聖誕到會選擇：Kitchen AO 聖誕到會套餐</h2>
<p>火雞要自取，配菜又要另外張羅？聖誕到會把主菜、小食及甜品一次配好，熱食送到家中或辦公室。<small>（本文由 Kitchen AO 編輯整理，Kitchen AO 為到會服務商。）</small></p>
<h3 class="ao-h3">酒店火雞還是聖誕到會？</h3>
<ul>
<li><b>重視酒店品牌、可以自取</b> › 酒店火雞</li>
<li><b>在家或辦公室、想一次配齊</b> › 聖誕到會</li>
<li><b>公司派對 30 人以上</b> › 聖誕到會，可開正式報價</li>
</ul>
<p>Kitchen AO 自 2020 年聖誕開始提供外賣到會，已為超過 500 間企業及機構服務；2026 年聖誕到會套餐於 12 月 12 日至 27 日供應，5 至 100 人均有選擇。</p>
<h3 class="ao-h3">Kitchen AO 聖誕到會套餐一覽</h3>
<p>今年共有三大聖誕套餐系列：以煙燻慢煮美國牛翼板肉為主角的聖誕寶藏箱、以燒南乳香慢煮原隻黃油雞為主角的聖誕金雞獻禮，以及兩款主菜同場、適合 48 至 100 人的聖誕開箱雙寶；另可加配聖誕樹芝士火腿拼盤。按下人數即可查看該人數的價錢。</p>
{XSEC}
<h2 class="ao-h2" id="compare">2026 酒店到會比較表：10 間酒店聖誕火雞及派對套餐</h2>
<p><strong>比較方法：</strong>本表以 8 至 10 人的聖誕套餐為主；酒店未有 8 至 10 人套餐，則改選人數最接近的基本套餐或原隻火雞，並在表內註明。派對套餐由前菜到甜品一次配好，原隻火雞則較具彈性，可自行加配其他菜式。按下表的酒店名稱可跳到詳細介紹。</p>
<div class="b3flt" role="group" aria-label="篩選"><button type="button" class="on" data-f="all">全部 10 間</button><button type="button" data-f="set">派對套餐</button><button type="button" data-f="turkey">火雞連配菜</button><button type="button" data-f="deliv">可送貨</button></div>
<p class="swh">左右滑動查看更多 ›</p><div class="b3tw"><table class="ao-rtable b3t"><thead><tr><th>酒店</th><th>內容</th><th>人數</th><th>價錢</th><th>每位</th><th>送貨</th></tr></thead><tbody>{rows}{kao_row}</tbody></table></div>
<p class="src">每位價錢按原價除以建議人數上限計算，只供參考。資料以各酒店官網為準，請自行聯絡酒店查詢。</p>
<h2 class="ao-h2" id="guide">訂購酒店聖誕火雞前要留意甚麼？份量、送貨及翻熱</h2>
<h3 class="ao-h3">份量：每人約 1 磅生火雞</h3>
<p>一般可按每人約 1 磅（約 450 克）生火雞估算：6 公斤火雞約夠 6 至 10 人，7 至 8 公斤約夠 7 至 10 人。如同時準備其他主菜及配菜，份量可以再減。更多份量配搭可參考<a href="{U}/blog/christmas-food-hong-kong/#portion" {IN}>聖誕派對食物份量公式</a>。</p>
<h3 class="ao-h3">送貨還是自取</h3>
<p>原隻火雞體積大，自取時要預留車位及搬運時間。可送貨的酒店（瑰麗、文華東方、美麗華、東帝苑）運費及送貨日子各有不同；美麗華在 12 月 24 及 25 日只限自取。</p>
<h3 class="ao-h3">翻熱方法</h3>
<p>以香港瑰麗酒店的建議為例：焗爐預熱至攝氏 200 度，火雞加熱約 20 至 25 分鐘，中心溫度達攝氏 72 至 75 度即可。各酒店會附上翻熱說明，請以說明為準。</p>
<h3 class="ao-h3">截單日及早鳥優惠</h3>
<p>文華東方 12 月 10 日截單；瑰麗及唯港薈接受預訂至 12 月 24 日。早鳥優惠方面，唯港薈至 12 月 9 日、文華東方至 12 月 10 日、富豪酒店至 12 月 19 日。</p>
<h2 class="ao-h2" id="faq">酒店聖誕到會及火雞訂購常見問題</h2>
{faq_html}
<h2 class="ao-h2" id="summary">編輯總結</h2>
<p>訂購酒店聖誕火雞，最重要是留意截單日及取貨安排：唯港薈及文華東方的早鳥優惠本週截止，瑰麗、文華東方、美麗華 及東帝苑可以送貨。想比較更多到會選擇，可參考<a href="{U}/hong-kong-catering-recommendation/" {IN}>香港到會推介</a>；如想主菜、小食及甜品一次配齊，Kitchen AO <a href="{U}/catering/christmas/" {IN}>聖誕到會套餐</a>適合 5 至 100 人，12 月 12 日至 27 日熱食保溫送到全港。</p>
'''

# ---- 新 KV v3：媒體封面式（3 格大相＋紅黃大字橫額＋對話框貼紙）----
logo=B2[B2.index('<span class="logo2"'):B2.index('</span>',B2.index('<span class="logo2"'))+7]
def pnl(c,src,alt,nm,dish,price):
    return (f'<figure class="p {c}"><img src="{src.replace("&","&amp;")}" alt="{alt}" referrerpolicy="no-referrer" fetchpriority="high">'
            f'<figcaption><b>{nm}</b><span>{dish}</span><em>{price}</em></figcaption></figure>')
XM=('<svg class="xm xm-hat" viewBox="0 0 60 50" aria-hidden="true"><path d="M8 38C13 16 30 4 50 9c-6 6-8 15-4 25Z" fill="#D2321F"/><rect x="3" y="33" width="47" height="11" rx="5.5" fill="#fff"/><circle cx="50" cy="9" r="6.5" fill="#fff"/></svg>'
 +''.join(f'<svg class="xm xm-sf {c}" viewBox="0 0 40 40" aria-hidden="true"><g stroke="#fff" stroke-width="3" stroke-linecap="round" fill="none"><path d="M20 3v34M5 11l30 18M5 29l30-18"/><path d="M20 9l-4-4M20 9l4-4M20 31l-4 4M20 31l4 4M10 14l-5 1M10 14l-1-5M30 26l5-1M30 26l1 5M10 26l-5-1M10 26l-1 5M30 14l5 1M30 14l1-5"/></g></svg>' for c in ['s1','s2','s3','s4'])
 +'<svg class="xm xm-tree" viewBox="0 0 60 70" aria-hidden="true"><path d="M30 6 12 30h8L8 48h10L4 64h52L42 48h10L40 30h8Z" fill="#2F7D4A"/><rect x="26" y="62" width="8" height="7" fill="#8B5A2B"/><path d="M30 0l2.4 5 5.4.6-4 3.7 1 5.4L30 12l-4.8 2.7 1-5.4-4-3.7 5.4-.6Z" fill="#F7CE46"/><circle cx="24" cy="36" r="2.6" fill="#D2321F"/><circle cx="36" cy="44" r="2.6" fill="#F7CE46"/><circle cx="20" cy="54" r="2.6" fill="#F7CE46"/><circle cx="40" cy="57" r="2.6" fill="#D2321F"/><circle cx="31" cy="24" r="2.2" fill="#D2321F"/></svg>'
 +'<svg class="xm xm-gift" viewBox="0 0 60 60" aria-hidden="true"><rect x="6" y="24" width="48" height="32" rx="3" fill="#D2321F"/><rect x="3" y="16" width="54" height="11" rx="3" fill="#E8463A"/><rect x="26" y="16" width="8" height="40" fill="#F7CE46"/><path d="M30 16c-8-12-20-10-16-2 2 3 9 3 16 2Zm0 0c8-12 20-10 16-2-2 3-9 3-16 2Z" fill="#F7CE46"/></svg>')
KV=('<div class="b3kv"><div class="pn">'
 +pnl('p1',IMG['fs'],'香港四季酒店聖誕原隻火雞','四季酒店','原隻火雞','HK$3,980')
 +pnl('p2',IMG['mo'],'香港文華東方酒店聖誕原隻火雞','文華東方','原隻火雞','HK$2,988')
 +pnl('p3',UP+'2026/11/2026-XMAS-IG-10-768x960.jpg','Kitchen AO 燒南乳香慢煮原隻黃油雞','Kitchen AO','原隻黃油雞套餐','HK$1,688 起')
 +'<span class="tag">2026 聖誕限定</span>'+logo.replace('class="logo2"','class="lg"')+'</div>'
 +'<div class="bn">'
 +'<p class="l1"><b>酒店到會 2026！</b>10 間聖誕外賣比較</p>'
 +'<p class="l2"><span><b>4 間派對套餐＋6 間火雞連配菜</b><i>附價錢、截單日、送貨方法</i></span></p><span class="stk">早鳥優惠陸續截止！</span></div>'+XM+'</div>')
R,Y,K='#D2321F','#F7CE46','#1A1A1A'
SANS='"PingFang HK","Noto Sans TC","Microsoft JhengHei",-apple-system,sans-serif'
KVCSS=('<style>.b2x .b3kv{container-type:inline-size;position:relative;margin:0 0 26px;border-radius:14px;overflow:hidden;background:#FFF8EA;font-family:'+SANS+';box-shadow:0 6px 22px rgba(0,0,0,.1);aspect-ratio:16/9;display:flex;flex-direction:column}'
 '@media(max-width:640px){.b2x .b3kv{aspect-ratio:4/5}}'
 '.b2x .b3kv p{margin:0!important;aspect-ratio:auto!important;width:auto!important;overflow:visible!important;container-type:normal!important}'
 '.b2x .b3kv .pn{position:relative;flex:1 1 auto;min-height:0;background:#fff}'
 '.b2x .b3kv .p{position:absolute;top:0;bottom:0;margin:0!important;overflow:hidden;background:#f1e8d6}'
 '.b2x .b3kv .p1{left:0;width:37cqw;clip-path:polygon(0 0,100% 0,calc(100% - 5cqw) 100%,0 100%)}'
 '.b2x .b3kv .p2{left:32.8cqw;width:37.4cqw;clip-path:polygon(5cqw 0,100% 0,calc(100% - 5cqw) 100%,0 100%)}'
 '.b2x .b3kv .p3{left:66cqw;right:0;clip-path:polygon(5cqw 0,100% 0,100% 100%,0 100%)}'
 '.b2x .b3kv .p img{width:100%!important;height:100%!important;max-width:none!important;object-fit:cover;display:block;border-radius:0!important;box-shadow:none!important;margin:0!important}'
 '.b2x .b3kv .p1 img{object-position:35% 70%}.b2x .b3kv .p2 img{object-position:22% 50%}'
 '.b2x .b3kv .p3 img{height:132%!important;object-position:50% 0;transform:translateY(-11%)}'
 '.b2x .b3kv .p:after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;background:linear-gradient(180deg,rgba(0,0,0,.3) 0,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 50%,rgba(0,0,0,.55) 82%,rgba(0,0,0,.35) 100%)}'
 '.b2x .b3kv figcaption{position:absolute;z-index:2;left:0;right:0;bottom:9cqw;display:flex;flex-direction:column;align-items:center;text-align:center;color:#fff;line-height:1.2}'
 '.b2x .b3kv .p1 figcaption{padding-right:5cqw}.b2x .b3kv .p2 figcaption{padding:0 4.5cqw 0 .5cqw}.b2x .b3kv .p3 figcaption{padding-left:1cqw}'
 '.b2x .b3kv figcaption b{font-size:max(14px,3cqw);font-weight:900;letter-spacing:.06em;text-shadow:0 .2cqw .8cqw rgba(0,0,0,.6)}'
 '.b2x .b3kv figcaption span{font-size:max(10px,1.7cqw);font-weight:700;margin-top:.3cqw}'
 '.b2x .b3kv figcaption em{font-style:normal;font-weight:900;font-size:max(12px,2.2cqw);background:'+Y+';color:'+K+';padding:.35cqw 1.4cqw;border-radius:.5cqw;margin-top:.7cqw}'
 '.b2x .b3kv .xm{position:absolute;z-index:5;pointer-events:none;display:block;height:auto;max-width:none!important;margin:0!important}.b2x .b3kv .xm-hat{left:.2cqw;top:.3cqw;width:5cqw;transform:rotate(-18deg)}.b2x .b3kv .xm-sf{width:3.4cqw;opacity:.9}.b2x .b3kv .xm-sf.s1{left:27cqw;top:9cqw}.b2x .b3kv .xm-sf.s2{left:58cqw;top:14cqw;width:2.6cqw}.b2x .b3kv .xm-sf.s3{left:93cqw;top:16cqw}.b2x .b3kv .xm-sf.s4{left:7cqw;top:20cqw;width:2.4cqw}.b2x .b3kv .xm-tree{left:1.6cqw;bottom:1.4cqw;width:5.4cqw}.b2x .b3kv .xm-gift{right:19.5cqw;bottom:1.2cqw;width:4.6cqw}'
 '@container (max-width:610px){.b2x .b3kv .xm-hat{width:8cqw;left:.6cqw;top:.6cqw}.b2x .b3kv .xm-sf{width:5cqw}.b2x .b3kv .xm-sf.s2,.b2x .b3kv .xm-sf.s4{display:none}.b2x .b3kv .xm-sf.s1{left:30cqw;top:14cqw}.b2x .b3kv .xm-sf.s3{left:88cqw;top:24cqw}.b2x .b3kv .xm-tree{width:8.5cqw;left:2.5cqw;bottom:2cqw}.b2x .b3kv .xm-gift{width:7cqw;right:auto;left:12cqw;bottom:2.2cqw}}'
 '.b2x .b3kv .tag{position:absolute;left:2.2cqw;top:2.2cqw;z-index:4;background:'+R+';color:#fff;font-weight:900;font-size:max(11px,1.8cqw);padding:.7cqw 1.8cqw;border-radius:.6cqw;letter-spacing:.08em;line-height:1.2}'
 '.b2x .b3kv .lg{position:absolute;right:2.2cqw;top:2.2cqw;z-index:4;display:inline-flex;align-items:center;height:4.6cqw;background:#fff;border-radius:3cqw;padding:0 1.8cqw;line-height:0}'
 '.b2x .b3kv .lg img{display:block;width:auto;margin:0!important;box-shadow:none!important;border-radius:0!important}.b2x .b3kv .lg .li{height:2.4cqw!important}.b2x .b3kv .lg .lt{height:2.1cqw!important;margin-left:1cqw}'
 '.b2x .b3kv .bn{flex:none;position:relative;z-index:3;margin-top:-5.6cqw;padding:0 3cqw 1.8cqw;text-align:center;background:linear-gradient(180deg,transparent 0,transparent 3.4cqw,#FFF8EA 3.4cqw)}'
 '.b2x .b3kv .stk{position:absolute;z-index:4;right:2cqw;bottom:1.6cqw;background:#fff;color:'+R+';font-weight:900;font-size:1.5cqw;line-height:1;padding:.7cqw 1.3cqw;border:.3cqw solid '+R+';border-radius:.8cqw;transform:rotate(-4deg);box-shadow:.35cqw .35cqw 0 '+R+';white-space:nowrap}'
 '.b2x .b3kv .l1{font-weight:900;font-size:5.6cqw!important;line-height:1.15!important;color:'+K+';letter-spacing:.01em;white-space:nowrap}'
 '.b2x .b3kv .l1 b{color:'+R+';margin-right:1.2cqw}'
 ' .b2x .b3kv .l1,.b2x .b3kv .l1 b{font-family:"Noto Sans TC",'+SANS+'!important;font-weight:900!important;-webkit-text-stroke:1.4cqw #fff;paint-order:stroke fill;filter:drop-shadow(0 .45cqw 0 rgba(0,0,0,.18)) drop-shadow(0 0 .15cqw rgba(0,0,0,.35));letter-spacing:.02em}'
 '.b2x .b3kv .l2{margin-top:1.2cqw!important;font-size:inherit!important;line-height:1!important;padding-right:17cqw}'
 '.b2x .b3kv .l2 span{display:inline-flex;align-items:center;gap:2cqw;background:'+K+';border:.4cqw solid #fff;box-shadow:0 0 0 .3cqw '+K+';border-radius:6cqw;padding:.7cqw 2.8cqw;font-weight:900;font-size:2.2cqw;line-height:1.2;white-space:nowrap}'
 '.b2x .b3kv .l2 b{color:'+Y+'}.b2x .b3kv .l2 i{font-style:normal;color:#fff;letter-spacing:.03em}'
 '@container (max-width:610px){.b2x .b3kv .l1,.b2x .b3kv .l1 b{-webkit-text-stroke:2cqw #fff}.b2x .b3kv figcaption{bottom:12cqw}.b2x .b3kv figcaption b{font-size:4.2cqw;letter-spacing:0}.b2x .b3kv figcaption span{font-size:3cqw}.b2x .b3kv figcaption em{font-size:3.5cqw;padding:.5cqw 1.8cqw}'
 '.b2x .b3kv .tag{font-size:3cqw;padding:1cqw 2.6cqw;left:3cqw;top:3cqw}.b2x .b3kv .lg{height:7.6cqw;right:3cqw;top:3cqw;padding:0 3cqw}.b2x .b3kv .lg .li{height:3.8cqw!important}.b2x .b3kv .lg .lt{height:3.3cqw!important;margin-left:1.6cqw}'
 '.b2x .b3kv .bn{margin-top:-8cqw;padding:0 4cqw 3.6cqw;background:linear-gradient(180deg,transparent 0,transparent 5cqw,#FFF8EA 5cqw)}.b2x .b3kv .stk{font-size:2.6cqw;right:2.5cqw;bottom:2cqw;padding:1cqw 1.8cqw;border-width:.45cqw}.b2x .b3kv .bn{padding-bottom:8cqw}'
 '.b2x .b3kv .l1{font-size:8.6cqw!important;white-space:normal}.b2x .b3kv .l1 b{display:block;margin:0 0 .8cqw}'
 '.b2x .b3kv .l2{margin-top:2cqw!important;padding-right:0}.b2x .b3kv .l2 span{flex-direction:column;gap:.6cqw;font-size:3.4cqw;padding:1.2cqw 4cqw;border-radius:5cqw;white-space:normal}}'
 '</style>')
# ---- 組裝 ----
i_kv=B2.index('<div class="kvw">'); head=B2[:i_kv]
i_tb=B2.index('<div class="tb">'); kv=B2[i_kv:i_tb]
i_tbend=B2.index('</div></div></div>',i_tb)+len('</div></div></div>'); tb=B2[i_tb:i_tbend]
# KV 圖及標籤
kv=kv.replace('b2-kv-2-roast-beef.jpg','b2-tradition-christmas-ham-table.jpg').replace('b2-kv-3-xmas-cake.jpg','../11/20_26xmas-chicken-2-768x768.jpg').replace('b2-kv-4-macaron.jpg','../11/2026-XMAS-IG-11-768x960.jpg')
for a,b in [('>香烤火雞<','>原隻火雞<'),('>香草燒牛肉<','>酒店派對套餐<'),('>聖誕忌廉蛋糕<','>南乳黃油雞<'),('>聖誕馬卡龍<','>煙燻牛肉<')]:
    assert kv.count(a)==1,a; kv=kv.replace(a,b)
kv=kv.replace('/2026/12/../11/','/2026/11/')
tb_new=re.sub(r'<b style="([^"]*)">聖誕小食推介</b>',r'<b style="\1">酒店到會比較</b>',tb)
tb_new=tb_new.replace('<p class="scr">Christmas Feast</p>','<p class="scr">Christmas Turkey</p>').replace('香港人聖誕餐<br>','酒店聖誕火雞<br>').replace('<em>點準備？</em>','<em>怎樣選？</em>')
tb_new=tb_new.replace('<b>聖誕小食及派對食物推介</b><br>由暖場小食到聖誕甜品','<b>10 間酒店聖誕火雞及派對套餐比較</b><br>附價錢、截單及送貨安排')
assert tb_new!=tb
i_main_end=B2.index('</main>')
i_xeb=B2.index('<div class="xeb">'); xeb=B2[i_xeb:B2.index('</div></div>',i_xeb)+len('</div></div>')]
src='<p class="ao-tcap">資料來源</p><ol class="src">'+''.join(f'<li><a href="{h["url"]}" {NF}>{h["name"]}網上商店</a></li>' for h in H)+'</ol><p class="src">資料於 2026 年 12 月 6 日查閱，價錢、優惠及取貨日期以各酒店網店為準。酒店相片來源已於各相片下註明。</p>'
tail=B2[i_main_end:]
tail=re.sub(r'(<ol class="sb-toc"[^>]*>).*?(</ol>)',lambda m:m.group(1)+toc_li()+m.group(2),tail,flags=re.S)
tail=tail.replace('<span>2026-12-03</span>','<span>2026-12-06</span>').replace('<span>約 12 分鐘</span>','<span>約 8 分鐘</span>')
ld=[s for s in re.findall(r'<script type="application/ld\+json">.*?</script>',B2,re.S)]
for x in ld: head=head.replace(x,''); tail=tail.replace(x,'')
faq_ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)+'</script>'
il_ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"ItemList","name":"2026 香港酒店聖誕火雞及派對套餐比較","itemListElement":[{"@type":"ListItem","position":i+1,"name":h['name']+' '+h['item'],"url":h['url']} for i,h in enumerate(H)]},ensure_ascii=False)+'</script>'
css_add='<style>.b2x div.b3c{background:linear-gradient(120deg,#1A1A1A 0,#2B1A12 55%,#5A1A14 100%)!important;border:1px solid #C8A24A!important;color:#E8DCC8!important;box-shadow:0 6px 18px rgba(0,0,0,.14)!important;margin:30px 0 44px!important}.b2x div.b3c .fd{background:#2a2420!important}.b2x div.b3c .kk{color:#E9C46A!important}.b2x div.b3c .hh{color:#fff!important}.b2x div.b3c .cmp th,.b2x div.b3c .cmp td{color:#E8DCC8!important;border-bottom:1px solid rgba(233,196,106,.22)!important}.b2x div.b3c .cmp tr>th:first-child{color:#E9C46A!important}.b2x div.b3c .cmp thead td{color:#fff!important}.b2x div.b3c .cmp thead td:last-child,.b2x div.b3c .cmp tbody td:last-child{background:rgba(247,206,70,.14)!important;color:#F7CE46!important}.b2x div.b3c .why{color:#E8DCC8!important}.b2x div.b3c .cta{background:#F7CE46!important;color:#1A1A1A!important}.b2x div.b3c .gh{background:transparent!important;border-color:#E9C46A!important;color:#E9C46A!important}.b2x div.b3oa{margin:30px 0 44px!important;padding:20px 20px 22px!important;background:linear-gradient(120deg,#1A1A1A 0,#2B1A12 55%,#5A1A14 100%)!important;border:1px solid #C8A24A!important;border-radius:14px!important;box-shadow:0 6px 18px rgba(0,0,0,.12)}.b2x div.b3oa .kk{color:#E9C46A!important}.b2x div.b3oa .hh{color:#fff!important}.b2x div.b3oa .cta{background:#F7CE46!important;color:#1A1A1A!important}.b2x div.b3oa .sl a{color:#E8DCC8!important}.b2x div.b3oa .sl img{border:2px solid #1A1A1A!important;box-shadow:0 0 0 1.5px #C8A24A!important}.b2x .b3hh .hno{position:relative;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;min-width:32px;padding:0!important;margin:8px 12px 0 2px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#F0675B 0,#C8302A 45%,#8E1A14 100%);color:#fff;font-size:14px;font-weight:800;vertical-align:middle;line-height:1;box-shadow:inset 0 0 0 2px rgba(247,206,70,.7),0 2px 4px rgba(0,0,0,.18);font-family:-apple-system,"Helvetica Neue",Arial,sans-serif}.b2x .b3hh .hno::before{content:"";position:absolute;top:-6px;left:50%;transform:translateX(-50%);width:11px;height:6px;background:linear-gradient(#F7CE46,#C8A24A);border-radius:2px 2px 1px 1px}.b2x .b3hh .hno::after{content:"";position:absolute;top:-12px;left:50%;transform:translateX(-50%);width:7px;height:7px;border:1.5px solid #C8A24A;border-radius:50%;box-sizing:border-box}.b2x .b3ct td.h .tno{position:relative;display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;margin:8px 6px 4px 0;border-radius:50%;background:radial-gradient(circle at 34% 30%,#F0675B 0,#C8302A 45%,#8E1A14 100%);color:#fff;font-size:11px;font-weight:800;line-height:1;box-shadow:inset 0 0 0 1.5px rgba(247,206,70,.7)}.b2x .b3ct td.h .tno::before{content:"";position:absolute;top:-4px;left:50%;transform:translateX(-50%);width:8px;height:4px;background:#E9C46A;border-radius:2px 2px 0 0}.b2x a.b3ban{display:flex;align-items:stretch;min-height:150px;margin:22px 0 26px;border-radius:14px;overflow:hidden;text-decoration:none!important;background:linear-gradient(120deg,#1A1A1A 0,#2B1A12 60%,#5A1A14 100%);color:#fff!important;border:1px solid #C8A24A;box-shadow:0 6px 18px rgba(0,0,0,.12)}.b2x a.b3ban .bi{flex:0 0 180px;width:180px;align-self:center;aspect-ratio:1/1;position:relative;background:#111}.b2x a.b3ban .bi img{display:block;width:100%!important;height:100%!important;object-fit:contain;margin:0!important;border-radius:0!important}.b2x a.b3ban .bt{flex:1;display:flex;flex-direction:column;justify-content:center;gap:4px;padding:16px 22px}.b2x a.b3ban small{font-size:11px;letter-spacing:.22em;color:#E9C46A;font-weight:700}.b2x a.b3ban b{font-size:19px;line-height:1.4;color:#fff}.b2x a.b3ban i{font-style:normal;font-size:14px;color:#E8DCC8;line-height:1.6}.b2x a.b3ban u{align-self:flex-start;margin-top:8px;text-decoration:none;background:#F7CE46;color:#1A1A1A;font-weight:800;font-size:14px;padding:7px 16px;border-radius:30px}@media(max-width:640px){.b2x a.b3ban small{letter-spacing:.08em;font-size:10.5px}.b2x a.b3ban{min-height:0}.b2x a.b3ban .bi{flex-basis:118px;width:118px}.b2x a.b3ban .bt{padding:12px 14px}.b2x a.b3ban b{font-size:16px}.b2x a.b3ban i{font-size:13px}.b2x a.b3ban u{font-size:13px;padding:6px 12px}}.b2x h3.b3sec{font-size:21px!important;font-weight:800;color:#1A1A1A;margin:34px 0 10px;padding:10px 16px;background:#FBF5E6;border:0!important;border-radius:10px;line-height:1.45;scroll-margin-top:120px}.b2x .hk h5{margin:0 0 8px;font-size:19px!important;color:#1A1A1A;font-weight:800;padding-left:0;border:0!important;line-height:1.4}.b2x .hk h4{padding-left:0!important;border-left:0!important}@media(max-width:640px){.b2x .hk h5{font-size:17px!important}.b2x h3.b3sec{font-size:18px!important}}.b2x .ans.b3sum{background:#FBF5E6!important;color:#3f3a33!important;border:1px solid #E8D9B2!important;outline:0!important;border-radius:12px!important;padding:14px 18px!important;margin:4px 0 22px!important}.b2x .ans.b3sum .ans-h{font-size:16px!important;color:#8E5B12!important;margin:0 0 6px!important}.b2x .ans.b3sum ol{margin:0!important;font-size:14px!important;line-height:1.65!important}.b2x .ans.b3sum li{color:#3f3a33!important;margin:0 0 3px!important}.b2x .ans.b3sum li b{color:#1A1A1A}.b2x .b3t td small.nt,.b2x small.nt{color:#B03426!important;font-weight:700!important;display:block;margin-top:6px;font-size:12.5px;line-height:1.55;color:#B03426;font-weight:700;white-space:normal}.b2x .b3t th:nth-child(3),.b2x .b3t td:nth-child(3),.b2x .b3t th:nth-child(5),.b2x .b3t td:nth-child(5),.b2x .b3t th:nth-child(6),.b2x .b3t td:nth-child(6){white-space:nowrap}.b2x .b3tw{max-width:100%}.b2x .b3t td:nth-child(1){width:124px;min-width:118px}.b2x .b3t td:nth-child(4){min-width:136px}.b2x .b3t th,.b2x .b3t td{padding-left:10px!important;padding-right:10px!important}.b2x .b3t td:nth-child(4) small{display:block;line-height:1.55}.b2x .b3t td.rh small.en{display:block;font-size:11.5px;font-weight:600;color:#8a8073;letter-spacing:.02em;margin-top:2px;white-space:normal}.b2x .b3t td.kmenu{min-width:200px;white-space:normal}.b2x .b3t td.kmenu small{display:block;margin-top:6px;font-size:12.5px;line-height:1.65;color:#5c544a;font-weight:400}.b2x .b3t td.kmenu small b{color:#9A7B2E;font-weight:800}.b2x .b3flt{display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 10px}.b2x .b3flt button{appearance:none;border:1px solid #E8D9B2;background:#fff;color:#3f3a33;padding:7px 14px;font-size:13px;font-weight:700;border-radius:20px;cursor:pointer;line-height:1}.b2x .b3flt button.on{background:#1A1A1A;color:#F7CE46;border-color:#1A1A1A}.b2x .b3t tr.hide{display:none}.b2x .b3t small{color:#9A7B2E;font-size:12.5px}.b2x .ao-h3{scroll-margin-top:120px}.b2x .ao-h3.b3hh .hl{background:linear-gradient(180deg,transparent 56%,#F8D5CE 56%);color:#2b2420;padding:0 6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}.b2x .b3t tr.kao td{background:#FFF6DD!important}@media(max-width:700px){.b2x .b3tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:8px 0 22px;border:1px solid #EBE3D2;border-radius:10px}.b2x table.b3t{display:table!important;width:auto!important;min-width:640px;margin:0!important;border:0!important;font-size:13.5px!important}.b2x table.b3t thead{display:table-header-group!important}.b2x table.b3t tbody{display:table-row-group!important}.b2x table.b3t tr{display:table-row!important;width:auto!important;border:0!important;border-radius:0!important;margin:0!important;background:none}.b2x table.b3t td,.b2x table.b3t th{display:table-cell!important;width:auto!important;padding:9px 10px!important;border-top:1px solid #EBE3D2!important}.b2x table.b3t td[data-label]:before{display:none!important}.b2x table.b3t td[data-label]{white-space:nowrap}.b2x table.b3t td.rh,.b2x table.b3t th:first-child{position:sticky;left:0;z-index:2;box-shadow:2px 0 0 #E2CC8E}.b2x table.b3t th:first-child{background:#1A1A1A!important}.b2x table.b3t td.rh{white-space:normal;min-width:7.5em}.b2x .b3tw+.src,.b2x .swh+.b3tw{margin-top:0}}@media(min-width:701px){.b2x .b3t tr.kao td{border-top:2px solid #C8A24A!important}}@media(max-width:700px){.b2x .b3t tr.kao{border-color:#E2CC8E!important}.b2x .b3t tr.kao td{border-top:0!important;border-bottom:1px solid #EFE3C6!important}.b2x .b3t tr.kao td:last-child{border-bottom:0!important}}.b2x .b3t tr.kao td.rh small{font-weight:600;color:#9A7B2E;font-size:11.5px}.b2x .b3t td.rh{background:#F3E4BD!important;color:#3A2A10!important;border-bottom:1px solid #E2CC8E!important}.b2x .b3t td.rh a{color:#3A2A10!important;text-decoration-color:#B8902F!important}</style>'
flt_js='<script>(function(){var b=document.querySelectorAll(".b3flt button"),r=document.querySelectorAll(".b3ct tbody tr");[].forEach.call(b,function(x){x.addEventListener("click",function(){var f=x.getAttribute("data-f");[].forEach.call(b,function(y){y.classList.toggle("on",y===x)});[].forEach.call(r,function(t){var s=f==="all"||(f==="deliv"?t.getAttribute("data-d")==="1":t.getAttribute("data-t")===f);t.classList.toggle("hide",!s)})})})})();</script>'
tail=tail.replace('推介聖誕套餐','精選聖誕套餐')
_tree='<a class="sx" href="'+U+'/product/christmas-tree-cold-cut-cheese-platter/" target="_blank" rel="noopener"><span class="sx-ph"><img src="'+UP+'2026/11/IMG_3545-600x600.jpg" alt="聖誕樹芝士火腿拼盤" loading="lazy" style="object-fit:cover"><em><b>M</b>size</em></span><span class="sx-tx"><small>聖誕神秘單品．所有套餐均可加配</small><b>聖誕樹芝士火腿拼盤</b><i>Coppa・Salame・Pepperoni</i><strong>HK$<span>1,188</span> 起</strong><u>立即加配</u></span></a>'
_k=tail.index('<a class="sb-all" href="'+U+'/catering/christmas/"')
tail=tail[:_k]+_tree+tail[_k:]
# 中間 b2 intro 到 </main> 全部替換

import re as _re
PKG={h['k']:_re.sub(r'（[^（）]*人[^（）]*）$','',h['item']).strip() for h in H}
PKG['regal']='富豪聖誕派對套餐 A／B'; PKG['alt']='聖誕金雞獻禮／聖誕寶藏箱套餐'
# ---- 比較表改用方案 C（精簡表格，菜式全部展開）----
from bs4 import BeautifulSoup as _BS
def _toC(html):
    i=html.index('<table class="ao-rtable b3t"'); j=html.index('</table>',i)+8
    sp=_BS(html[i:j],'html.parser'); rows=''
    for tr in sp.select('tbody tr'):
        td=tr.find_all('td'); rh=td[0]; a=rh.find('a'); en=rh.find('small',class_='en'); pick=rh.find('small',class_='pick')
        c=td[1]; menu=note=''
        for x in c.find_all('small'):
            if 'nt' in (x.get('class') or []): note=x.decode_contents()
            else: menu=x.decode_contents()
        typ=''.join(t for t in c.find_all(string=True,recursive=False)).strip()
        hk=a.get('href','').lstrip('#'); nb=(f'<span class="tno">{HNO[hk]}</span>' if hk in HNO else ''); pn=PKG.get(hk,''); pnh=('<b class="pn">'+pn+'</b>') if pn else ''
        tc='party' if ('多款主菜' in typ or '派對' in typ) else 'side'
        pr=td[3]; pb=pr.find('b').get_text(); ps=pr.find('small'); ps=ps.decode_contents() if ps else ''
        dv=td[5].get_text(); dc='yes' if ('送' in dv and '自取' not in dv) else 'no'
        kao='kao' in (tr.get('class') or [])
        sub=(en.get_text() if en else ('🎄 編輯私心之選' if pick else ''))
        per=td[4].get_text(); per_s=(per+'／位') if per.strip()!='—' else '每位未能計算'
        ex=(f'<p class="mn">{menu}</p>' if menu else '')+(f'<p class="ps">{ps}</p>' if ps else '')+(f'<p class="nt2">{note}</p>' if note else '')
        rows+=(f'<tr class="{"kao" if kao else ""}" data-t="{tr.get("data-t")}" data-d="{tr.get("data-d")}"><td class="h">{nb}<a href="{a.get("href")}">{a.get_text()}</a><small>{sub}</small></td>'
               f'<td>{pnh}<span class="tp {tc}">{typ}</span>{ex}</td><td class="n">{td[2].get_text()}</td><td class="n"><b class="pz">{pb}</b><small>{per_s}</small></td>'
               f'<td class="n"><span class="dl {dc}">{dv}</span></td></tr>')
    t=('<table class="b3ct"><thead><tr><th>酒店</th><th>內容</th><th>人數</th><th>價錢</th><th>送貨</th></tr></thead><tbody>'+rows+'</tbody></table>')
    return html[:i]+t+html[j:]
CTCSS=('<style>.b2x .b3tw{overflow-x:auto;border:1px solid #EBE3D2;border-radius:12px;margin:8px 0 22px}'
 '.b2x .b3ct{width:100%;border-collapse:collapse;font-size:14.5px;min-width:600px;margin:0;border:0}'
 '.b2x .b3ct th{background:#FBF5E6;color:#6b4e12;text-align:left;padding:10px 12px;font-size:13px!important;font-weight:800;border-bottom:2px solid #C8A24A;white-space:nowrap}'
 '.b2x .b3ct td{padding:12px;border-top:1px solid #F0E7D6;vertical-align:top;line-height:1.6;background:#fff}'
 '.b2x .b3ct tbody tr:nth-child(even) td{background:#FFFCF6}'
 '.b2x .b3ct td.h{width:130px}.b2x .b3ct td.h a{display:block;color:#1A1A1A!important;font-weight:800;text-decoration-color:#C8A24A}.b2x .b3ct td.h small{display:block;font-size:11.5px;color:#9a8f7e;line-height:1.45;margin-top:2px}'
 '.b2x .b3ct td.n{white-space:nowrap}.b2x .b3ct td.n small{display:block;font-size:12px;color:#8a8073}'
 '.b2x .b3ct .tp,.b2x .b3ct .dl{display:inline-block;font-size:12.5px;font-weight:800;padding:3px 10px;border-radius:20px;white-space:nowrap;line-height:1.5}'
 '.b2x .b3ct .tp.party{background:#B03426;color:#fff}.b2x .b3ct .tp.side{background:#F3E4BD;color:#6b4e12}'
 '.b2x .b3ct .dl.yes{background:#E6F3EA;color:#1f6b3a}.b2x .b3ct .dl.no{background:#F1ECE4;color:#6b6257}'
 '.b2x .b3ct b.pn{display:block;color:#1A1A1A;font-size:14px;margin:0 0 5px;line-height:1.45}.b2x .b3ct .pz{color:#1A1A1A;font-size:16px}'
 '.b2x .b3ct p{margin:6px 0 0!important;font-size:12.5px!important;line-height:1.7!important}.b2x .b3ct p.mn{color:#5c544a}.b2x .b3ct p.mn b{color:#9A7B2E}.b2x .b3ct p.ps{color:#9A7B2E}.b2x .b3ct p.nt2{color:#B03426;font-weight:700}'
 '.b2x .b3ct tr.kao td{background:#FFF3D6!important;border-top:2px solid #C8A24A}.b2x .b3ct tr.hide{display:none}'
 '@media(max-width:640px){.b2x .b3ct{font-size:14px}.b2x .b3ct td.h{width:110px}.b2x .b3ct td:first-child{position:sticky;left:0;z-index:1;box-shadow:1px 0 0 #EBE3D2}}</style>')
out=head+KVCSS+VSCSS+XCSS+KV+main+xeb+'\n'+src+'\n'+tail.replace('</main>','</main>'+css_add,1)+faq_ld+il_ld+flt_js+XJS
out=_toC(out).replace('</main>',CTCSS+'</main>',1)
out=out.replace('&display=swap&text=','&family=Noto+Sans+TC:wght@900&display=swap&text=',1)
# 字型子集：加入新字
m=re.search(r'(&text=)([^"&]+)',out)
if m:
    old=up.unquote(m.group(2)); add=''.join(sorted(set('4 間派對套餐＋6 間火雞連配菜 酒店到會 2026！10 間聖誕外賣比較 2026 聖誕限定 聖誕火雞 2026！10 間酒店外賣比較 附價錢、截單日、送貨方法 四季／文華東方／瑰麗／朗廷／唯港薈 酒店到會比較 精選 早鳥優惠陸續截止 四季酒店 文華東方 Kitchen AO 原隻黃油雞套餐 2026聖誕限定 截單日 送貨／自取 早鳥快截止！ 10間比較！ 2026聖誕限定 價錢／截單／送貨 四季文華東方原隻火雞 Kitchen AO 黃油雞 Christmas Turkey 酒店聖誕火雞 怎樣選？ 10間酒店聖誕火雞及派對套餐比較 附價錢、截單及送貨安排 原隻火雞 酒店派對套餐 南乳黃油雞 煙燻牛肉')-set(old)))
    out=out.replace(m.group(0),m.group(1)+up.quote(old+add,safe=''))
open(os.path.join(D,'b3-hotel-christmas-turkey-BLOG-WORDPRESS.html'),'w',encoding='utf-8').write(out)
t=re.sub(r'<style.*?</style>|<script.*?</script>','',out,flags=re.S);t=re.sub(r'<[^>]+>','',t)
print(len(out),{w:t.count(w) for w in ['揀','咗','嘅','唔','係','睇','——','→','聖誕大餐','酒店級','推介','聖誕小食推介','EARLY88']})
