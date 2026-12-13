# B4｜聖誕交換禮物推薦（MUJI、IKEA、LOG-ON、Donki）→ WordPress HTML（B2 版型）
# 12-13：內容跟返 Google Doc（書面語），按 KW plan 微調標題；套用 B3 經驗（預算四色表、CTA 款式、KV 相片背景）
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from design import BGS, series, countdown, kv as gkv, rnav, eb, tiles, tabs

MUJI = [
 gift('MUJI 擴香石連碟（灰色）', '65', '這款灰色擴香石連碟走簡約日系路線，小巧不佔位，放在書桌或玄關也自然。收禮者可自行決定是否搭配精油，配上自己喜歡的香味。',
      'https://onlineshop.muji.com.hk/zh-hant/products/4550002868291', 'https://shoplineimg.com/6128bc12414291002e0cf03c/6afef70200b1aa0020e2c72a/800x.webp?source_format=jpg'),
 gift('MUJI USB-C 薄型大風量手提風扇', '128', '冬天送風扇好像有點反季，其實香港寒冷的日子並不長，轉眼又到濕熱季節。這款薄型手提風扇設計簡潔，放進手袋或背囊不太佔位，外出通勤都可使用。',
      'https://onlineshop.muji.com.hk/zh-hant/products/usb-c-handheld-fan-thin-type', 'https://shoplineimg.com/6128bc12414291002e0cf03c/6afea01ad96b070f670bd7b4/800x.webp?source_format=jpg'),
 gift('MUJI 無線 LED 鏡（附 5 倍放大鏡）', '228', '工作再令人崩潰，每天都要保持精神奕奕！簡潔外觀配上照明與五倍放大鏡，整理儀容、配戴隱形眼鏡或檢查妝容時都派得上用場。',
      'https://onlineshop.muji.com.hk/zh-hant/products/4548076017530', 'https://shoplineimg.com/6128bc12414291002e0cf03c/6afea6ada4e5b640312482e8/800x.webp?source_format=jpg'),
 gift('MUJI 自選通勤禮物包', '329', '一份由公幹到旅行都用得着的組合！以舒適頸枕、衣物壓縮收納袋、S 形掛鈎及吊掛小物袋為主題，簡約中見心思：',
      'https://onlineshop.muji.com.hk/products/4550584437595', 'https://shoplineimg.com/6128bc12414291002e0cf03c/6afed37499354b6c27963734/800x.webp?source_format=jpg',
      sub=['舒適貼頸枕（灰色）HK$128', '再生聚酯存衣袋壓縮型 HK$128', 'S 形掛鈎（淺灰色）HK$25', '吊掛小物袋 HK$48']),
]
IKEA = [
 gift('IKEA SKAFTSÄRV LED 裝飾燈', '49.9', '想為朋友的生活帶點光芒，這款 LED 裝飾燈值得留意。可呈現不同動態燈效，燈光色彩及亮度會隨音樂節奏變化，放在電腦枱、遊戲角落或派對場地，輕鬆營造氣氛。',
      'https://www.ikea.com.hk/zh/products/luminaires/table-lamps/skaftsarv-art-20612829', 'https://www.ikea.com.hk/dairyfarm/hk/images/887/1488793_PE1003518_S4.webp'),
 gift('IKEA KORALLVIPPA 透明連蓋食物盒（6 件套裝）', '149.9', '工作枱再亂，廚櫃也要井井有條！六件裝透明食物盒設計簡潔，配合任何家居風格，方便收納乾貨、零食或廚房食材。',
      'https://www.ikea.com.hk/zh/products/storing-and-washing/food-containers/korallvippa-art-70599415', 'https://www.ikea.com.hk/dairyfarm/hk/images/838/1383821_PE962684_S4.webp'),
 gift('IKEA HUMLEMOTT 輕便暖氈（藍灰色）', '249.9', '工作未必時刻帶來溫暖，至少這張暖氈可以。讓朋友被 130 x 170 厘米的暖意包圍，放在家中梳化、床尾或公司座位都容易配搭。',
      'https://www.ikea.com.hk/zh/products/cushions-and-accessories/throws/humlemott-art-60549548', 'https://www.ikea.com.hk/dairyfarm/hk/images/469/1146916_PE883170_S4.webp'),
 gift('IKEA NATTBAD 藍牙喇叭（黑色）', '399.9', '生活中有太多不想聽見的雜音，送上這款黑色藍牙喇叭，讓朋友聆聽自己想聽的聲音，在家播放音樂、Podcast 或聚會時都用得上。',
      'https://www.ikea.com.hk/zh/products/electronics-and-accessories/sound---sound-accessories/nattbad-art-20601604', 'https://www.ikea.com.hk/dairyfarm/hk/images/801/1380136_PE961631_S4.webp'),
]
LOGON = [
 gift('LOG-ON MEFFERT\'S Mini Molecube 益智玩具', '85', '立體扭計骰版的數獨遊戲，要把六個面各自復原成九種不重複的顏色，造型有點搞笑。解不開老闆的指示？不如先解開這個扭計骰，至少它有具體的答案。',
      'https://logon.citysuper.com.hk/zh/products/mefferts-mini-mefferts-molecube-301540826', 'https://logon.citysuper.com.hk/cdn/shop/files/Mini_Molecube_Bubbles_HR.jpg?v=1697543195&width=713'),
 gift('LOG-ON RETO Retocolor Bling-Bling 400 菲林相機', '196', '近年菲林相機大行其道，大家都喜歡菲林相的朦朧感及沖曬出來的驚喜。帶有復古潮流氣息，比起只能放在桌上的擺設，相機更像一份等待開啟的冒險旅程。',
      'https://logon.citysuper.com.hk/zh/products/reto-retocolor-bling-bling-400-35mm-camera-301557955', 'https://logon.citysuper.com.hk/cdn/shop/files/301557955_20250822_6_0002_02.jpg?v=1756110703&width=713'),
 gift('LOG-ON THECOOPIDEA Gan Block 65W 2C1A PD+QC 快速充電器', '259', '有時候，大家擔心手機沒電多過自己沒電。這款 65W GaN 充電器配備多個充電接口，體積小巧，方便為手機、平板及其他電子裝置充電。',
      'https://logon.citysuper.com.hk/zh/products/thecoopidea-gan-block-65w-2c1a-pdqc-gan-charger-301536544', 'https://logon.citysuper.com.hk/cdn/shop/products/301536544_1.jpg?v=1697539429&width=713'),
 gift('LOG-ON DOSHISHA 大猩猩肩頸按摩器', '498', '請一隻大猩猩給朋友或同事按摩？DOSHISHA 將有趣的動物造型融入按摩用品，實用之餘又帶點搞笑，讓收禮者在家享受舒適的按摩體驗。',
      'https://logon.citysuper.com.hk/zh/products/doshisha-gorilla-shoulder-neck-massager-grey-301624242', 'https://logon.citysuper.com.hk/cdn/shop/files/301624242.jpg?v=1781428634&width=713'),
]
DONKI = [
 gift('Furu Furu 日本蘋果汁 1000ml', '58', '工作有時帶點苦澀，不如送同事一支 Donki 有售的 Furu Furu 日本蘋果汁，在忙碌的日子加點甜、打打氣。',
      None, 'https://images.unsplash.com/photo-1628602041346-25218c541397?fm=jpg&q=70&w=800&auto=format&fit=crop', alt='日本蘋果汁示意圖', stock=True),
 gift('Donki 日本麵食禮物包', '165.7', '把日本旅行的滋味送給朋友？從 Donki 挑選人氣碗麵、即食麵及特闊烏冬，組合成一份禮物包，讓對方在家也能享受日本風味：',
      None, 'https://images.unsplash.com/photo-1761579339698-76489ea1bce8?fm=jpg&q=70&w=800&auto=format&fit=crop', alt='日本杯麵示意圖', stock=True,
      sub=['一蘭豚骨碗麵 138g HK$51.9', '日清元祖雞汁即食麵 500g HK$23.9', '花山清湯味特闊烏冬 480g HK$89.9']),
 gift('Nikka Frontier 邊疆威士忌 500ml', '289.9', '知道同事或朋友愛酒，不如為禮物增添日式品味。以北海道余市蒸餾所的泥煤麥芽原酒為核心，麥芽香氣濃郁，帶鮮明煙燻風味，讓對方閒時淺斟低酌。只適合送給成年人。',
      None, 'https://images.unsplash.com/photo-1665610969769-b334e8bed838?fm=jpg&q=70&w=800&auto=format&fit=crop', alt='威士忌示意圖', stock=True),
 gift('Donki 必買日式豪華零食福袋（自選組合）', '353.9', '想給收禮者一個驚喜，不如自己打造一份日式零食福袋！從 Donki 精選曲奇、朱古力、甘栗、米餅及柚子乾等零食，拆禮物時自然充滿分享樂趣。可參考以下組合：',
      None, 'https://images.unsplash.com/photo-1507087580589-28522ba035a9?fm=jpg&q=70&w=800&auto=format&fit=crop', alt='日本零食示意圖', stock=True,
      sub=['森永 Bake 迷你芝士曲奇、伊藤製菓雲呢拿夾心曲奇', '百邦富士山帆船餅（宇治抹茶味）、久保田抹茶紅豆麻糬', '大甘栗、扇屋芝士條、七種混合米餅', 'Daiko 瀨戶內檸檬蓮藕片、Kakuya 柚子乾、固力果 Pocky 極細朱古力']),
]
G = lambda L: '<div class="gifts">' + ''.join(L) + '</div>'
g4 = lambda *a, **k: gift(*a, h='h4', **k)
MNS_DECO = [
 g4('M&S 聖誕老人聖誕掛飾', '79', '經典聖誕老人造型，掛在聖誕樹或門把上即添節日氣氛，是 $100 以下的交換禮物之選。', 'https://www.marksandspencer.hk/zh/fashion/products/santa-christmas-hanging-decoration/61229171', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/353d29fc-8aad-4fcd-8f43-53bade803b00'),
 g4('M&S 絨毛趣味狐狸裝飾品', '99', '毛絨狐狸造型可愛討好，每年聖誕都可以拿出來佈置，年年用得着。', 'https://www.marksandspencer.hk/zh/fashion/products/felt-novelty-fox-decoration/61229170', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/367f8bc3-c040-4e84-8c09-91b1a7c854f8'),
 g4('M&S 節日臘腸狗聖誕掛飾', '79', '愛狗之人一定喜歡，臘腸狗造型掛飾為聖誕樹添點趣味。', 'https://www.marksandspencer.hk/zh/fashion/products/festive-dachshund-christmas-hanging-decoration/61229201', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/923e3f6f-c246-45b0-a5ce-bec1933deed4'),
 g4('M&S 點亮紐約市雪景球', '329', '雪景球內是紐約市景，附燈光效果，搖一搖就下起雪，最有聖誕氛圍。', 'https://www.marksandspencer.hk/zh/fashion/products/light-up-new-york-city-snow-globe/61229220', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/63fd98fe-fd5b-4047-b41a-e6965ed5e3fc'),
 g4('M&S 木條樹聖誕倒數日曆', '129', '木製聖誕樹造型倒數日曆，每年十二月都可以重用，一家人一起倒數聖誕。', 'https://www.marksandspencer.hk/zh/fashion/products/wooden-stripe-tree-advent-calendar/61229219', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/a8dd7e04-1e82-4aad-b768-64e35bfa6c0b'),
]
MNS_WINE = [
 g4('M&S Red Mulled Wine 聖誕熱紅酒 75cl', '99', '德國出產的聖誕熱紅酒，注入溫暖香料，果香濃郁。輕輕加熱後配一片橙享用，派對上一開瓶就有節日氣氛。2 件 $149，酒精度 11%，只適合送給成年人。', 'https://www.marksandspencer.hk/zh/food/products/red-mulled-wine/20062952', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/5f459fb2-d9af-4454-bf1f-505220303786'),
]
MNS_KIDS = [
 g4('M&S 嬰兒全套針織聖誕老人服連帽子（0–12 個月）', '299', '針織聖誕老人服連帽子，BB 一穿上就是聖誕派對全場焦點，適合送給剛當上爸媽的朋友。', 'https://www.marksandspencer.hk/zh/fashion/products/all-in-one-cable-knit-santa-outfit-with-hat-0-12-mths-/T926020X', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/1133e1dd-1222-44d5-9852-1a9b5571db62'),
 g4('M&S 針織費爾島花紋毛衣（6–16 歲）', '249', '經典費爾島花紋，冬天保暖又有節日感，大小朋友都穿得好看。', 'https://www.marksandspencer.hk/zh/fashion/products/knitted-fairisle-jumper-6-16-yrs-/T873781N', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/50830479-8820-4f19-91f6-9f6804956896'),
 g4('M&S 聖誕節馴鹿針織毛衣（2–8 歲）', '249', '馴鹿圖案針織毛衣，小朋友穿去聖誕派對影相最合適。', 'https://www.marksandspencer.hk/zh/fashion/products/christmas-reindeer-knitted-jumper-2-8-yrs-/T881519N', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/41284929-0fb5-467a-8176-7fb8d04d7f8f'),
 g4('M&S 棉質混紡《辛普森家庭™》聖誕節衛衣（6–16 歲）', '299', '卡通人物聖誕衛衣，棉質混紡穿着舒適，適合喜歡潮流圖案的大朋友。', 'https://www.marksandspencer.hk/zh/fashion/products/cotton-rich-the-simpsons-christmas-sweatshirt-6-16-yrs-/T873771C', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/8f4f517f-f110-496f-8a0e-531e9fdaeb53'),
]
MNS_HER = [
 g4('M&S 迷你護手霜禮盒系列', '179', '多款香味迷你護手霜，放在手袋或辦公桌隨時滋潤雙手，最穩陣的女生交換禮物。', 'https://www.marksandspencer.hk/zh/fashion/products/mini-hand-cream-gift-collection/61219593', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/f2b110b5-a9af-4997-87ff-34bbe00705e0'),
 g4('M&S 檸檬草、丁香及肉桂洗手液及潤手乳套裝', '129', '溫暖辛香調洗手液及潤手乳，放在家中洗手間也帶點節日氣氛。', 'https://www.marksandspencer.hk/zh/fashion/products/mandarin-clove-cinnamon-hand-wash-lotion-set/60756575', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/3cd6c023-10cc-4743-a1a8-25f99e2ad6b3'),
 g4('M&S 溫暖護手洗手液及潤手乳禮品套裝', '179', '禮盒包裝，送禮體面，冬天乾燥時最實用。', 'https://www.marksandspencer.hk/zh/fashion/products/warmth-hand-wash-and-lotion-gift-duo/61219583', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/c8074cf7-0721-462c-9f8a-6ceb9a9e8d91'),
 g4('M&S 2 雙裝保暖花紋圓領襪', '159', '保暖花紋襪，冬天在家或上班都用得着。', 'https://www.marksandspencer.hk/zh/fashion/products/2pk-thermal-fairisle-crew-socks/T609864H', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/bb7674b0-c43b-4c03-b7a4-6f29b212f6ec'),
 g4('M&S 針織手套', '119', '柔軟針織手套，冬天外出保暖，簡約設計百搭。', 'https://www.marksandspencer.hk/zh/fashion/products/knitted-long-gloves/T017405G', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/8a5ffa1f-9b75-409c-ac7f-aea42b04ed14'),
]
MNS_HIM = [
 g4('M&S Thermowarmth 保暖紋理毛帽', '199', '採用 Thermowarmth 保暖技術，紋理設計低調實用，冬天出門必備。', 'https://www.marksandspencer.hk/zh/fashion/products/textured-beanie-hat-with-thermowarmth/T092119M', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/3a37ddda-91e1-4046-a2a9-d47937be063b'),
 g4('M&S Borg 絨毛內裡拖鞋（Freshfeet™）', '229', '絨毛內裡溫暖舒適，配 Freshfeet™ 技術，在家穿着更清爽。', 'https://www.marksandspencer.hk/zh/fashion/products/borg-fleece-lined-mule-slippers-with-freshfeet-/T038825S', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/eb7da3dc-f32c-45fb-acb1-05d53796157e'),
 g4('M&S 5 對裝 Cool & Fresh™ 棉質滑雪襪（盒裝）', '229', '盒裝 5 對滑雪襪，送禮體面，滑雪旅行或冬天日常都穿得着。', 'https://www.marksandspencer.hk/zh/fashion/products/5-pack-cool-fresh-cotton-rich-boxed-ski-socks/T105665', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/8881ae24-9176-443d-9801-8a37fff9b700'),
 g4('M&S Thermowarmth 皮革手套', '299', '皮革外層配 Thermowarmth 保暖技術，成熟男士冬天出門的實用之選。', 'https://www.marksandspencer.hk/zh/fashion/products/leather-gloves-with-thermowarmth-/T092300', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/10c9ad1f-dd78-488b-81fb-370c31bbc3e8'),
]

FAQ = [
 ('公司交換禮物 HK$200 買甚麼好？', '$200 交換禮物預算不算多，如果不知道會送給哪位同事，可以考慮便攜風扇、食物盒、益智玩具或其他容易使用的生活用品，例如 MUJI USB-C 手提風扇（HK$128）或 LOG-ON 菲林相機（HK$196）。選擇時，盡量避免涉及個人尺碼或個人穿搭喜好的物品。'),
 ('抽籤式交換禮物和 Secret Santa 有甚麼不同？', '一般抽籤式交換禮物，通常在派對當日才決定誰收到哪份禮物，因此送禮者事前不知道收禮對象。Secret Santa 則通常提前分配指定對象，讓參加者有機會按照對方喜好選擇禮物。具體玩法仍以主辦方規則為準。'),
 ('交換禮物可以送搞笑禮物嗎？', '當然可以！有趣的益智玩具或創意生活用品，例如大猩猩肩頸按摩器，往往能讓派對氣氛更熱鬧。不過如果是一般公司交換禮物，最好避免過分私人化或可能冒犯他人的玩笑，選擇有趣又有實際用途的產品會更加穩妥。'),
 ('交換禮物預算需要包括包裝嗎？', '主要取決於主辦方的規定。購買前最好先確認預算是只計算商品價格，還是包括包裝費用。即使預算有限，也可以使用簡潔的禮物袋、包裝紙或聖誕卡，讓整份禮物更完整。'),
 ('學生交換禮物 $100 以下送甚麼？', '學生預算有限，$100 以下也可以送得有心思，例如 IKEA LED 裝飾燈（HK$49.9）、Donki 日本蘋果汁（HK$58）、MUJI 擴香石連碟（HK$65）或 LOG-ON 益智扭計骰（HK$85），實用又男女適用。'),
 ('同事聖誕交換禮物有甚麼要注意？', '先確認公司規定的預算及收受禮物政策，再選中性、實用、不涉及個人尺碼的禮物。搞笑禮物要拿捏分寸，避免令上司或其他部門同事尷尬；食物禮物則要留意保質期及致敏成分。'),
 ('公司聖誕抽獎禮物送甚麼？', '公司聖誕抽獎禮物可以分大獎及安慰獎：大獎可考慮 M&S 聖誕禮籃或 IKEA 藍牙喇叭，安慰獎則可選 MUJI 手提風扇、LOG-ON 菲林相機等 $100 至 $300 的實用小物。禮物最好男女適用，避免需要尺碼的衣物。'),
 ('交換禮物最想收到甚麼？', '最受歡迎的交換禮物通常是人人用得着、又不佔太多空間的實用小物，例如充電器、手提風扇、暖氈及日本零食。中性顏色及設計最穩陣，不論男女抽中都容易使用。'),
 ('公司聖誕派對除了交換禮物，食物怎樣安排？', '可按人數預訂聖誕到會套餐，送到辦公室或派對場地，主辦同事就可以專心安排交換禮物及遊戲。Kitchen AO 聖誕到會套餐 5 至 100 人以上都有選擇。'),
]

XL = '/catering/christmas/'
IMG = '2026/11/2026-XMAS-IG-10-600x750.jpg'
BODY = f'''<div class="aoq">
<p class="lead">年末聖誕節，你可能已約定參加好幾場派對。不論是公司派對或與朋友狂歡，不同場合都要做同一件事：<strong>交換禮物</strong>。究竟送甚麼聖誕禮物才好？如果未肯定誰會收到你的禮物，選購時一般以實用為主，亦可按主題加入搞笑元素，推高拆禮物時的氣氛！</p>
<p>Kitchen AO 的派對到會團隊，今次幫大家鎖定香港人熟悉的 MUJI 無印良品、IKEA、LOG-ON、DON DON DONKI 及 M&S，精選以下 35 款 $100 以下至 $500 的<strong>聖誕交換禮物推薦</strong>，由日系生活小物、創意科技產品、北歐設計家品到英式聖誕裝飾都有，推薦實用兼趣味並重的聖誕禮物，為每個派對製造快樂難忘的回憶。</p>
<!--MTOC-->
{eb("BY BUDGET · 按預算")}
<h2 id="budget">聖誕交換禮物推介：$100、$200、$300、$500 最實用的交換禮物</h2>
<p>公司或朋友派對多數會定好交換禮物預算。你可以先從下表找出合適的價位，再到各商戶段落看詳細介紹。</p>
<div class="tw btab"><table><thead><tr><th>預算</th><th>精選交換禮物</th></tr></thead><tbody>
<tr class="r1"><td>HK$100 以下</td><td>IKEA LED 裝飾燈 $49.9、Donki 日本蘋果汁 $58、MUJI 擴香石 $65、LOG-ON 益智扭計骰 $85、M&S 聖誕掛飾 $79、M&S 聖誕熱紅酒 $99</td></tr>
<tr class="r2"><td>HK$100–200</td><td>MUJI 手提風扇 $128、IKEA 食物盒 $149.9、Donki 日本麵食禮物包 $165.7、LOG-ON 菲林相機 $196、M&S 迷你護手霜禮盒 $179</td></tr>
<tr class="r3"><td>HK$200–300</td><td>MUJI LED 鏡 $228、IKEA 暖氈 $249.9、LOG-ON 65W 充電器 $259、Donki 威士忌 $289.9、M&S 絨毛內裡拖鞋 $229</td></tr>
<tr class="r4"><td>HK$300–500</td><td>MUJI 通勤禮物包 $329、Donki 零食福袋 $353.9、IKEA 藍牙喇叭 $399.9、LOG-ON 大猩猩按摩器 $498、M&S 紐約雪景球 $329</td></tr>
</tbody></table></div>
<p class="note gnote">註：本文價格僅供參考，實際售價、優惠及庫存以商戶公布為準。</p>

{eb("GIFT RULES · 選禮原則")}
<h2 id="tips">交換禮物最想收到甚麼？男女適用的聖誕節交換禮物</h2>
<p>一般情況下，交換禮物都是以遊戲或抽籤形式隨機送出。這可以很刺激，也可以很煩惱，因為沒有特定對象，究竟準備甚麼禮物才好？以下提供三大貼士：</p>
{tiles([('no','避免個人化禮物','因為未知收禮對象，鞋、衣服或戒指等需要特定尺寸的物品最好避免，以免抽中者無法使用。',False),('ok','選擇中性實用設計','顏色與款式盡量選黑、白、灰或木質調等中性設計，確保不論男女抽到都能融入自己的風格。',False),('up','穩陣優先','公司派對的交換禮物，收到的可能是另一部門的同事，甚至是你的上司。不確定對方接受程度，就先放下搞笑創意，優先考慮穩陣實用的禮物。',False)])}
<p>如果你要參加的派對玩的是 Secret Santa 這類已有特定對象的交換禮物，甚至想送禮物給伴侶、好朋友或家人，可以看我們另一篇<a href="{U}/blog/christmas-gift-ideas-hong-kong/" {IN}>聖誕禮物推薦</a>。</p>

<!--TABS-START-->
{eb("SHOP 01 · MUJI")}
<h2 id="muji">MUJI 無印良品聖誕禮物：日系風格，實用禮物藏心思</h2>
<p>MUJI 定位為高質感、男女通用的實用生活品牌。即使你不清楚收禮者的喜好，MUJI 的極簡設計與實用度，往往是大路的聖誕交換禮物之選。</p>
{G(MUJI)}
<p class="note">MUJI 自選通勤禮物包參考組合（可按預算增減）：</p>
<div class="tw"><table><thead><tr><th>產品</th><th>參考價</th></tr></thead><tbody>
<tr><td><a href="https://onlineshop.muji.com.hk/products/4550584437595" {EX}>舒適貼頸枕（灰色）</a></td><td>HK$128</td></tr>
<tr><td><a href="https://onlineshop.muji.com.hk/products/4548076417972" {EX}>再生聚酯存衣袋（壓縮型）</a></td><td>HK$128</td></tr>
<tr><td><a href="https://onlineshop.muji.com.hk/products/4550002547448" {EX}>S 形掛鈎（淺灰色）</a></td><td>HK$25</td></tr>
<tr><td><a href="https://onlineshop.muji.com.hk/zh-hant/products/4548076420927" {EX}>吊掛小物袋</a></td><td>HK$48</td></tr>
<tr><td><b>合計</b></td><td><b>HK$329</b></td></tr>
</tbody></table></div>
{xcta('準備好交換禮物，派對美食也不能馬虎！尋找更多派對驚喜，探索 Kitchen AO 聖誕到會套餐，讓你的聖誕派對氣氛升到最高點！', XL, '探索 Kitchen AO 聖誕到會套餐', IMG)}

{eb("SHOP 02 · IKEA")}
<h2 id="ikea">IKEA 交換禮物：北歐風及鄉村風的家居禮品</h2>
<p>IKEA 的家居用品價錢親民、設計百搭，適合想送「生活感」禮物，又不想太花心思揣摩對方喜好的你。</p>
{G(IKEA)}
{xcta('佈置好北歐風的溫馨派對，怎能少了豐盛的聖誕美食？Kitchen AO 聖誕到會為你準備多款歐陸風味美食，輕鬆搞定百人派對！', XL, '查看聖誕派對到會套餐', IMG)}

{eb("SHOP 03 · LOG-ON")}
<h2 id="logon">LOG-ON 聖誕禮物：潮流生活百貨兼具搞笑驚喜</h2>
<p>LOG-ON 有不少設計有趣的生活百貨及科技小物，想送得實用又帶點驚喜，可以從這裡入手。</p>
{G(LOGON)}
{xcta('追求生活質感，從送禮到聚餐都要保持純粹與美好。Kitchen AO 聖誕到會嚴選新鮮食材，打造溫馨盛宴，立即預訂你的專屬品味時刻。', XL, '預訂聖誕到會', IMG)}

{eb("SHOP 04 · DON DON DONKI")}
<h2 id="donki">DON DON DONKI 聖誕禮物：日式必買零食與美酒禮物</h2>
<p>預算有限又想送得開心，食物禮物最穩陣，人人都用得着。以下產品於 DON DON DONKI 門市有售，價錢及款式以商戶最新公布為準。</p>
{G(DONKI)}
<p class="note">Donki 日式豪華零食福袋參考組合（於 DON DON DONKI 門市自選）：</p>
<div class="tw"><table><thead><tr><th>零食</th><th>參考價</th></tr></thead><tbody>
<tr><td>百邦 富士山帆船餅（宇治抹茶味）14 件</td><td>HK$69.9</td></tr>
<tr><td>大甘栗 232g</td><td>HK$39.9</td></tr>
<tr><td>扇屋 芝士條 134g</td><td>HK$39.9</td></tr>
<tr><td>丸川製菓 香橙味樽裝香口珠 130g</td><td>HK$37.9</td></tr>
<tr><td>久保田製菓 抹茶紅豆麻糬 200g</td><td>HK$34.9</td></tr>
<tr><td>Daiko 瀨戶內檸檬蓮藕片 60g</td><td>HK$29.9</td></tr>
<tr><td>七種混合米餅 120g</td><td>HK$29.9</td></tr>
<tr><td>Kakuya Foods 柚子乾 70g</td><td>HK$23.9</td></tr>
<tr><td>森永 Bake 迷你幼滑芝士曲奇 38g</td><td>HK$19.9</td></tr>
<tr><td>伊藤製菓 雲呢拿夾心曲奇 132g</td><td>HK$14.9</td></tr>
<tr><td>固力果 Pocky 極細朱古力餅乾條（2 包）</td><td>HK$12.9</td></tr>
<tr><td><b>合計</b></td><td><b>HK$353.9</b></td></tr>
</tbody></table></div>
{xcta('佈置好溫馨派對，怎能少了豐盛的聖誕美食？Kitchen AO 聖誕到會為你準備多款美食，不論小型聚會或多人派對都能輕鬆搞定！', XL, '查看聖誕到會套餐', IMG)}

{eb("SHOP 05 · M&S")}
<h2 id="mns">M&S 聖誕禮物：英式聖誕裝飾、保暖衣物及護手禮盒</h2>
<p>M&S 每年都有齊全的聖誕禮品，由聖誕掛飾、倒數日曆、聖誕熱紅酒到護手霜禮盒及保暖手套都有，價錢由 $79 起，送禮體面又有節日感。衣物及鞋襪類涉及尺碼，較適合 Secret Santa 或已知收禮對象時選擇。</p>
<h3 class="grp" id="mns-deco">M&S 聖誕裝飾：買 3 件 7 折</h3>
<p>聖誕裝飾類現正推出買 3 件 7 折（優惠詳情以 M&S 官網公布為準），一次買齊幾件，分給不同派對做交換禮物最划算。</p>
{G(MNS_DECO)}
<h3 class="grp" id="mns-wine">M&S 聖誕美酒：熱紅酒 2 件 $149</h3>
{G(MNS_WINE)}
<h3 class="grp" id="mns-kids">M&S 兒童與嬰兒禮物：聖誕毛衣及衛衣</h3>
{G(MNS_KIDS)}
<h3 class="grp" id="mns-her">M&S 送給她的禮品：護手禮盒、保暖襪及手套</h3>
{G(MNS_HER)}
<h3 class="grp" id="mns-him">M&S 送給他的禮物：毛帽、拖鞋、滑雪襪及皮手套</h3>
{G(MNS_HIM)}
{xcta('禮物選好了，派對美食交給 Kitchen AO！聖誕到會套餐由 5 至 100 人以上都有，熱食保溫送到派對場地。', XL, '查看聖誕到會套餐', IMG)}
<!--TABS-END-->
{eb("COMPARE · 四大商戶比較")}
<h2 id="rank">交換禮物排行榜：MUJI、IKEA、LOG-ON、Donki、M&S 如何選擇？</h2>
<p>五間商戶各有特色。如果時間有限，可從預算及商戶產品風格找出你想要的禮物。</p>
<div class="tw"><table><thead><tr><th>商戶</th><th>推薦送禮方向</th><th>預算</th><th>最適合</th></tr></thead><tbody>
<tr><td>MUJI</td><td>簡約日系及個人生活小物</td><td>HK$65–329</td><td>公司派對、不知道誰會抽中</td></tr>
<tr><td>IKEA</td><td>家居用品</td><td>HK$49.9–399.9</td><td>朋友聚會、剛搬屋的朋友</td></tr>
<tr><td>LOG-ON</td><td>益智玩具、電子產品、隨身用品</td><td>HK$85–498</td><td>想製造驚喜及笑聲</td></tr>
<tr><td>Donki</td><td>日常補給、自選零食組合</td><td>HK$58–353.9</td><td>預算有限、人人用得着</td></tr>
<tr><td>M&S</td><td>聖誕裝飾、熱紅酒、保暖衣物、護手禮盒</td><td>HK$79–329</td><td>想送得有節日感、送禮體面</td></tr>
</tbody></table></div>
<h3 id="avoid">交換禮物最不想收到甚麼？三大伏禮物要留意</h3>
<p>當然，你絕對不想一番心意淪為全場公認的「伏」禮物。網上不時熱議的「聖誕廢物」，就是收了也用不着的禮物，包括以下物品，選購時要避開：</p>
{tiles([('no','杯子與馬克杯','絕對是「最不想收到」榜首，大多數人家裡已經有很多，缺乏驚喜感且難以處理。',False),('no','擺設型相框或拼圖','極度佔空間又不具日常實用性，除非確定對方有此嗜好，否則容易淪為封塵廢物。',False),('no','過於私人的清潔用品','如普通紙巾或過於廉價的沐浴露，不僅缺乏節日氣氛，更會讓人覺得送禮者沒有心思。',False)])}
<p>想聖誕交換禮物搞笑一點又不變「伏」？關鍵是有趣之餘也要用得着，例如大猩猩肩頸按摩器或扭計骰，拆開時有笑聲，帶回家也不會封塵。</p>
<p>準備交換禮物，最重要是了解派對的性質與預算。追求搞笑與氣氛，DON DON DONKI 是你的零食尋寶樂園；需要穩陣實用，MUJI 無印良品是安全之選；想展現潮流品味與驚喜，LOG-ON 則是最佳選擇。掌握這些商戶的定位與預算，今年的交換禮物派對，你一定能成為最受歡迎的送禮達人！</p>

{eb("PARTY GAMES · 派對遊戲")}
<h2 id="games">聖誕派對交換禮物玩法及遊戲：5 個 Party Game</h2>
<p>交換禮物不只是「你送我、我送你」，加點玩法，就是最受歡迎的聖誕遊戲。以下 5 個聖誕 party 遊戲適合公司聯歡會、朋友聚會及集體派對，大人小朋友都玩得：</p>
{tiles([('ticket','抽籤交換','每人帶一份禮物，抽號碼決定收哪一份，最簡單公平，適合人數多的公司聖誕派對。',False),('santa','Secret Santa','預先抽出要送禮的對象，派對當日才揭曉誰是你的聖誕老人，適合熟絡的同事及朋友。',False),('swap','搶禮物（White Elephant）','輪流選擇拆新禮物，或「搶」走別人已拆開的禮物，越搶越熱鬧，最考驗交換禮物的吸引力。',False),('dice','擲骰仔換禮物','圍圈擲骰，擲到指定點數就可以和別人交換手上的禮物，玩到最後一刻都有驚喜。',False),('music','音樂傳禮物','播聖誕歌傳禮物，音樂停下時拿着禮物的人就要表演或回答聖誕節問答，適合聖誕聯歡會。',False)])}
<p>遊戲進行時，正好是上熱食的時間。預先<a href="{U}/catering/christmas/" {IN}>預訂聖誕到會</a>，主人家就可以和大家一起玩，不用在廚房忙。</p>
{countdown(U, IN)}

{eb("PARTY · 聖誕派對")}
<h2 id="party">交換禮物準備好了，聖誕派對美食也安排好了嗎？</h2>
<p>交換禮物當然是聖誕聚會的重頭戲，但想讓大家玩得盡興，美食同樣不可或缺！</p>
<p>無論是公司聖誕派對、朋友家中聚會，還是一班人相約交換禮物，預先安排好食物，便可以省下準備時間，專心享受拆禮物和遊戲的樂趣。</p>
<ul class="dl">
<li><b>公司聖誕派對：</b>人數較多，可預訂分享式到會套餐送到辦公室，詳情可參考<a href="{U}/corporate-catering-hk/" {IN}>香港公司到會</a>及<a href="{U}/blog/company-event-catering-guide/" {IN}>公司活動到會籌備指南</a>。</li>
<li><b>朋友及家庭聚會：</b>5 至 16 人可選<a href="{U}/product-category/christmas-party-catering-set/golden-roast-chicken/" {IN}>原隻黃油雞聖誕套餐</a>，主菜、小食及甜品已配好。</li>
<li><b>想自己準備小食：</b>可參考<a href="{U}/blog/christmas-food-hong-kong/" {IN}>聖誕小食及派對食物推介</a>。</li>
</ul>
{xcta('Kitchen AO 提供適合不同人數及聚會場合的聖誕到會套餐。讓你輕鬆安排一場美食與歡笑兼備的聖誕派對。', XL, '查看 Kitchen AO 聖誕到會套餐', IMG)}

{eb("FAQ · 常見問題")}
<h2 id="faq">聖誕交換禮物常見問題</h2>
{faq_html(FAQ)}
{series("b4", U, IN)}
<p class="src">資料於 2026 年 12 月 13 日整理。產品價錢、優惠及存貨以各商戶最新公布為準。</p>
</div>
'''

_a=BODY.index('<!--TABS-START-->'); _b=BODY.index('<!--TABS-END-->')
_seg=BODY[_a+len('<!--TABS-START-->'):_b]
_keys=[('muji','MUJI 聖誕禮物','SHOP 01'),('ikea','IKEA 交換禮物','SHOP 02'),('logon','LOG-ON 聖誕禮物','SHOP 03'),('donki','Donki 聖誕禮物','SHOP 04'),('mns','M&S 聖誕禮物','SHOP 05')]
_pos=[_seg.rindex('<p class="eb2">',0,_seg.index(t+' · ')+1) for *_,t in _keys]+[len(_seg)]
_panels=[(k,l,19 if k=='mns' else 4,_seg[_pos[i]:_pos[i+1]]) for i,(k,l,_) in enumerate(_keys)]
BODY=BODY[:_a]+tabs(_panels)+'\n'+BODY[_b+len('<!--TABS-END-->'):]
TOC = [('budget', '01', '按預算速查'), ('tips', '02', '交換禮物最想收到甚麼'), ('muji', '03', 'MUJI 無印良品'), ('ikea', '04', 'IKEA'), ('logon', '05', 'LOG-ON'),
       ('donki', '06', 'DON DON DONKI'), ('mns', '07', 'M&S'), ('rank', '08', '五大商戶如何選擇'), ('games', '09', '交換禮物玩法及遊戲'), ('party', '10', '聖誕派對美食安排'), ('faq', '11', '常見問題')]

import re as _r, html as _h
def _pick(sub):
    for c in (MUJI+IKEA+LOGON+DONKI+MNS_DECO):
        if sub in c:
            m=_r.search(r'<img src="([^"]+)"',c); return _h.unescape(m.group(1))
    raise SystemExit('no img '+sub)
PRODS=[(_pick(a),b,c) for a,b,c in [('LED 鏡', 'MUJI $228', 'LED 化妝鏡'), ('SKAFTSÄRV', 'IKEA $49.9', 'LED 裝飾燈'), ('菲林相機', 'LOG-ON $196', '菲林相機'), ('NATTBAD', 'IKEA $399.9', '藍牙喇叭'), ('大猩猩', 'LOG-ON $498', '大猩猩肩頸按摩器'), ('雪景球', 'M&S $329', '紐約雪景球')]]
# 4 個商戶 logo：取自各商戶香港官方網站頁頂（2026-12-13）；建議日後上載到 WordPress 媒體庫再換網址
LOGOS = [('MUJI 無印良品', 'https://img.shoplineapp.com/media/image_clips/625fe6e27948c2000fb0ecf1/original.png'),  # onlineshop.muji.com.hk 網站頁頂
         ('IKEA', 'https://www.ikea.com.hk/webroot/img/logos/IKEA_logo.svg'),  # ikea.com.hk
         ('LOG-ON', 'https://logon.citysuper.com.hk/cdn/shop/files/LOG-ON_logo.svg'),  # logon.citysuper.com.hk
         ('DON DON DONKI', 'https://www.dondondonki.com/hk/all_assets/img/common/img_logo01.png'),
         ('M&S', None)]  # M&S 官網 logo 網址需授權參數，暫用文字；建議上載官方 logo 到 WordPress 媒體庫後替換  # dondondonki.com/hk
KV = dict(html=gkv('CHRISTMAS PARTY GUIDE · 交換禮物篇', '聖誕交換禮物', '推薦清單', '35', '款 $100–500 實用之選', ['MUJI', 'IKEA', 'LOG-ON', 'Donki'], 'green', '2026 聖誕交換禮物推薦：35 款 $100 至 $500 實用之選', logos=LOGOS, badge='🎄 聖誕派對必讀', products=PRODS, bg=BGS['A'][1]))
OUT = os.path.join(HERE, 'christmas-gift-exchange-ideas-BLOG-WORDPRESS.html')
wrap(OUT, KV, TOC, BODY, FAQ, '2026-12-13', 6)
mockup(OUT, os.path.join(HERE, 'christmas-gift-exchange-ideas-mockup.html'), '2026 聖誕交換禮物推薦：$100 至 $500 實用之選，MUJI、IKEA、LOG-ON、Donki、M&S 送禮攻略')
