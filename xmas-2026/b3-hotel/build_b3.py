# B3（KW 表 B5）酒店到會 2026 blog 產生器｜資料核對日期 2026-12-06
import json, html
U='https://aoaodelivery.com'
UP=U+'/wp-content/uploads/'
NF='target="_blank" rel="nofollow noopener"'
IN='target="_blank" rel="noopener"'
H=[ # type: set / turkey
 dict(k='isl',t='set',name='港島香格里拉',en='Island Shangri-La',area='金鐘',
  title='港島香格里拉聖誕到會｜海陸兼備的節日派對套餐',item='節日派對套餐（8 至 10 人）',pax='8–10',price=5888,offer='',per='約 HK$589–736',
  desc='火雞與蜜餞火腿雙主菜，配法式龍蝦濃湯、阿拉斯加帝王蟹腳及法式雞尾酒龍蝦，另有忌廉小椰菜、薯蓉、紫椰菜、栗子及蘋果派，海陸兼備；另有 12 至 14 人套餐，加入巴力三文魚、鵝肝醬及朱古力聖誕樹頭蛋糕；另有豪華聖誕火雞禮盒（8 至 10 人，HK$2,988），只有火雞連配菜。',
  order='最少提前 3 個工作天訂購',get='只限自取：11 月 23 日至 12 月 26 日供應，於港島香格里拉五樓高美食店（Island Gourmet）憑訂單二維碼換領；11 月 30 日前訂購的早鳥優惠已結束',deliv='只限自取',
  url='https://www.shangri-la.com/tc/hongkong/islandshangrila/offer-detail/dining/isl-celebration-turkey-2026/',ver=True),
 dict(k='rgke',t='set',name='九龍東帝苑酒店',en='The Royal Garden Kowloon East',area='將軍澳',
  title='九龍東帝苑聖誕到會｜栗子釀火雞配芒果拿破崙',item='聖誕外賣派對套餐 A（8 至 12 人）',pax='8–12',price=3588,offer='網店 85 折 HK$3,049.8；繁忙日子 9 折 HK$3,229.2',per='約 HK$254–381',
  desc='聖誕火雞配栗子餡料，加上香烤黑毛豬扒配桃肉紅酒汁、三文魚刺身及凍肉芝士拼盤，以招牌芒果拿破崙及栗子樹頭蛋糕作結；12 至 18 人的套餐 B（HK$4,688）另有澳洲 M2 和牛西冷及燒羊扒。',
  order='訂購後 24 小時內收到確認電郵',get='12 月 11 日至 2027 年 1 月 3 日中午 12 時至晚上 7 時自取或外送；運費將軍澳 $200、九龍及西貢 $300、港島 $350、新界 $400',deliv='可送貨',
  url='https://eshop.rgke.com.hk/zh/christmas-party-takeaway-2026',ver=True),
 dict(k='ren',t='turkey',name='香港萬麗海景酒店',en='Renaissance Hong Kong Harbour View',area='灣仔',
  title='萬麗海景酒店聖誕到會｜歐式香料火雞外賣套餐',item='佳節歡聚火雞外賣套餐（5 至 8 人）',pax='5–8',price=2288,offer='',per='約 HK$286–458',
  desc='原隻 Butterball 香烤火雞（5 公斤），配香料南瓜沙律、忌廉薯蓉、肉桂丁香烤紫椰菜、芝士焗四季豆及栗子聖誕樹頭蛋糕；只要火雞連醬汁的版本為 HK$1,388。',
  order='最少提前 3 天訂購',get='只限自取：12 月 7 日至 27 日上午 11 時至晚上 6 時，於酒店閣樓 Food Studio 提取',deliv='只限自取',
  url='https://renhongkong-eshop.com/zh/Yuletide-Splendour-Turkey-To-Go',ver=True),
 dict(k='icon',t='set',name='唯港薈',en='Hotel ICON',area='尖沙咀東',
  title='唯港薈聖誕到會｜法國迷你火雞配 GODIVA 朱古力小屋',item='聖誕美食豪華組合（4 至 6 人）',pax='4–6',price=1988,offer='早鳥價 HK$1,788 已於 12 月 9 日結束',per='約 HK$331–497',
  desc='法國迷你火雞配多款冰鎮海鮮，加上 GODIVA 黑朱古力聖誕小屋，適合小型聚會。',
  order='最少提前 3 天訂購，12 月 24 日截止預訂',get='只限自取：12 月 12 至 13 日及 18 至 26 日上午 11 時 30 分至晚上 8 時，於大堂餐廳 GREEN 提取',deliv='只限自取',
  url='https://eshop.hotel-icon.com/tc/christmas-2026/productDetail/?id=215291',ver=True),
 dict(k='fs',t='turkey',name='香港四季酒店',en='Four Seasons Hotel Hong Kong',area='中環',
  title='四季酒店聖誕火雞｜慢火烤 Butterball 火雞配干邑肉汁',item='慢火烤火雞及 6 款經典配菜（6 至 8 人）',pax='6–8',price=3980,offer='',per='約 HK$498–663',
  desc='7 至 8 公斤 Butterball 火雞，配干邑肉汁、紅莓醬、牛仔肉腸鼠尾草洋蔥餡、燴紫椰菜、糖漬栗子、煙肉炒抱子甘藍及焗南瓜薯蓉等配菜。',
  order='最少提前 72 小時訂購',get='只限自取：12 月 6 日至 31 日上午 11 時至晚上 8 時，於酒店大堂四季餅店提取',deliv='只限自取',
  url='https://shopfourseasonshk.com/products/slow-roasted-butterball-turkey-set-with-6-side-dishes-included-7kg-8kg-6-8-persons-%E6%85%A2%E7%81%AB%E7%83%A4%E7%81%AB%E9%9B%9E-%E7%B6%93%E5%85%B8%E9%85%8D%E8%8F%9C%E5%8F%8A%E5%B9%B2%E9%82%91%E8%82%89%E6%B1%81-7-8%E5%85%AC%E6%96%A4-%E4%BE%9B6-8%E4%BA%BA%E4%BA%AB%E7%94%A8',ver=True),
 dict(k='rw',t='turkey',name='香港瑰麗酒店',en='Rosewood Hong Kong',area='尖沙咀',
  title='瑰麗酒店聖誕火雞套餐｜HENRY 扒房原味或松露火雞連配菜',item='瑰麗聖誕節火雞連配菜（10 人）',pax='10',price=2988,offer='松露風味 HK$3,488',per='約 HK$299',
  desc='HENRY 扒房 8 公斤原隻火雞，可選原味或松露風味，配薯蓉、抱子甘藍燴栗子和煙肉、烤根莖類蔬菜、香腸紅莓餡料、火雞肉汁及紅莓醬；另有聖誕火腿套餐（10 人，HK$2,988）及香烤連骨肉眼扒套餐（4 至 6 人，HK$3,888），配菜相同。',
  order='最少提前 3 天訂購，12 月 24 日截單',get='2026 年 12 月 19 日至 27 日期間可安排送貨或於香港瑰麗酒店自取；最後訂購日期為 12 月 24 日',deliv='可送貨',
  url='https://www.rosewoodhkshop.com/zh-hant/products/rosewood-christmas-turkey-4',ver=True),
 dict(k='mo',t='turkey',name='香港文華東方酒店',en='Mandarin Oriental, Hong Kong',area='中環',
  title='文華東方聖誕火雞｜雞雜肉汁配烤甘筍及薯仔',item='節日烤火雞（7 至 8 人）',pax='7–8',price=2988,offer='早鳥 9 折 HK$2,689.2（12 月 10 日或之前）',per='約 HK$374–427',
  desc='約 7 至 8 公斤火雞，配餡料、紅莓醬、雞雜肉汁、烤甘筍及烤薯仔，可選切件服務，方便在家宴客。',
  order='最少提前 72 小時訂購，12 月 10 日截單',get='12 月 1 日至 28 日送貨，運費按地區另計',deliv='可送貨',
  url='https://hongkong.mandarinorientalshop.com/products/roast-turkey-1',ver=True),
 dict(k='mira',t='turkey',name='香港美麗華酒店',en='The Mira Hong Kong',area='尖沙咀',
  title='美麗華酒店聖誕火雞｜英國走地火雞配英式節日配菜',item='COCO 佳節饌嚐聖誕火雞派對外賣禮盒（8 至 10 人）',pax='8–10',price=2288,offer='9 折 HK$2,059.2（推廣至 12 月 26 日）',per='約 HK$229–286',
  desc='Larchwood Farm 英國自由放養走地火雞（6 至 7 公斤），配黑松露薯蓉、柑橘香料烤栗子、煙肉香腸卷、楓糖烤南瓜及兩款醬汁。',
  order='最少提前 3 天訂購',get='11 月 20 日至 12 月 26 日供應，可自取或外送；12 月 24 及 25 日只限自取',deliv='可送貨',
  url='https://www.mira-eshop.com/tc/product/coco-festive-roasted-turkey-takeaway-set',ver=True),
 dict(k='regal',t='set',name='富豪酒店',en='Regal Hotels',area='5 間酒店取貨',
  title='富豪酒店聖誕到會｜派對套餐 A／B 及臘味糯米火雞',item='至尊臘味糯米聖誕火雞（6 公斤）',pax='約 6–10',price=1688,offer='早鳥價 HK$1,350（12 月 19 日前）',per='約 HK$169–281',
  desc='以鮑魚、花膠、蝦乾、臘肉、臘腸及潤腸等入餡的糯米火雞，把港式冬日滋味帶到聖誕餐桌；另有傳統聖誕火雞及黑松露羊肚菌八寶飯火雞；派對套餐 A（HK$2,575，早鳥 HK$2,060）及 B（HK$4,480，早鳥 HK$3,584）亦可訂購，惟官網未有列明人數及菜式。',
  order='最少提前 72 小時網上訂購',get='不設外送：12 月 1 日至 2027 年 1 月 1 日中午 12 時至晚上 8 時，於富豪香港、富豪九龍、富豪機場、麗豪及麗豪航天城酒店領取',deliv='只限自取',
  url='https://eshop.regalhotel.com/products/regal-assorted-turkey-6kg-1',ver=True),
 dict(k='lh',t='turkey',name='香港朗廷酒店',en='The Langham, Hong Kong',area='尖沙咀',
  title='朗廷酒店聖誕火雞套餐｜節日火雞歡聚套餐',item='節日火雞歡聚套餐（約 6 公斤，6 至 10 人）',pax='6–10',price=2388,offer='只要火雞連肉汁及蔓越莓醬 HK$1,388',per='約 HK$239–398',
  desc='約 6 公斤原隻烤火雞，配聖誕栗子肉餡卷、胡蘿蔔、小椰菜、薯蓉、火雞肉汁及蔓越莓醬；另有澳洲上等牛肋骨（8 至 10 人，HK$1,888 起）可另外訂購。',
  order='按網店可選日期預訂',get='只限自取：於選定日期及時間到酒店大堂領取',deliv='只限自取',
  url='https://langhamhk.buys.hk/zh/deluxe-turkey-to-go-2026',ver=True),
]
def money(n): return 'HK$'+format(n,',')
def badge(d): 
    c={'可送貨':'ok','只限自取':'pk','須查詢':'q'}[d]; return f'<span class="bd {c}">{d}</span>'
rows=''.join(f'<tr data-t="{h["t"]}" data-d="{"1" if h["deliv"]=="可送貨" else "0"}"><td><b>{h["name"]}</b><small>{h["en"]}</small></td><td>{"派對套餐" if h["t"]=="set" else "原隻火雞"}</td><td>{h["pax"]} 人</td><td><b>{money(h["price"])}</b>{("<small>"+h["offer"]+"</small>") if h["offer"] else ""}</td><td>{h["per"]}</td><td>{badge(h["deliv"])}</td><td><a href="#{h["k"]}">詳情 ›</a></td></tr>' for h in H)
def card(h):
    return f'''<section class="hc" id="{h["k"]}"><h3>{h["title"]}</h3>
<dl><dt>酒店</dt><dd>{h["name"]} {h["en"]}（{h["area"]}）</dd><dt>套餐</dt><dd>{h["item"]}</dd><dt>價錢</dt><dd><b>{money(h["price"])}</b>{("｜"+h["offer"]) if h["offer"] else ""}</dd><dt>每位約</dt><dd>{h["per"]}（按原價及建議人數計算）</dd><dt>訂購</dt><dd>{h["order"]}</dd><dt>送貨／自取</dt><dd>{badge(h["deliv"])} {h["get"]}</dd></dl>
<p>{h["desc"]}</p><a class="out" href="{h["url"]}" {NF}>前往{h["name"]}訂購頁 ›</a></section>'''
sets=''.join(card(h) for h in H if h['t']=='set')
turk=''.join(card(h) for h in H if h['t']=='turkey')
def dish(img,name,desc): return f'<figure class="dc"><img src="{UP}{img}" alt="{name}｜Kitchen AO 聖誕到會" loading="lazy" width="600" height="600"><figcaption><b>{name}</b><span>{desc}</span></figcaption></figure>'
cta1=''.join([dish('2026/11/20_26xmas-chicken-2-768x768.jpg','燒南乳香慢煮原隻黃油雞','本地黃油雞經南乳醃製、低溫慢煮及高溫炙燒，皮脆肉嫩，配聖誕玫瑰金巴利汁。'),
 dish('2026/11/20_26xmas-chestnut-pastry-768x768.jpg','芒果粟子蓉冬日酥盒','日本栗子蓉盛於酥盒，綴以鮮芒果粒，栗香帶果香。'),
 dish('2026/11/20_26xmas-prawn-salad-768x768.jpg','紅寶神石榴大蝦柚肉沙律','石榴、大蝦及柚肉配柚子檸檬油醋汁，為烤雞添上清新滋味。'),
 dish('2026/11/20_26xmas-korea-rice-768x768.jpg','玫瑰醬泡菜海蝦意大利飯','韓式玫瑰醬及泡菜融入意大利飯，香濃微辣。')])
cta2=''.join([dish('2026/11/20_26xmas-beef-box.jpg','寶箱煙燻慢煮美國牛翼板肉','下肩胛翼板肉慢煮後煙燻炙烤，外層焦香、內裏軟嫩，以復古寶箱盛載。'),
 dish('2026/11/20_26xmas-mentaiko-crossant-768x768.jpg','明太子芝士忌廉牛角酥','明太子融入忌廉芝士，配牛角酥，一口份量適合暖場。'),
 dish('2026/11/20_26xmas-bowl-jai-600x600.jpg','雙重龍蝦三重芝士煲仔鍋飯','飯粒吸滿龍蝦汁，再拌入流心布袋芝士。'),
 dish('2026/11/20_26xmas-pistachio-tart-600x600.jpg','聖誕馴鹿脆脆開心果朱古力撻','開心果白朱古力醬配果仁碎及朱古力曲奇鹿角，一人一件。')])
faq=[('香港酒店聖誕火雞要提早多久訂購？','大部分酒店要求最少提前 3 天或 72 小時訂購。部分設有截單日，例如文華東方 12 月 10 日截單，瑰麗及唯港薈 12 月 24 日截止預訂；早鳥優惠亦各有期限（唯港薈 12 月 9 日、文華東方 12 月 10 日、富豪 12 月 19 日），平安夜及聖誕節的取貨時段較快額滿。'),
 ('哪些酒店聖誕火雞可以送貨？','本文 10 間酒店中，香港瑰麗酒店（12 月 19 日至 27 日）、香港文華東方酒店、香港美麗華酒店（12 月 24 及 25 日只限自取）及九龍東帝苑酒店（運費 HK$200 至 400）提供外送；港島香格里拉、四季、朗廷、唯港薈、萬麗海景及富豪酒店只限自取。'),
 ('一隻火雞夠多少人吃？','一般可按每人約 1 磅（約 450 克）生火雞計算：6 公斤火雞約夠 6 至 10 人，7 至 8 公斤約夠 7 至 10 人。如另有其他主菜及配菜，份量可以再減。'),
 ('酒店火雞取回家後如何翻熱？','以香港瑰麗酒店的建議為例：焗爐預熱至攝氏 200 度，火雞加熱約 20 至 25 分鐘，中心溫度達攝氏 72 至 75 度即可；配菜可與火雞一同放入焗爐，肉汁則以爐具加熱至滾。實際做法請以各酒店附上的說明為準。'),
 ('酒店聖誕火雞適合配搭甚麼美食？','傳統配搭有栗子餡料、紅莓醬、薯蓉及烤蔬菜。想令餐桌更豐富，可加入煙燻牛肉、海鮮沙律、特色飯類及一口甜品，例如 Kitchen AO 的聖誕寶藏箱及聖誕樹芝士火腿拼盤，全港送貨。')]
faq_html=''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(faq))
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
css='''<style>
.b3h{--ink:#1A1816;--sub:#5d534d;--gd:#C8A24A;--g2:#9A7B2E;--ln:#E6DCC8;--iv:#FBF8F2;font-family:-apple-system,"PingFang HK","Microsoft JhengHei",sans-serif;color:var(--ink);line-height:1.8;font-size:16px}
.b3h *{box-sizing:border-box}
.b3h h2{font-family:"Songti TC","Noto Serif TC",serif;font-weight:600;font-size:26px;line-height:1.4;margin:48px 0 14px;padding-top:16px;position:relative;letter-spacing:.03em}
.b3h h2:before{content:"";position:absolute;left:0;top:0;width:46px;height:3px;background:var(--gd)}
.b3h h3{font-family:"Songti TC","Noto Serif TC",serif;font-weight:600;font-size:20px;line-height:1.45;margin:0 0 12px}
.b3h p{margin:0 0 14px}
.b3h a{color:var(--g2);font-weight:700}
.b3h .upd{display:inline-block;font-size:13px;color:var(--g2);border:1px solid var(--gd);padding:3px 10px;margin:0 0 16px}
.b3h .ans{background:#141210;color:#EDE6D8;padding:22px 24px;margin:18px 0 26px;border-top:2px solid var(--gd)}
.b3h .ans b{color:#E4C77E}
.b3h .ans p.t{font:700 12px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.24em;color:var(--gd);margin:0 0 12px}
.b3h .ans ul{margin:0;padding-left:18px}.b3h .ans li{margin:0 0 6px}
.b3h .ans a{color:#E4C77E}
.b3h .flt{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 12px}
.b3h .flt button{appearance:none;border:1px solid var(--ln);background:#fff;color:var(--ink);padding:7px 14px;font:700 13px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;cursor:pointer;border-radius:20px}
.b3h .flt button.on{background:var(--ink);color:#E4C77E;border-color:var(--ink)}
.b3h .tw{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--ln)}
.b3h table{width:100%;min-width:760px;border-collapse:collapse;font-size:14px;background:#fff}
.b3h th{background:#141210;color:#E4C77E;text-align:left;padding:10px;font-weight:700;white-space:nowrap}
.b3h td{padding:10px;border-top:1px solid #EFE6D2;vertical-align:top}
.b3h td small{display:block;font-size:12px;color:var(--sub);font-weight:400}
.b3h tr.hide{display:none}
.b3h .bd{display:inline-block;font-size:12px;font-weight:700;padding:2px 8px;border-radius:12px;white-space:nowrap}
.b3h .bd.ok{background:#E8F3EC;color:#1E6B45}.b3h .bd.pk{background:#F4EFE4;color:#7A6A4F}.b3h .bd.q{background:#FBF1E2;color:#9A6A1E}
.b3h .note{font-size:13px;color:var(--sub);margin:8px 0 0}
.b3h .hc{border:1px solid var(--ln);background:#fff;padding:22px 22px 18px;margin:0 0 18px;scroll-margin-top:120px}
.b3h .hc dl{display:grid;grid-template-columns:92px 1fr;gap:6px 12px;margin:0 0 12px;font-size:14.5px}
.b3h .hc dt{color:var(--g2);font-weight:700}.b3h .hc dd{margin:0}
.b3h .out{display:inline-block;border-bottom:1px solid var(--gd);text-decoration:none!important;font-size:14px}
.b3h .cta{background:var(--iv);border:1px solid var(--ln);padding:26px 22px;margin:30px 0}
.b3h .cta .k{font:700 11.5px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.24em;color:var(--g2);margin:0 0 8px}
.b3h .dg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:16px 0}
.b3h .dc{margin:0;background:#fff;border:1px solid var(--ln)}
.b3h .dc img{display:block;width:100%!important;height:auto!important;aspect-ratio:1/1;object-fit:cover;margin:0!important}
.b3h .dc figcaption{padding:10px 12px 12px;font-size:13.5px;line-height:1.6}
.b3h .dc b{display:block;font-family:"Songti TC","Noto Serif TC",serif;font-size:15px;margin:0 0 4px}
.b3h .btn{display:inline-block;background:#141210;color:#E4C77E!important;padding:12px 22px;text-decoration:none!important;font:700 14px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.08em}
.b3h details{border-bottom:1px solid var(--ln);padding:12px 0}
.b3h summary{cursor:pointer;font-weight:700;font-family:"Songti TC","Noto Serif TC",serif;font-size:17px}
.b3h details p{margin:8px 0 0;color:var(--sub)}
@media(max-width:768px){.b3h h2{font-size:22px}.b3h .dg{grid-template-columns:repeat(2,minmax(0,1fr))}.b3h .hc dl{grid-template-columns:78px 1fr}}
</style>'''
cheapest_set=min((h for h in H if h['t']=='set'),key=lambda h:h['price'])
body=f'''<div class="b3h">
{css}
<p class="upd">資料更新：2026 年 12 月 6 日｜價錢及日期以酒店網店為準</p>
<p>火雞是西式聖誕餐的主角。香港不少酒店都推出原隻烤火雞及聖誕派對套餐，由前菜、主菜到甜品一次配好，親友圍坐分享，就是一年一度的節日儀式。</p>
<p>本文整理 2026 年 10 間<b>酒店到會</b>及<b>聖誕火雞訂購</b>選擇，包括 4 間酒店派對套餐及 6 間酒店原隻火雞，一表看清人數、價錢、早鳥截單及送貨或自取安排，並分享火雞以外的配菜建議。</p>
<div class="ans"><p class="t">2026 酒店聖誕火雞重點</p><ul>
<li>價錢最相宜：香港朗廷酒店原隻烤火雞 <b>HK$1,388</b>（約 6 公斤，6 至 10 人）；派對套餐以唯港薈早鳥價 <b>HK$1,788</b>（4 至 6 人）最低。</li>
<li>早鳥即將截止：唯港薈 <b>12 月 9 日</b>、文華東方 <b>12 月 10 日</b>（同日截單）、富豪酒店 <b>12 月 19 日</b>。</li>
<li>可以送貨：香港瑰麗酒店、香港文華東方酒店、香港美麗華酒店及九龍東帝苑酒店；其餘大多只限酒店自取。</li>
<li>不想自取？Kitchen AO <a href="{U}/catering/christmas/" {IN}>聖誕到會套餐</a> HK$1,688 起，原隻黃油雞或煙燻牛肉熱食保溫送到全港。</li>
</ul></div>
<h2>2026 酒店聖誕火雞及派對套餐比較表</h2>
<div class="flt" role="group" aria-label="篩選"><button type="button" class="on" data-f="all">全部 10 間</button><button type="button" data-f="set">派對套餐</button><button type="button" data-f="turkey">原隻火雞</button><button type="button" data-f="deliv">可送貨</button></div>
<div class="tw"><table><thead><tr><th>酒店</th><th>類型</th><th>人數</th><th>價錢</th><th>每位約</th><th>送貨</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">每位價錢按原價及酒店建議人數計算，只供參考。優惠、截單及取貨日期或會更改，訂購前請以酒店網店為準。</p>
<h2>聖誕酒店到會：4 間酒店聖誕派對套餐</h2>
<p>酒店聖誕到會套餐已把節日冷盤、原隻烤火雞及甜品配搭妥當，派對主人家毋須費心籌備整桌菜式。</p>
{sets}
<div class="cta"><p class="k">KITCHEN AO｜CHRISTMAS CATERING</p><h3>不想到酒店自取？原隻黃油雞套餐熱食保溫送到全港</h3>
<p>Kitchen AO 以原隻燒南乳香慢煮黃油雞為聖誕餐桌焦點，配搭日式、韓式及歐式菜式，5 至 40 人套餐可按人數選擇。</p>
<div class="dg">{cta1}</div>
<a class="btn" href="{U}/product-category/christmas-party-catering-set/golden-roast-chicken/" {IN}>查看聖誕金雞獻禮套餐 ›</a></div>
<h2>聖誕火雞訂購：6 間酒店原隻火雞外賣</h2>
<p>同樣是聖誕火雞，產地、烤焗火候、餡料及醬汁不同，就有截然不同的節日滋味；不少酒店亦附有經典配菜，方便自行配搭派對餐單。</p>
{turk}
<h2>如何選擇酒店聖誕火雞？份量、送貨及翻熱</h2>
<h3>份量：每人約 1 磅生火雞</h3>
<p>一般可按每人約 1 磅（約 450 克）生火雞估算：6 公斤火雞約夠 6 至 10 人，7 至 8 公斤約夠 7 至 10 人。如同時準備其他主菜及配菜，份量可以再減。更多份量配搭可參考<a href="{U}/blog/christmas-food-hong-kong/#portion" {IN}>聖誕派對食物份量公式</a>。</p>
<h3>送貨還是自取</h3>
<p>原隻火雞體積大，自取時要預留車位及搬運時間。可送貨的酒店（瑰麗、文華東方、美麗華、東帝苑）運費及送貨日子各有不同；美麗華在 12 月 24 及 25 日只限自取。</p>
<h3>翻熱方法</h3>
<p>以香港瑰麗酒店的建議為例：焗爐預熱至攝氏 200 度，火雞加熱約 20 至 25 分鐘，中心溫度達攝氏 72 至 75 度即可。各酒店會附上翻熱說明，請以說明為準。</p>
<h3>截單日及早鳥優惠</h3>
<p>文華東方 12 月 10 日截單；瑰麗及唯港薈接受預訂至 12 月 24 日。早鳥優惠方面，唯港薈至 12 月 9 日、文華東方至 12 月 10 日、富豪酒店至 12 月 19 日。</p>
<div class="cta"><p class="k">KITCHEN AO｜PARTY ADD-ONS</p><h3>訂了酒店火雞？加配主菜及小食，打造專屬節日餐單</h3>
<p>火雞以外，再加一款煙燻牛肉、一兩款小食及甜品，照顧親友不同口味。Kitchen AO 聖誕寶藏箱及單點美食全港送貨。</p>
<div class="dg">{cta2}</div>
<a class="btn" href="{U}/product-category/christmas-party-catering-set/treasure-box-beef/" {IN}>查看聖誕寶藏箱套餐 ›</a>　<a href="{U}/product/christmas-tree-cold-cut-cheese-platter/" {IN}>聖誕樹芝士火腿拼盤 ›</a></div>
<h2>酒店聖誕到會及火雞訂購常見問題</h2>
{faq_html}
<h2>編輯總結</h2>
<p>訂購酒店聖誕火雞，記得留意截單日及取貨安排：文華東方及唯港薈的早鳥優惠本週截止，瑰麗、文華東方、美麗華及東帝苑可以送貨。如想比較更多到會選擇，可參考<a href="{U}/hong-kong-catering-recommendation/" {IN}>香港到會推介</a>；不想自取的話，Kitchen AO <a href="{U}/catering/christmas/" {IN}>聖誕到會套餐</a>於 12 月 12 日至 27 日熱食保溫送到全港。</p>
<p class="upd">最後更新：2026 年 12 月 6 日</p>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script>(function(){{var d=document.currentScript&&document.currentScript.parentNode;if(!d)return;var b=d.querySelectorAll('.flt button'),r=d.querySelectorAll('tbody tr');[].forEach.call(b,function(x){{x.addEventListener('click',function(){{var f=x.getAttribute('data-f');[].forEach.call(b,function(y){{y.classList.toggle('on',y===x)}});[].forEach.call(r,function(t){{var s=f==='all'||(f==='deliv'?t.getAttribute('data-d')==='1':t.getAttribute('data-t')===f);t.classList.toggle('hide',!s)}})}})}})}})();</script>
</div>'''
import os
D=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(D,'b3-hotel-christmas-turkey-WORDPRESS.html'),'w',encoding='utf-8').write(body)
meta=f'''網址 slug：hotel-christmas-turkey-hong-kong
文章標題（H1）：酒店到會 2026｜10 間酒店聖誕火雞訂購及派對套餐比較（附價錢、截單及送貨）
SEO Title：酒店到會 2026｜10 間酒店聖誕火雞訂購・外賣套餐比較｜Kitchen AO
Meta Description：2026 酒店到會及聖誕火雞訂購比較：10 間香港酒店聖誕火雞及派對套餐，一表看清人數、每位價錢、早鳥截單、送貨或自取，另附不用自取的聖誕到會選擇。
Focus Keyword：酒店到會（副：聖誕火雞訂購、酒店聖誕到會、聖誕火雞外賣、酒店火雞）
分類：香港到會資訊
'''
open(os.path.join(D,'b3-meta.txt'),'w',encoding='utf-8').write(meta)
print(len(body))
