# B4｜聖誕交換禮物推薦（MUJI、IKEA、LOG-ON、Donki）→ WordPress HTML（B2 版型）
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from design import kv as gkv, budget_tags, rnav, eb, tiles

MUJI = [
 gift('MUJI 擴香石連碟（灰色）', '65', '簡約日系擴香石，小巧不佔位，放在書桌或玄關都自然。收禮者可按自己喜好配搭精油，男女皆宜。',
      'https://onlineshop.muji.com.hk/zh-hant/products/4550002868291', 'https://shoplineimg.com/6128bc12414291002e0cf03c/6afef70200b1aa0020e2c72a/800x.webp?source_format=jpg'),
 gift('MUJI USB-C 薄型大風量手提風扇', '128', '冬天送風扇看似反季，但香港天氣冷得不久，轉眼又到濕熱季節。薄身設計放進手袋或背囊都不佔位，通勤及戶外都用得着。',
      'https://onlineshop.muji.com.hk/zh-hant/products/usb-c-handheld-fan-thin-type', 'https://shoplineimg.com/6128bc12414291002e0cf03c/6afea01ad96b070f670bd7b4/800x.webp?source_format=jpg'),
 gift('MUJI 無線 LED 鏡（附 5 倍放大鏡）', '228', '附照明及 5 倍放大鏡，整理儀容、配戴隱形眼鏡或檢查妝容都方便。外觀簡潔，放在辦公桌或家中都合適。',
      'https://onlineshop.muji.com.hk/zh-hant/products/4548076017530', 'https://shoplineimg.com/6128bc12414291002e0cf03c/6afea6ada4e5b640312482e8/800x.webp?source_format=jpg'),
 gift('MUJI 自選通勤禮物包', '323', '把公幹及旅行用得着的小物組成一份禮物包，簡約中見心思：',
      'https://onlineshop.muji.com.hk/products/4550584437595', 'https://shoplineimg.com/6128bc12414291002e0cf03c/6afed37499354b6c27963734/800x.webp?source_format=jpg',
      sub=['舒適貼頸枕（灰色）HK$128', '再生聚酯存衣袋壓縮型 HK$128', 'S 形掛鈎（淺灰色）HK$25', '吊掛小物袋 HK$48']),
]
IKEA = [
 gift('IKEA SKAFTSÄRV LED 裝飾燈', '49.9', '燈光色彩及亮度會隨音樂節奏變化，放在電腦枱、遊戲角落或派對場地，輕鬆營造氣氛。',
      'https://www.ikea.com.hk/zh/products/luminaires/table-lamps/skaftsarv-art-20612829', 'https://www.ikea.com.hk/dairyfarm/hk/images/887/1488793_PE1003518_S4.webp'),
 gift('IKEA KORALLVIPPA 透明連蓋食物盒（6 件套裝）', '149.9', '透明設計配合任何家居風格，方便收納乾貨、零食或廚房食材，實用度高。',
      'https://www.ikea.com.hk/zh/products/storing-and-washing/food-containers/korallvippa-art-70599415', 'https://www.ikea.com.hk/dairyfarm/hk/images/838/1383821_PE962684_S4.webp'),
 gift('IKEA HUMLEMOTT 輕便暖氈（藍灰色）', '249.9', '130 x 170 厘米大小，放在梳化、床尾或辦公室座位都適合，冬天送禮最實際。',
      'https://www.ikea.com.hk/zh/products/cushions-and-accessories/throws/humlemott-art-60549548', 'https://www.ikea.com.hk/dairyfarm/hk/images/469/1146916_PE883170_S4.webp'),
 gift('IKEA NATTBAD 藍牙喇叭（黑色）', '399.9', '在家播放音樂及 Podcast，聚會時亦用得上。黑色設計低調，不論誰抽中都容易配搭。',
      'https://www.ikea.com.hk/zh/products/electronics-and-accessories/sound---sound-accessories/nattbad-art-20601604', 'https://www.ikea.com.hk/dairyfarm/hk/images/801/1380136_PE961631_S4.webp'),
]
LOGON = [
 gift('LOG-ON MEFFERT\'S Mini Molecube 益智玩具', '85', '立體扭計骰版的數獨遊戲，要把六個面各自復原成九種不重複的顏色。造型有趣，拆禮物時最易引起話題。',
      'https://logon.citysuper.com.hk/zh/products/mefferts-mini-mefferts-molecube-301540826', 'https://logon.citysuper.com.hk/cdn/shop/files/Mini_Molecube_Bubbles_HR.jpg?v=1697543195&width=713'),
 gift('LOG-ON RETO Retocolor Bling-Bling 400 菲林相機', '196', '近年菲林相機再次流行，大家都喜歡菲林相的朦朧感及沖曬出來的驚喜。帶點復古味道，適合記錄旅行及日常街景。',
      'https://logon.citysuper.com.hk/zh/products/reto-retocolor-bling-bling-400-35mm-camera-301557955', 'https://logon.citysuper.com.hk/cdn/shop/files/301557955_20250822_6_0002_02.jpg?v=1756110703&width=713'),
 gift('LOG-ON THECOOPIDEA Gan Block 65W 快速充電器', '259', '配備多個充電接口，體積小巧，可為支援的手機、平板及其他電子裝置充電，人人都用得着。',
      'https://logon.citysuper.com.hk/zh/products/thecoopidea-gan-block-65w-2c1a-pdqc-gan-charger-301536544', 'https://logon.citysuper.com.hk/cdn/shop/products/301536544_1.jpg?v=1697539429&width=713'),
 gift('LOG-ON DOSHISHA 大猩猩肩頸按摩器', '498', '把大猩猩造型融入按摩用品，實用之餘又帶點搞笑，拆禮物時一定引起全場笑聲。',
      'https://logon.citysuper.com.hk/zh/products/doshisha-gorilla-shoulder-neck-massager-grey-301624242', 'https://logon.citysuper.com.hk/cdn/shop/files/301624242.jpg?v=1781428634&width=713'),
]
DONKI = [
 gift('Furu Furu 日本蘋果汁 1000ml', '58', '預算不多又想送得體面，一支日本蘋果汁是穩陣之選，為同事忙碌的日子加點甜。', None, 'https://images.unsplash.com/photo-1628602041346-25218c541397?fm=jpg&q=70&w=800&auto=format&fit=crop', alt='日本蘋果汁示意圖', stock=True),
 gift('Donki 日本麵食禮物包', '165.7', '把日本旅行的滋味組成一份禮物包，讓對方在家也可以享受日本風味：', None, 'https://images.unsplash.com/photo-1761579339698-76489ea1bce8?fm=jpg&q=70&w=800&auto=format&fit=crop', alt='日本杯麵示意圖', stock=True,
      sub=['一蘭豚骨碗麵 138g HK$51.9', '日清元祖雞汁即食麵 500g HK$23.9', '花山清湯味特闊烏冬 480g HK$89.9']),
 gift('Nikka Frontier 邊疆威士忌 500ml', '289.9', '以北海道余市蒸餾所的泥煤麥芽原酒為核心，麥芽香氣濃郁，帶煙燻風味。只適合送給已確認是成年人及喜歡喝酒的朋友。', None, 'https://images.unsplash.com/photo-1665610969769-b334e8bed838?fm=jpg&q=70&w=800&auto=format&fit=crop', alt='威士忌示意圖', stock=True),
 gift('Donki 日式零食福袋（自選組合）', '373.8', '自選九至十款日本零食組成福袋，拆禮物時最有分享樂趣。可參考以下組合：', None, 'https://images.unsplash.com/photo-1507087580589-28522ba035a9?fm=jpg&q=70&w=800&auto=format&fit=crop', alt='日本零食示意圖', stock=True,
      sub=['森永 Bake 迷你芝士曲奇、伊藤製菓雲呢拿夾心曲奇', '百邦富士山帆船餅（宇治抹茶味）、久保田抹茶紅豆麻糬', '大甘栗、扇屋芝士條、七種混合米餅', 'Daiko 瀨戶內檸檬蓮藕片、Kakuya 柚子乾、固力果 Pocky 極細朱古力']),
]
G = lambda L: '<div class="gifts">' + ''.join(L) + '</div>'

FAQ = [
 ('公司交換禮物 HK$200 買甚麼好？', '如果不知道會送給哪位同事，可考慮手提風扇、食物盒、益智玩具或其他容易使用的生活用品，例如 MUJI USB-C 手提風扇（HK$128）或 LOG-ON 菲林相機（HK$196）。盡量避免涉及尺碼或個人穿搭喜好的物品。'),
 ('交換禮物最想收到甚麼？', '最受歡迎的交換禮物通常是人人用得着、又不佔太多空間的實用小物，例如充電器、手提風扇、暖氈及日本零食。中性顏色及設計最穩陣，不論男女抽中都容易使用。'),
 ('抽籤式交換禮物和 Secret Santa 有甚麼不同？', '抽籤式交換禮物通常在派對當日才決定誰收到哪份禮物，送禮者事前不知道收禮對象；Secret Santa 則會預先分配對象，讓參加者按對方喜好選禮物。具體玩法以主辦人的規則為準。'),
 ('交換禮物可以送搞笑禮物嗎？', '可以。有趣的益智玩具或造型特別的生活用品，例如大猩猩肩頸按摩器，往往令派對氣氛更熱鬧。不過公司交換禮物最好避免過分私人或可能冒犯他人的玩笑，選擇有趣又實用的產品更穩妥。'),
 ('交換禮物預算需要包括包裝嗎？', '視乎主辦人的規定。購買前先確認預算只計算商品價錢，還是包括包裝費用。即使預算有限，簡單的禮物袋、包裝紙或聖誕卡已經可以令禮物更完整。'),
 ('公司聖誕派對除了交換禮物，食物怎樣安排？', '可按人數預訂聖誕到會套餐，送到辦公室或派對場地，主辦同事就可以專心安排交換禮物及遊戲。Kitchen AO 聖誕到會套餐 5 至 100 人以上都有選擇，12 月 12 日至 27 日熱食保溫送到。'),
]
FAQ_H = faq_html(FAQ).replace('12 月 12 日至 27 日熱食保溫送到。</div>', f'12 月 12 日至 27 日熱食保溫送到，詳情可參考<a href="{U}/catering/christmas/" {IN}>聖誕到會套餐</a>。</div>')

BODY = f'''<div class="aoq">
<p class="lead">年末聖誕派對一場接一場，公司派對也好，朋友聚會也好，總少不了<strong>交換禮物</strong>環節。禮物最後落在誰手上，事前往往不知道，所以實用、男女皆宜是首要考慮；想炒熱氣氛，亦可以加一點搞笑元素。</p>
<p>Kitchen AO 小編今次鎖定香港人最熟悉的 MUJI 無印良品、IKEA、LOG-ON 及 DON DON DONKI，精選 16 款 HK$100 以下至 HK$500 的<strong>聖誕交換禮物推薦</strong>，由日系生活小物、北歐家品、創意科技產品到日本零食都有，附預算速查表及避雷清單。</p>
{budget_tags([('HK$100 以下',['IKEA LED 裝飾燈 $49.9','Donki 日本蘋果汁 $58','MUJI 擴香石 $65','LOG-ON 益智扭計骰 $85']),('HK$100–200',['MUJI 手提風扇 $128','IKEA 食物盒 $149.9','Donki 日本麵食禮物包 $165.7','LOG-ON 菲林相機 $196']),('HK$200–300',['MUJI LED 鏡 $228','IKEA 暖氈 $249.9','LOG-ON 65W 充電器 $259','Donki 威士忌 $289.9']),('HK$300–500',['MUJI 通勤禮物包 $323','Donki 零食福袋 $373.8','IKEA 藍牙喇叭 $399.9','LOG-ON 大猩猩按摩器 $498'])])}
<p class="note gnote">價錢為各商戶網站參考價，資料於 2026 年 12 月核對，實際售價、優惠及存貨以商戶公布為準。</p>

{rnav([('muji','MUJI',4),('ikea','IKEA',4),('logon','LOG-ON',4),('donki','DON DON DONKI',4),('avoid','伏禮物',0)],'按商戶快速跳到')}
{eb("GIFT RULES · 選禮原則")}
<h2 id="tips">交換禮物最想收到甚麼？選禮 3 個原則</h2>
<p>交換禮物多數以抽籤或遊戲形式隨機送出，沒有指定對象，最容易令人煩惱。以下三個原則可以幫你避開大部分問題：</p>
{tiles([('no','避免個人化禮物','不知道誰會抽中，鞋、衣服、戒指等需要尺碼的物品最好避免。',False),('ok','選擇中性設計','黑、白、灰或木色等中性設計，不論男女抽中都容易配合自己的風格。',False),('up','公司派對以實用為先','收禮的可能是其他部門同事，甚至是上司。不肯定對方接受程度，就先選實用禮物。',False)])}
<p>如果派對玩的是 Secret Santa 這類有指定對象的交換禮物，或者想送禮物給伴侶、家人及好友，可以參考我們的<a href="{U}/blog/christmas-gift-ideas-hong-kong/" {IN}>聖誕禮物推薦</a>。</p>

{eb("SHOP 01 · MUJI")}
<h2 id="muji">MUJI 無印良品聖誕禮物：日系簡約，實用藏心思</h2>
<p>MUJI 走高質感、男女通用的生活路線。即使不清楚收禮者的喜好，簡約設計加上實用度，往往是最穩陣的聖誕交換禮物。</p>
{G(MUJI)}

{eb("SHOP 02 · IKEA")}
<h2 id="ikea">IKEA 交換禮物：北歐風家居好物</h2>
<p>IKEA 的家居用品價錢親民、設計百搭，適合想送「生活感」禮物，又不想太花心思揣摩對方喜好的你。</p>
{G(IKEA)}
{xcta('交換禮物準備好，派對美食也要安排妥當。Kitchen AO 聖誕到會套餐由 5 至 100 人以上都有，熱食保溫送到派對場地，主人家可以專心玩交換禮物。', '/catering/christmas/', '查看聖誕派對到會套餐', '2026/11/2026-XMAS-IG-10-600x750.jpg')}

{eb("SHOP 03 · LOG-ON")}
<h2 id="logon">LOG-ON 聖誕禮物：潮流小物兼搞笑驚喜</h2>
<p>LOG-ON 有不少設計有趣的生活百貨及科技小物，想送得實用又帶點驚喜，可以從這裡入手。</p>
{G(LOGON)}

{eb("SHOP 04 · DON DON DONKI")}
<h2 id="donki">DON DON DONKI 聖誕禮物：日本零食及美酒</h2>
<p>預算有限又想送得開心，食物禮物最穩陣，人人都用得着。以下產品於 DON DON DONKI 門市有售，價錢及款式以門市為準。</p>
{G(DONKI)}

{eb("COMPARE · 四大商戶比較")}
<h2 id="rank">交換禮物排行榜：MUJI、IKEA、LOG-ON、Donki 怎樣選？</h2>
<p>四間商戶各有特色。時間不多的話，可以按派對性質及預算直接選擇：</p>
<div class="tw"><table><thead><tr><th>商戶</th><th>送禮方向</th><th>預算</th><th>最適合</th></tr></thead><tbody>
<tr><td>MUJI</td><td>簡約日系生活小物</td><td>HK$65–323</td><td>公司派對、不知道誰會抽中</td></tr>
<tr><td>IKEA</td><td>家居用品</td><td>HK$49.9–399.9</td><td>朋友聚會、剛搬屋的朋友</td></tr>
<tr><td>LOG-ON</td><td>益智玩具、電子產品、搞笑小物</td><td>HK$85–498</td><td>想製造驚喜及笑聲</td></tr>
<tr><td>Donki</td><td>日本零食、麵食、美酒</td><td>HK$58–373.8</td><td>預算有限、人人用得着</td></tr>
</tbody></table></div>

{eb("AVOID · 避雷清單")}
<h2 id="avoid">交換禮物最不想收到甚麼？3 類伏禮物</h2>
<p>網上每年都有人討論收到「聖誕廢物」：收了沒用、放着又佔位的禮物。以下三類最容易變成伏禮物，選購時要避開：</p>
{tiles([('no','杯及馬克杯','大多數人家中已經有很多，缺乏驚喜，亦難以處理。',False),('no','擺設、相框或拼圖','佔空間又不實用，除非確定對方有這方面的嗜好，否則很容易封塵。',False),('no','過分普通的日用品','例如一般紙巾或廉價沐浴露，缺乏節日氣氛，容易令人覺得沒有心思。',False)])}
<p>想追求搞笑及氣氛，可以到 DON DON DONKI 尋寶；需要穩陣實用，MUJI 是安全之選；想展現潮流品味，LOG-ON 選擇最多。</p>

{eb("PARTY · 聖誕派對")}
<h2 id="party">公司交換禮物以外：聖誕派對美食安排</h2>
<p>交換禮物是聖誕聚會的重頭戲，但想大家玩得盡興，食物同樣重要。無論是公司聖誕派對、朋友家中聚會，還是一班人相約交換禮物，預先安排好食物，就可以省下準備時間，專心享受拆禮物及遊戲的樂趣。</p>
<ul class="dl">
<li><b>公司聖誕派對：</b>人數較多，可預訂分享式到會套餐送到辦公室，詳情可參考<a href="{U}/corporate-catering-hk/" {IN}>香港公司到會</a>及<a href="{U}/blog/company-event-catering-guide/" {IN}>公司活動到會籌備指南</a>。</li>
<li><b>朋友及家庭聚會：</b>5 至 16 人可選<a href="{U}/product-category/christmas-party-catering-set/golden-roast-chicken/" {IN}>原隻黃油雞聖誕套餐</a>，主菜、小食及甜品已配好。</li>
<li><b>想自己準備小食：</b>可參考<a href="{U}/blog/christmas-food-hong-kong/" {IN}>聖誕小食及派對食物推介</a>。</li>
</ul>
<div class="cta"><a href="{U}/catering/christmas/" {IN}>查看聖誕到會套餐 ›</a><a class="o" href="{U}/corporate-catering-hk/" {IN}>公司聖誕派對到會</a></div>

{eb("FAQ · 常見問題")}
<h2 id="faq">聖誕交換禮物常見問題</h2>
{FAQ_H}
<p class="src">資料於 2026 年 12 月 13 日整理。產品價錢、優惠及存貨以各商戶最新公布為準。</p>
</div>
'''
TOC = [('pt', '第一部分', '選禮原則'), ('tips', '01', '交換禮物最想收到甚麼'),
       ('pt', '第二部分', '四大商戶推薦'), ('muji', '02', 'MUJI 無印良品'), ('ikea', '03', 'IKEA'), ('logon', '04', 'LOG-ON'), ('donki', '05', 'DON DON DONKI'),
       ('pt', '第三部分', '比較及避雷'), ('rank', '06', '交換禮物排行榜'), ('avoid', '07', '最不想收到的伏禮物'), ('party', '08', '聖誕派對美食安排'), ('faq', '09', '常見問題')]

import re as _r, html as _h
def _pick(sub):
    for c in (MUJI+IKEA+LOGON+DONKI):
        if sub in c:
            m=_r.search(r'<img src="([^"]+)"',c); return _h.unescape(m.group(1))
    raise SystemExit('no img '+sub)
PRODS=[(_pick(a),b,c) for a,b,c in [('LED 鏡', 'MUJI $228', 'LED 化妝鏡'), ('SKAFTSÄRV', 'IKEA $49.9', 'LED 裝飾燈'), ('菲林相機', 'LOG-ON $196', '菲林相機'), ('NATTBAD', 'IKEA $399.9', '藍牙喇叭'), ('大猩猩', 'LOG-ON $498', '大猩猩肩頸按摩器'), ('手提風扇', 'MUJI $128', '手提風扇')]]
# 4 個商戶 logo：取自各商戶香港官方網站頁頂（2026-12-13）；建議日後上載到 WordPress 媒體庫再換網址
LOGOS = [('MUJI 無印良品', 'https://img.shoplineapp.com/media/image_clips/625fe6e27948c2000fb0ecf1/original.png'),  # onlineshop.muji.com.hk 網站頁頂
         ('IKEA', 'https://www.ikea.com.hk/webroot/img/logos/IKEA_logo.svg'),  # ikea.com.hk
         ('LOG-ON', 'https://logon.citysuper.com.hk/cdn/shop/files/LOG-ON_logo.svg'),  # logon.citysuper.com.hk
         ('DON DON DONKI', 'https://www.dondondonki.com/hk/all_assets/img/common/img_logo01.png')]  # dondondonki.com/hk
KV = dict(html=gkv('CHRISTMAS GIFT EXCHANGE 2026', '聖誕交換禮物', '推薦清單', '16', '款 $100–500 實用之選', ['MUJI', 'IKEA', 'LOG-ON', 'Donki'], 'green', '2026 聖誕交換禮物推薦：16 款 $100 至 $500 實用之選', logos=LOGOS, products=PRODS))
OUT = os.path.join(HERE, 'christmas-gift-exchange-ideas-BLOG-WORDPRESS.html')
wrap(OUT, KV, TOC, BODY, FAQ, '2026-12-13', 6)
mockup(OUT, os.path.join(HERE, 'christmas-gift-exchange-ideas-mockup.html'), '聖誕交換禮物推薦 2026：$100 至 $500 實用之選，MUJI、IKEA、LOG-ON、Donki 送禮攻略')
