# B3｜聖誕禮物推薦 2026（60 款，按對象及預算）→ WordPress HTML（B2 版型）
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from design import BGS, slider, series, countdown, kv as gkv, budget_tags, rnav, eb, tiles, tabs
g = lambda *a, **k: gift(*a, h='h4', **k)
G = lambda L: '<div class="gifts">' + ''.join(L) + '</div>'

GF = [  # 女朋友
 g('LANEIGE Water Sleeping Mask EX 水潤睡眠面膜', '240', '女朋友追劇追到夜深影響皮膚？為她送上這款補濕睡眠面膜，第二朝依然神采飛揚！', 'https://hk.laneige.com/tc_l/water-sleeping-mask-ex.html', 'https://hk.laneige.com/media/catalog/product/_/h/_hq__final_sleeping_mask_texture_productsub_3369x4211_260810_1_.jpg?optimize=low&fit=bounds&height=1000&width=1000'),
 g('Dior Addict Lip Glow 潤色護唇膏', '360', '按唇部酸鹼值呈現自然唇色，女朋友素顏約會也展現甜美魅力。', 'https://www.dior.com/en_hk/beauty/products/dior-addict-lip-glow-E000002178.html', 'https://images.matas.dk/encode/3348901729208_20241206123300.jpg'),
 g('Charlotte Tilbury The Bella Sofia 四色眼影', '455', '含四種易暈染色調，無論日常淡妝或節日閃妝都能輕鬆駕馭。', 'https://www.charlottetilbury.com/hk/product/luxury-palette-the-bella-sofia', 'https://images.ctfassets.net/wlke2cbybljx/43GJjO4Jy7ZHXVhhoX5Sj9/0aad69e32afbfc29e48abb494b48fbea/The_Bella_Sofia_Luxury_Palette_Packshot.png?w=660&h=660&fit=fill&q=80&fm=webp'),
 g('Pandora Family Always Encircled 吊墜項鍊', '699', '平安夜為她戴上這條純銀項鍊，令今年聖誕更加不一樣。', 'https://hk.pandora.net/en/necklaces/pendant-necklaces/family-always-encircled-pendant-necklace/391455C01-60.html', 'https://hk.pandora.net/dw/image/v2/BKNF_PRD/on/demandware.static/-/Sites-pandora-master-catalog/default/dw1a1b24d3/productimages/main_rect_center/391455C01_RGB.jpg?q=70&sfrm=png&bgcolor=F7F7F7&sw=810'),
 g('Coach MILA 小號經典 Signature 帆布翻蓋皮夾', '1,250', '輕巧皮夾卻有六個卡槽，方便放入女朋友的小手袋，日常出門無負擔，實用又貼心。', 'https://hongkong.coach.com/goods/CAT56?color=B4XHG', 'https://s7d2.scene7.com/is/image/Coach/cat56_b4xhg_a0?fmt=jpeg&wid=1800&hei=1800'),
 g('Panasonic nanoe® 直髮器 EH-HS0J', '1,380', '快速加熱，幫女朋友馴服難打理的瀏海，讓她約會前少一點手忙腳亂。', 'https://www.panasonic.hk/zh-cht/item/8213--eh-hs0j', 'https://www.panasonic.hk/usm.ashx/e/100/vEnAA_HGiM2Uve9fgSievJaywLvtUxOuhHVUar7q_DfHG33-Jnj3bvQ49sDVzC4pv80gb5wqaXBTmfIwvIPzg9jVZ3LQMdV1UGf0y8DmlxEBHYs1Uer2iLGFU-wFhLrVRzmcssdmcWIBzzhkuCvxfx2AA0tEU-O9j64jePnwb1Un5NGCOfKtrCA-NU4yjRPjirY2DEdm/c_6SNKcQDW-MxJuYdulQYUce1Gser8JX3J73EykqD~DKe6TUPee3eAc5'),
 g('Miss Dior Eau de Parfum 香水', '1,645', '千葉玫瑰花香成為你們的聖誕暗號，往後一聞就想起彼此。', 'https://www.dior.com/en_hk/beauty/products/miss-dior-eau-de-parfum-E000001556.html', 'https://www.dior.com/dw/image/v2/BGXS_PRD/on/demandware.static/-/Sites-master_dior/default/dw4dfba263/Y0000393/Y0000393_E000001556_E01_RHC.jpg?sw=1024'),
]
GW = [  # 老婆
 g('Francfranc Imabari Basic Bath Towel（粉紅色）', '180', '柔軟吸水的今治浴巾，讓老婆洗澡後即時享受舒適。', 'https://hk.francfranc.net/zh/collections/towel/products/1105170080797', 'https://hk.francfranc.net/cdn/shop/files/1105170080797_d1_1800x1800.jpg?v=1759417861'),
 g('Jo Malone English Pear & Freesia 護手霜', '255', '英國梨香氣配合滋潤配方，讓忙碌的太太雙手享受呵護。', 'https://www.jomalone.com.hk/en-e-hk/product/25956/131194/bath-body/english-pear-freesia-hand-cream', 'https://www.jomalone.com.hk/media/export/cms/products/1000x1000/jo_sku_L2FS01_1000x1000_0.png'),
 g('Zara Home ORCHIDÉE LUMIÈRE 香薰蠟燭', '259', '蘭花與黑雲呢拿香氣伴老婆享受獨處；如果你同時分擔家務，她會更高興。', 'https://www.zarahome.com/hk/zh-hk/180-%E5%85%8Borchidee-lumiere-%E9%A6%99%E8%96%B0%E8%A0%9F%E7%87%AD-l45493705', 'https://static.zarahome.net//assets/public/6489/0742/288b49b5b687/07415642d086/45493705603-a7/45493705603-a7.jpg?ts=1771231792881&f=auto&w=768&f=auto'),
 g('CABEAU The Neck\'s Evolution S3 (TNE) 頸枕', '299', '兩側加高承托頭部，下次旅行老婆不用再借你的膊頭睡覺了。', 'https://www.dchliving.com/tc/product/x/p/TNEP3624', 'https://cabeau.com/cdn/shop/files/26TNE_Cairo_Hero_61aca243-6267-4e8e-840a-032cccfe4d4b.jpg?v=1775861304&width=1000', shop='DCH Living 大昌行'),
 g('Xiaomi 負離子高速風筒', '349', '11 萬轉高速摩打讓老婆更快吹乾頭髮，讓她多煲半集劇！', 'https://www.mi.com/hk/product/xiaomi-high-speed-ionic-hair-dryer/', 'https://i02.appmifile.com/71_item_hk/18/09/2024/a4fb7257a04755d637be17e7d035f3a5.png'),
 g('Just Bloom Aurianne 雙色永生玫瑰花盒', '880', '結婚多年也要記得送花，送上不用澆水的永生玫瑰，象徵永恆的浪漫。', 'https://www.justbloomhk.com/products/aurianne', 'https://www.justbloomhk.com/cdn/shop/files/aurianne-dual-tone-cream-pink-preserved-rose-flower-box-justbloomhk_5ab3e794-7250-4efa-9741-2ecb1d7bc2c1.jpg?v=1753672824&width=1000'),
 g('Ariana Grande × Swarovski 蜻蜓手鐲', '1,850', '漸層彩色水晶點綴老婆的造型，讓她成為聖誕晚餐的主角。', 'https://www.swarovski.com/zh_TW-HK/p-M5737400/', 'https://asset.swarovski.com/images/$size_1450/t_swa002/c_scale%2Cdpr_2.0%2Cf_auto%2Cw_913/5737400_ms1/ariana-grande-x-swarovski-%E6%89%8B%E9%90%B2--%E6%B7%B7%E5%90%88%E5%BC%8F%E5%88%87%E5%89%B2--%E8%9C%BB%E8%9C%93--%E6%BC%B8%E5%B1%A4%E8%89%B2--%E9%8D%8D%E7%99%BD%E9%87%91%E8%89%B2-swarovski-5737400.jpg'),
 g('M&S 迷你護手霜禮盒系列', '179', '多款香味迷你護手霜，放在手袋或床頭隨時滋潤雙手，讓太太的 me time 多一點香氣。', 'https://www.marksandspencer.hk/zh/fashion/products/mini-hand-cream-gift-collection/61219593', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/f2b110b5-a9af-4997-87ff-34bbe00705e0'),
]
BF = [  # 男朋友
 g('Momax 1-Power X 10,000mAh 外置充電器（內置充電線）', '179', '支援 20W 快充，可同時為 3 部裝置充電。送給男朋友，以後不用再和你爭外置充電器。', 'https://hk.momax.net/products/1-power-x-battery-pack-10000mah-with-built-in-usb-c-cable', 'https://www.momax.net/cdn/shop/files/IP152_Y_image_01_1500.png?v=1756702375&width=1400'),
 g('Sony WF-C510 真無線藍牙耳機', '499', '送給愛聽歌的男朋友，再附上專屬歌單，最長 11 小時續航，讓他慢慢聽。', 'https://www.sony.com.hk/zh/headphones/products/wf-c510?sku=wf-c510-wc-e', 'https://sony.scene7.com/is/image/sonyglobalsolutions/C510_Primary_image_Blue?$S7Product$&fmt=png-alpha'),
 g('WPM ZD-10 咖啡研磨機', '800', '男朋友每朝都要喝咖啡？送他這部研磨粗幼可調的咖啡研磨機，請他多沖一杯給你。', 'https://www.wpmcoffee.com/zh/products/zd-10', 'https://www.wpmcoffee.com/cdn/shop/files/ZD-10_RD_e9ceca9d-d538-4415-8633-76b13e6814ad.jpg?v=1692850305&width=823'),
 g('Casio G-SHOCK DW-5600RL-1 經典方形電子錶', '940', '防震防水的復古腕上潮物，男朋友約會遲到就再沒有藉口！', 'https://shopcasio.jebsen.com/tc/dw-5600rl-1.html', 'https://shopcasio.jebsen.com/media/catalog/product/cache/cb5ea301e4bd0563ba4fee9356d9c620/d/w/dw-5600rl-1.png'),
 g('Razer BlackWidow V4 X 機械式遊戲鍵盤', '799', '為男朋友的打機基地升級，自訂 RGB 燈效，比聖誕燈飾更搶眼。', 'https://www.razer.com/hk-en/gaming-keyboards/Razer-BlackWidow-V4-X/RZ03-04700100-R3M1', 'https://assets3.razerzone.com/PLzI2tqn5yvkACwHGHUyJsIV8KU=/1500x1000/https%3A%2F%2Fmedias-p1.phoenix.razer.com%2Fsys-master-phoenix-images-container%2Fh8f%2Fh57%2F9640099217438%2Fblackwidow-v4-black-x-500x500.png'),
 g('Yamaha F310 木結他入門套裝', '1,190', '這套結他連調音器及入門配件，送給男朋友，明年聖誕就等你點歌！', 'https://www.tomleemusic.com.hk/products/yamaha-f310-acoustic-guitar-package-natural', 'https://www.tomleemusic.com.hk/cdn/shop/products/1558463806-59534600_1_665x665.jpg?v=1623147327', shop='通利琴行'),
 g('Apple Watch SE 3 智能手錶', '1,999', '讓男朋友用這隻手錶記下運動紀錄及日程，也記住你們的紀念日。', 'https://www.apple.com/hk/shop/buy-watch/apple-watch-se', 'https://store.storeimages.cdn-apple.com/1/as-images.apple.com/is/se-case-select-202609-midnight_GEO_HK?wid=5120&hei=3280&fmt=p-jpg&qlt=80&.v=Kzl5VjJlYy8yNE5uZ1M0cU0rKzBvS0o0R2lBNTRjZDA5aExFbzF1UWU1MStCQ0dZeWxHTEpOZkMzb0ZnOEhUV1N4akdjaWsxOXRHMzdmYXdzRTJINmF6d2liSm1jaWN5V1Z1b0xsZXJkanJGMFgweXZYTWFFVXJyZlhaM1l2RTE'),
 g('M&S Thermowarmth 保暖紋理毛帽', '199', '採用 Thermowarmth 保暖技術，紋理設計低調百搭，男朋友冬天出門或去旅行都用得着。', 'https://www.marksandspencer.hk/zh/fashion/products/textured-beanie-hat-with-thermowarmth/T092119M', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/3a37ddda-91e1-4046-a2a9-d47937be063b'),
]
BH = [  # 老公
 g('小米 S301 電動鬚刨', '189', '360 度浮動刀頭貼合老公面形，以後親親也不會刺面！', 'https://www.mi.com/hk/product/xiaomi-electric-shaver-s301/buy/', 'https://i02.appmifile.com/860_item_hk/04/08/2023/69bceb4444c266d557fda5b3f4fae259.png?thumb=1&w=1440&h=1440&f=webp&q=85'),
 g('梁蘇記手開縮骨遮', '478', '三摺設計方便隨身攜帶，老公下雨記得帶遮，也記得接你下班。', 'https://xn--zzvu34dizc.com/collections/%E6%89%8B%E9%96%8B%E7%B8%AE%E9%AA%A8%E9%81%AE/products/%E5%8D%8A%E5%BE%91-22-5%E4%B8%89%E7%B8%AE', 'https://xn--zzvu34dizc.com/cdn/shop/files/LSK0462_1000x.jpg?v=1706594784'),
 g('Moleskine × Kaweco 經典鋼筆', '378', '送愛寫字的老公一支鋼筆，筆觸流暢穩定，準確記下他腦海中的思緒。', 'https://www.moleskine.com/en-hk/shop/writing-tools/kaweco-x-moleskine/kaweco-classic-collection/fountain-pen-black-8056598854909.html', 'https://www.moleskine.com/dw/image/v2/BFRN_PRD/on/demandware.static/-/Sites-masterCatalog_Moleskine/default/dwb43528d2/images/large-PDP/gtin_8056598854909_01.jpg?sh=1100&sfrm=png'),
 g('Samuel Ashley Robyn 皮革掛頸證件套', '399', '老公每天上班都要拍卡，用一個耐用的配件，陪他應付每天的工作挑戰。', 'https://samuelashley.com/zh/collections/card-holders/products/robyn-leather-id-badge-holder', 'https://samuelashley.com/cdn/shop/products/A2027-Robyn-Black-Front_900x.jpg?v=1756979133'),
 g('Nike Structure 26 男子公路跑步鞋', '809', '老公想練跑步？送他這對有足弓承托設計的跑鞋，與他一起走更遠。', 'https://www.nike.com.hk/product/IQ0457-001/detail.htm', 'https://static.nike.com.hk/resources/product/IQ0457-001/IQ0457-001_BL1.png'),
 g('OSIM uGun Mini 細界之槍按摩槍', '468', '運動後用它高頻按摩放鬆肌肉，老公第二天也不怕肌肉痠痛，隨時保持最佳狀態。', 'https://www.osim.com.hk/zh-HK/product/category/WIP/uGun-Mini-Pocket-Sized-Massage-Gun', 'https://prod-cdn.omc.osim.com/-/jssmedia/project/osim/osim-pdp/product-key-images/ugun-mini-pocket-sized-massage-gun-grey.png?rev=42f14bef23a74aa2a0e4f75e6613619b'),
 g('Yaber T1 Pro 超便攜 180 度旋轉投影機', '1,559', '180 度旋轉投影將天花板變成銀幕，將睡房變成私人影院，躺在床上也能看戲拍拖。', 'https://www.yohohongkong.com/zh-hk/product/225195', 'https://www.yaber.com/cdn/shop/files/T1_Pro_Black.jpg?v=1778120529&width=1000', shop='友和 YOHO'),
 g('M&S Thermowarmth 皮革手套', '299', '皮革外層配 Thermowarmth 保暖技術，老公冬天上班或出遊都用得着。', 'https://www.marksandspencer.hk/zh/fashion/products/leather-gloves-with-thermowarmth-/T092300', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/10c9ad1f-dd78-488b-81fb-370c31bbc3e8'),
]
PK = [  # 父母：餐桌及廚房
 g('Le Creuset 陶瓷花形碟（Shell Pink）', '260', '送媽媽一隻可放微波爐的花形碟，翻熱小菜也像開出花來。', 'https://www.lecreuset.com.hk/zh_HK/pdp/flower-plate/SW0211.html?dwvar_SW0211_color=060', 'https://www.lecreuset.com.hk/on/demandware.static/-/Sites-lcapac-master-catalog/default/dwe5d0e64d/common/catalog/product/6/0/60211157770015_02.jpg'),
 g('Nespresso Original「精彩時刻」10 筒粉囊套裝', '512', '100 粒多款口味咖啡粉囊，讓爸媽每天在家享受咖啡館時光。', 'https://www.nespresso.com/hk/zh/order/capsules/original/wo-moments-of-the-day-10-sleeve-assortment-2023', 'https://www.nespresso.com/ecom/medias/sys_master/public/27688815624222/Nespresso-Welcome-Pack-Moments-Box-Sleeve-Cover-2000x2000.png'),
 g('Philips HD9252/81 Essential 健康空氣炸鍋', '998', '七款預設烹調模式，操作方便，下次回家一家人一起試新食譜。', 'https://www.yohohongkong.com/zh-hk/product/54260', 'https://www.yohohongkong.com/_next/image?url=https%3A%2F%2Fwww1.yohohongkong.com%2Fimages%2F202112%2Fgoods_img%2F54260_P_1639367826139.png&w=960&q=100', shop='友和 YOHO'),
]
PH = [  # 父母：起居及放鬆
 g('小米智能直流變頻循環扇', '459', '送給長輩一份貼心涼意。這部循環扇送風距離長達 10 米，讓家中空氣更流通。', 'https://www.mi.com/hk/product/xiaomi-smart-desktop-air-circulation-fan/buy/', 'https://i02.appmifile.com/229_item_hk/19/03/2025/06b0fc9e81d4ca3d484721387bb3a483.png?thumb=1&w=1440&h=1440&f=webp&q=85'),
 g('Philips 600i AC0650/20 智能空氣清新機', '888', 'HEPA 濾網過濾微塵，讓長輩在安樂窩享受潔淨空氣。', 'https://www.philips-da.com.hk/zh-hant/products/air-purifier-600i-series-ac065020', 'https://shoplineimg.com/64c71c8369a31200669c73d4/65f020775d69f6001467fa81/800x.webp?source_format=png'),
 g('Boneco U200 超聲波加濕器', '1,168', '冬天家中太乾燥？細緻水霧為長輩的安樂窩添一點濕潤。', 'https://www.broadwaylifestyle.com/products/u200-ultrasonic-humidifier', 'https://www.boneco.com/cdn/shop/files/U200_2.jpg?v=1758091529&width=1000', shop='百老匯 Broadway'),
 g('OSIM uCozy V2 手暖暖枕（OS-2261）', '1,380', '仿人手揉捏兼溫感熱敷，讓長輩一邊煲劇一邊暖笠笠地按摩。使用前請留意長輩的身體狀況。', 'https://www.osim.com.hk/product/category/Portable-Small-Massagers/uCozy-V2-Neck-Shoulders-Massager', 'https://prod-cdn.omc.osim.com/-/jssmedia/project/osim/osim-pdp/product-key-images/ucozy-v2-neck-shoulders-massager.png?rev=23ff0fa258bf4dc988c6337ae2dc4699'),
]
KD = [
 g('新雅《我們的身體》互動翻翻書', '131.6', '小朋友每天問「為甚麼」？超過 20 個互動機關，幫爸媽變身科學老師。', 'https://www.sunyabookclub.com.hk/page/detail_w/1515254522870595586/%E6%88%91%E5%80%91%E7%9A%84%E8%BA%AB%E9%AB%94_%E6%96%B0%E9%9B%85%E2%80%A7%E7%9F%A5%E8%AD%98%E9%A4%A8/9789620870378.html', 'https://sunya-prod-pub.oss-cn-hongkong.aliyuncs.com/prod/9789620870378/9789620870378_bc_01.jpg'),
 g('LEGO Technic Lamborghini Revuelto 超級跑車', '1,329', '陪小車迷砌出可用手機遙控的跑車，看看誰才是家中的總工程師！', 'https://lego.kidslandgroup.com/zh-hant/products/lamborghini-revuelto-super-sports-car', 'https://shoplineimg.com/5e749cfc65b7fe00122e1bdd/68806bf057f7e5000c4ddc2d/800x.webp?source_format=jpg', shop='Kidsland'),
 g('M&S 嬰兒全套針織聖誕老人服連帽子（0–12 個月）', '299', '針織聖誕老人服連帽子，BB 第一個聖誕穿上就是全家焦點，影相一流。', 'https://www.marksandspencer.hk/zh/fashion/products/all-in-one-cable-knit-santa-outfit-with-hat-0-12-mths-/T926020X', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/1133e1dd-1222-44d5-9852-1a9b5571db62'),
 g('M&S 木條樹聖誕倒數日曆', '129', '木製聖誕樹造型倒數日曆，每年十二月都可以重用，和小朋友一起倒數聖誕。', 'https://www.marksandspencer.hk/zh/fashion/products/wooden-stripe-tree-advent-calendar/61229219', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/a8dd7e04-1e82-4aad-b768-64e35bfa6c0b'),
]
TN = [
 g('DOMYOS 2kg–10kg 可調節鑄鐵啞鈴套裝', '299', '孩子升中後投入喜愛的運動，送他可調重量的啞鈴，支持他打好基礎。建議在教練指導下逐步訓練。', 'https://www.decathlon.com.hk/p/2kg-10kg-%E5%8F%AF%E8%AA%BF%E7%AF%80%E9%91%84%E9%90%B5%E5%95%9E%E9%88%B4%E5%A5%97%E8%A3%9D-domyos-8600004.html', 'https://contents.mediadecathlon.com/p2330120/k$dc87bb8823423b507fd0af43709e2e00/2kg-10kg-%E5%8F%AF%E8%AA%BF%E7%AF%80%E9%91%84%E9%90%B5%E5%95%9E%E9%88%B4%E5%A5%97%E8%A3%9D-domyos-8600004.jpg?f=768x0&format=auto'),
 g('YASHICA MF-2 Camera Super DX 菲林相機', '899', '內置閃光燈，讓孩子擔任夜間派對攝影師，沖曬照片後才揭曉驚喜！', 'https://www.yashica.com/product-page/yashica-mf-2-camera-super-dx', 'https://static.wixstatic.com/media/44cf9f_b0492824c3ff44dbbee69bab7677f7db~mv2.webp/v1/fill/w_623,h_623,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/44cf9f_b0492824c3ff44dbbee69bab7677f7db~mv2.webp'),
]
FR = [  # 朋友
 g('LUSH Dirty 香水膏', '160', '清新薄荷與檀香香氣，送給文青好友，外出隨時補香。', 'https://www.lush.com/hk/zh_hk/p/dirty-solidperfume', 'https://unicorn.lush.com/media/thumbnails/products/dirty_solid_perfume_pack_11g_2024_cdc2d5c9_thumbnail_4096.png'),
 g('卡坦島 CATAN 基礎中文版桌遊', '320', '送桌遊順便預約下次聚會，遊戲策略隨時考驗大家的友情！', 'https://shop.capstone.hk/products/catan-chi-ver', 'https://shoplineimg.com/58a2ff7159d5240cd200049b/6094fedaa67490001475a636/800x.webp?source_format=png', shop='Capstone'),
 g('CASETiFY 背帶與掛繩（Black/Gold 6mm）', '279', '送給經常找手機的朋友，可調長度背帶讓電話隨身掛。', 'https://www.casetify.com/zh_HK/product/rope-cross-body-strap', 'https://cdn-stamplib.casetify.com/cms/image/111652f38335e2ceb7f32727c570975c.png'),
 g('RUFFWEAR Front Range 狗狗胸背帶', '422', '四點可調節胸背帶，柔軟舒適，給朋友的毛孩換新裝。', 'https://feroxoutdoor.com.hk/products/ruffwear-front-range-harness', 'https://feroxoutdoor.com.hk/cdn/shop/files/30503_Front-Range-Harness-Spring-Mountains_TOP_STUDIO.png?v=1706316785&width=990', shop='Ferox Outdoor'),
 g('PETKIT Eversweet Max 無線智能飲水機', '799', '主子的私人水吧，手機 App 記錄飲水習慣，讓貓奴朋友少點操心。', 'https://www.vetopia.com.hk/zh/products/petkit-eversweet-max-water-fountain', 'https://www.petkit.com/cdn/shop/files/eversweet-max-cordless-pet-water-fountain-app-control.png?v=1766732707&width=1000', shop='Vetopia'),
 g('Kodak PIXPRO FZ55 輕便數碼相機', '1,150', '五倍光學變焦拍下老友的趣怪表情，記錄每一個快樂聚會！', 'https://www.yohohongkong.com/zh-hk/product/129293', 'https://www.kodak.com/content/products-images/Consumer/fz55-thumbnail.jpg', shop='友和 YOHO'),
 g('Samsonite KARISSA EVO 背囊 14.1 吋', '1,580', '好友轉新工作？這款背囊設有 14.1 吋手提電腦間格及多個收納袋，陪她展開人生新一頁。', 'https://www.samsonite.com.hk/zh/karissa-evo/slim-backpack-14-1/ss-151683-1041.html', 'https://www.samsonite.com.hk/dw/image/v2/AAWQ_PRD/on/demandware.static/-/Sites-Samsonite/default/dwadc5251a/images/karissa-evo-round-backpack-14-1/hi-res/151683_1041_hi-res_FRONT34_1.jpg?sw=900&sh=1350'),
 g('M&S 點亮倫敦雪景球', '329', '雪景球內是倫敦地標，附燈光效果，搖一搖就下起雪，送給喜歡旅行的朋友。', 'https://www.marksandspencer.hk/zh/fashion/products/light-up-london-snow-globe/61229214', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/fd1a394a-a387-4ef7-b10a-80c02d9efa32'),
]
CW = [  # 同事
 g('Moleskine 經典筆記本', '178', '送給滿腹計劃的 J 人同事，這本附書籤的筆記本讓新一年的工作大計隨時記下。', 'https://www.moleskine.com/zh-hk/%E9%81%B8%E8%B3%BC/%E7%AD%86%E8%A8%98%E6%9C%AC/%E5%8E%9F%E5%89%B5%E7%AD%86%E8%A8%98%E6%9C%AC/%E7%B6%93%E5%85%B8%E7%AD%86%E8%A8%98%E6%9C%AC-%E9%BB%91%E8%89%B2-8051272892734.html', 'https://www.moleskine.com/dw/image/v2/BFRN_PRD/on/demandware.static/-/Sites-masterCatalog_Moleskine/default/dw070d7109/images/large-PDP/gtin_8051272892734_01.jpg?sh=1100&sfrm=png'),
 g('Logitech LIFT 人體工學垂直滑鼠', '339', '57 度垂直握持設計，讓每天與電郵搏鬥的同事輕鬆一點。', 'https://www.logitechclub.com/products/lift-%E4%BA%BA%E9%AB%94%E5%B7%A5%E5%AD%B8%E5%9E%82%E7%9B%B4%E6%BB%91%E9%BC%A0', 'https://www.logitechclub.com/cdn/shop/products/logitech-lift-vertical-mouse-graphite-front-view..jpg?v=1779777887&width=1220'),
 g('Jo Malone London English Pear & Freesia 擴香組合', '815', '香氣持續數個月，讓同事下班後享受私人香氛時光。', 'https://www.jomalone.com.hk/en-e-HK/product/25969/25850/home-collection/english-pear-freesia-scent-surroundtm-diffuser', 'https://www.jomalone.com.hk/media/export/cms/products/1000x1000/jo_sku_L3AL01_1000x1000_0.png'),
 g('Sony ULT FIELD 3 可攜式無線喇叭', '1,399', '送給公司的御用 DJ，最長 24 小時續航，下次派對玩通宵也可以！', 'https://www.sony.com.hk/en/wireless-speakers/products/ult-field-3', 'https://sony.scene7.com/is/image/sonyglobalsolutions/Primary-image_black?$S7Product$&fmt=png-alpha'),
]
HP = [
 g('M&S 聖誕禮籃：節日精選', '999', '甜點、鹹味經典美食及飲品齊聚一籃，份量適合小團隊分享，是感謝客戶及同事的入門之選。', 'https://www.marksandspencer.hk/zh/food/products/festive-favourites/79990090', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/d73923df-1c50-4d25-ab68-89a8cea62645'),
 g('M&S 聖誕禮籃：聖誕節奢華饗宴', '1,999', '內容更豐富的節日美食禮籃，適合送給長期合作的客戶或部門，體面又有節日氣氛。', 'https://www.marksandspencer.hk/zh/food/products/christmas-indulgence/79990092', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/26181b16-3da6-4528-86d2-07614a960aaa'),
 g('M&S 聖誕禮籃：聖誕節奢華盛典', '2,999', '大份量豪華禮籃，適合答謝重要合作伙伴，整個團隊都可以一同分享。', 'https://www.marksandspencer.hk/zh/food/products/christmas-extravagance/79990093', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/5a85beb5-ffe5-41cf-8e1e-a83204924ee4'),
 g('M&S 聖誕禮籃：聖誕節盛會', '3,999', '系列中最隆重的一款，送給 VIP 客戶或合作多年的伙伴，誠意十足。', 'https://www.marksandspencer.hk/zh/food/products/christmas-spectacular/79990094', 'https://cdn-tp1.euw1.kibocommerce.com/100067-100717/cms/100717/files/59349c5c-83a3-4942-b3f8-ec469f487a6d'),
]
assert sum(map(len, [GF, GW, BF, BH, PK, PH, KD, TN, FR, CW, HP])) == 60

FAQ = [
 ('聖誕禮物送甚麼好？2026 年有哪些實用聖誕禮物推薦？', '2026 年實用的聖誕禮物包括藍牙耳機、智能手錶、外置充電器、香氛用品、美容家電及生活小家電。選購前先考慮收禮人的興趣、生活習慣及預算，再挑選合適的品牌及款式，避免單純追潮流。'),
 ('聖誕禮物女生送甚麼好？', '女生聖誕禮物可從美妝、香水、首飾及美髮用品入手，例如潤色護唇膏、眼影、吊墜項鍊或直髮器。如果不肯定對方用甚麼牌子，香氛護手霜及永生花盒都是不容易出錯的選擇。'),
 ('聖誕禮物男生送甚麼好？', '男生聖誕禮物以實用科技及興趣用品最受歡迎，例如外置充電器、藍牙耳機、手錶、機械鍵盤及咖啡用品。預算較高可考慮智能手錶或投影機。'),
 ('情侶之間送甚麼實用的禮物比較好？', '可選擇對方日常經常使用的用品，例如耳機、手錶、護膚品、銀包及美髮用品。想增加共同回憶，可考慮家用投影機、桌遊、雙人工作坊或一起安排聖誕聚餐。'),
 ('男朋友甚麼都不缺，要送甚麼？', '可以送一次體驗、升級版日常用品或有紀念價值的禮物，例如安排一場私人電影之夜、送他喜歡的咖啡器材，或親手製作記錄兩人回憶的相簿。重點是心意及對方的喜好，而不是價錢。'),
 ('送父母及長輩聖誕禮物要注意甚麼？', '優先考慮使用方便、實際需要及家居空間，例如簡單易用的家電、咖啡用品或餐具。按摩器等產品要留意使用限制及長輩的身體狀況。如果父母甚麼都不缺，安排一頓家庭聚餐也是一份窩心的禮物。'),
 ('10 歲小朋友聖誕禮物有甚麼推薦？', '10 歲左右的小朋友可考慮符合年齡標示的 LEGO Technic 積木、兒童科普讀物或其他興趣用品。選購時留意產品適用年齡，再配合孩子的興趣及能力。'),
 ('送同事聖誕禮物有甚麼禁忌？', '避免過分私人、價錢過高或可能令對方尷尬的禮物，並留意公司收受禮物的政策。一般同事可選筆記本等實用辦公用品；千元級的電子產品及香氛較適合團隊合送或特別致謝。'),
]

def section_cta(t, href, label, img): return xcta(t, href, label, img)
IMG1='2026/11/2026-XMAS-IG-10-600x750.jpg'; IMG2='2026/11/2026-XMAS-IG-11-600x750.jpg'
IMGK='2023/10/202308-KIDS-thumbnail_%E5%B7%A5%E4%BD%9C%E5%8D%80%E5%9F%9F-1-300x300.jpg'; IMGC='2026/11/catering-hongkong-corporate-opt.jpg'
XL='/catering/christmas/'

P_MEN = f"""{eb("FOR COUPLES · 情侶及夫妻")}
<h2 id="couples">男女朋友及夫妻聖誕禮物推薦：從日常需要到浪漫驚喜的心意之選</h2>
<p>拍拖初期想製造心動時刻，結婚多年則更懂得欣賞生活習慣的細節。在這個聖誕節，就用一份小禮物，答謝對方這些年來的陪伴及照顧吧。無論你要找聖誕禮物女生款或聖誕禮物男生款，都可以在以下分頁找到靈感。</p>
<h3 id="couple-tips">情侶聖誕禮物：情侶之間送甚麼實用的禮物比較好？</h3>
<p>情侶之間送實用禮物，可以從對方的日常習慣、興趣及共同生活需要入手。喜歡科技的男朋友或會對耳機、智能手錶愛不釋手；熱愛打扮的女朋友，可能更欣賞美妝、首飾及造型用品。夫妻亦可考慮按摩槍、香氛用品或家用投影機，照顧彼此的需要。</p>
<h3 class="grp" id="bf">男朋友聖誕禮物推薦：科技控、咖啡迷與音樂愛好者的心頭好</h3>
<p>男生最想收到甚麼禮物？有人收到新耳機會興奮一整晚，有人對一隻手錶的設計研究得津津有味，亦有人最享受親手沖一杯咖啡。稍為想想男朋友的興趣喜好，你可能已有源源不絕的靈感。</p>
{G(BF)}
<h3 class="grp" id="husband">老公及男士聖誕禮物推薦：成熟男士的品味升級禮物</h3>
<p>結婚多年，老公可能每次被問想要甚麼禮物，都只會回答一句「不用買了」。但看看他的舊鬚刨、用了幾年的跑鞋，或者那張每晚坐着追劇的梳化，送禮靈感其實就在眼前。有時一件懂得照顧生活細節的好物，就足以令他感受到被關心。</p>
{G(BH)}"""

P_WOMEN = f"""{eb("FOR HER · 女生")}
<h3 class="grp" id="gf">女朋友聖誕禮物推薦：結合美妝與浪漫心意的質感好物</h3>
<p>聖誕禮物送女朋友，女生最想收到甚麼？比起送她一個新款名牌手袋，送她喜愛的唇膏顏色或者更能打動她；如果她講究穿搭及造型，不妨考慮首飾、皮具或美容家電。</p>
{G(GF)}
{xcta('送完香水首飾，約會總不能只剩下拍照打卡！約好友開個聖誕派對，美食交給 Kitchen AO 準備，讓女朋友漂亮出場，你也不用在廚房忙得焦頭爛額。', XL, '探索 Kitchen AO 聖誕到會套餐', IMG1)}
<h3 class="grp" id="wife">老婆聖誕禮物推薦：8 款讓太太享受 Me Time 的儀式感好物</h3>
<p>有些丈夫以為老婆最想收到昂貴首飾，但對忙完一天、終於有時間 me time 的太太而言，塗上喜歡的護手霜、沉浸在舒服的香氣中，可能已是一份難得的享受。不妨從這些細節入手，為老婆挑選聖誕禮物。</p>
{G(GW)}
{xcta('禮物選得好，聖誕美食也不可以馬虎！與其兩夫妻為煮飯洗碗而鬥氣，不如約幾對好友，交給 Kitchen AO 準備聖誕美食，留下時間拆禮物、談情說愛！', XL, '探索 Kitchen AO 聖誕到會套餐', IMG2)}"""

P_PARENTS = f"""{eb("FOR FAMILY · 父母及長輩")}
<h2 id="parents">父母及長輩聖誕禮物推薦：照顧起居飲食與居家舒適度的貼心好物</h2>
<p>問爸媽想收到甚麼聖誕禮物，十居其九都是「你有空回家吃飯就可以了」。既然他們着重的往往不是禮物價錢，不如從生活習慣出發，選擇方便操作、容易使用，而且能融入日常的家居用品。</p>
<h3 class="grp" id="kitchen">送爸媽的餐桌好物與廚房小家電，提升生活質素</h3>
{G(PK)}
<h3 class="grp" id="home">關心長輩的起居需要，從舒適家居到放鬆身心</h3>
{G(PH)}
{xcta('送按摩枕給父母，轉頭又要他們煮十幾人的飯？今個聖誕換你做東！Kitchen AO 設有 5 至 16 人聖誕套餐，原隻黃油雞配多款節日美食，讓三代同堂吃得開心！', XL, '為爸媽安排一場家庭聚餐', IMG1)}"""

P_KIDS = f"""{eb("FOR KIDS · 小朋友")}
<h2 id="kids">小朋友聖誕禮物推薦：由童年探索到青少年興趣發展的驚喜禮物</h2>
<p>小朋友收到聖誕禮物時的興奮表情，總是節日最可愛的畫面。由幼兒到中學生，每個年齡階段的興趣及能力都不一樣，立即挑選可以陪伴孩子探索世界的禮物。</p>
<h3 class="grp" id="child">兒童聖誕禮物：在閱讀及砌積木中發掘無限好奇心</h3>
{G(KD)}
<h3 class="grp" id="teen">中學生聖誕禮物：支持孩子培養運動及攝影興趣</h3>
{G(TN)}
{xcta('送完小朋友聖誕禮物，爸爸媽媽又要忙着準備大餐？今個聖誕不如約其他家庭一起開派對，美食交給 Kitchen AO，大小朋友都可以盡興！', XL, '開一場開心親子派對', IMGK)}"""

P_FRIENDS = f"""{eb("FOR FRIENDS · 朋友及同事")}
<h2 id="friends">朋友及同事聖誕禮物推薦：投其所好、實用又得體的心意之選</h2>
<p>好朋友在你人生路上互相扶持；工作上的好拍檔，則與你在職場並肩作戰。今年不如送份禮物給他們，多謝這一年來的關照。</p>
<h3 class="grp" id="friend">朋友聖誕禮物推薦：從文青潮物到毛孩用品的創意禮品</h3>
{G(FR)}
<h3 class="grp" id="colleague">同事及公司聖誕禮物推薦：陪伴工作日常與下班生活的質感好物</h3>
{G(CW)}
<h3 class="grp" id="client">工作客戶、伙伴及公司聖誕禮物：M&S 聖誕禮籃</h3>
<p>年底想答謝客戶及合作伙伴，美食禮籃最體面又不會出錯：甜鹹小食及飲品齊備，整個團隊都可以一同分享。M&S 聖誕禮籃由 $999 至 $3,999 共 4 款，可按合作程度及預算選擇，左右滑動即可比較。禮籃含酒精飲品，只適合送給成年人，送禮前亦請留意對方公司收受禮物的政策。</p>
<div class="gifts">{slider(HP, '禮籃')}</div>
<p>如果公司聖誕派對玩抽籤式交換禮物，可以參考 HK$100 至 HK$500 的<a href="{U}/blog/christmas-gift-exchange-ideas/" {IN}>聖誕交換禮物推薦</a>。</p>
{xcta('十幾個老友開派對，還是全公司過百人慶祝？Kitchen AO 由 10 人至 100 人的聖誕套餐都有，原隻黃油雞與寶藏箱煙燻牛肉一齊登場，肯定比老闆致辭更令人期待！', XL, '瀏覽聖誕派對到會套餐', IMGC)}"""

BODY = f'''<div class="aoq">
<p class="lead">2026 年<strong>聖誕禮物</strong>送甚麼好？送男朋友科技潮物、女朋友送香水首飾、父母及長輩送小家電、朋友及同事就送辦公室小物……還未有聖誕禮物 idea？不如從對方的生活細節入手。這是聖誕派對前必讀的送禮清單：先準備好禮物，再安排派對美食，今年聖誕就輕鬆得多。</p>
<p>Kitchen AO 精選 60 款<strong>聖誕禮物推薦</strong>，涵蓋 HK$100 至 HK$3,999 預算，從實用電子產品、時尚精品、香氛美妝，到提升生活質素的居家好物，無論送給誰，都可找到令對方會心微笑的選擇。</p>

<!--MTOC-->
{eb("BY BUDGET · 按預算")}
<h2 id="budget">聖誕節禮物買甚麼好？$100 至 $3,999 實用聖誕禮物推介</h2>
<p>聖誕禮物不一定要愈貴愈好，由百多元的實用小物，到千元級的科技潮物及時尚精品，不同預算都有令人驚喜的選擇。</p>
<p>你可以先按預算從以下表格找出禮物靈感，無論想找 $200 聖誕禮物、$500 聖誕禮物，還是 $1,000 以上的心意之選都一目了然。想要更多禮品 idea，繼續看我們的聖誕禮物推薦名單！</p>
<div class="tw btab"><table><thead><tr><th>預算</th><th>精選聖誕禮物</th></tr></thead><tbody>
<tr class="r1"><td>HK$100–299</td><td>外置充電器、電動鬚刨、護手霜、兒童繪本</td></tr>
<tr class="r2"><td>HK$300–599</td><td>藍牙耳機、專櫃眼影、桌遊、人體工學滑鼠</td></tr>
<tr class="r3"><td>HK$600–1,099</td><td>機械鍵盤、跑鞋、首飾、咖啡研磨機</td></tr>
<tr class="r4"><td>HK$1,100 以上</td><td>智能手錶、投影機、精品銀包、按摩器、客戶聖誕禮籃</td></tr>
</tbody></table></div>
<p>想找 $100 至 $300 的聖誕小禮物，可留意外置充電器、護手霜等實用小物；$500 聖誕禮物可考慮藍牙耳機或專櫃眼影；預算有 $1,000 或以上，則可選首飾、智能手錶等較有份量的禮物。</p>
<p class="note gnote">註：本文價格僅供參考，實際售價、優惠及庫存以商戶公布為準。</p>
<h3 id="top10">2026 聖誕節禮物排行：編輯精選 Top 10</h3>
<ol class="rk10">
<li><b>Apple Watch SE 3 智能手錶</b><span>HK$1,999</span></li>
<li><b>Sony WF-C510 真無線藍牙耳機</b><span>HK$499</span></li>
<li><b>Miss Dior Eau de Parfum 香水</b><span>HK$1,645</span></li>
<li><b>Pandora 吊墜項鍊</b><span>HK$699</span></li>
<li><b>Jo Malone 英國梨與小蒼蘭護手霜</b><span>HK$255</span></li>
<li><b>LEGO Technic 林寶堅尼超級跑車</b><span>HK$1,329</span></li>
<li><b>Le Creuset 陶瓷花形碟</b><span>HK$260</span></li>
<li><b>Momax 10,000mAh 外置充電器</b><span>HK$179</span></li>
<li><b>OSIM uGun Mini 按摩槍</b><span>HK$468</span></li>
<li><b>Nespresso「精彩時刻」粉囊套裝</b><span>HK$512</span></li>
</ol>
<p class="note gnote">排行按 Kitchen AO 編輯部推薦程度排列，非銷量統計。</p>

{tabs([('men','聖誕禮物男生推薦',16,P_MEN),('women','聖誕禮物女生推薦',15,P_WOMEN),('parents','父母及長輩聖誕禮物',7,P_PARENTS),('kids','小朋友聖誕禮物',6,P_KIDS),('friends','朋友、同事及客戶聖誕禮物',16,P_FRIENDS)])}

{eb("GIFT TIPS · 送禮貼士")}
<h2 id="nothing">甚麼都不缺的人要送甚麼？比名牌更難忘的「禮物」</h2>
<p>最難送禮的人，未必是要求高的人，而是你覺得他已經甚麼都有，不知道還可以送甚麼。遇上甚麼都不缺的男朋友、父母或朋友，與其費盡心思尋找他未擁有的物品，不如從體驗、情感價值及日常用品升級入手。</p>
{tiles([('exp','體驗型禮物','與他一起參加陶藝工作坊、調香體驗甚至一場小旅行，彼此相處的快樂體驗，足以成為大家的「金色記憶球」。',False),
 ('cup','高質消耗品','你知道對方愛用的咖啡豆？常用某品牌的護膚品？就送他這些消耗品，對方一定用得着，也會因為你記得他的習慣而感到窩心。',False),
 ('up','升級日常用品','老公每朝使用的鬚刨、爸爸用了多年都未換過的風筒……這些都是送禮的線索，為對方換上新的個人用品，也換上新的使用體驗。',False),
 ('pen','手作禮物','比起昂貴物質，一張手寫的感謝卡、刻有對方名字的首飾，有時更見珍貴，也可表達對方照顧你的謝意。',False)])}
<h3 id="party-gift">去朋友家聖誕派對，帶甚麼禮物做手信？</h3>
<p>受邀去朋友家參加聖誕派對，兩手空空總不太好意思。聖誕 party 禮物最好是大家可以即場分享的：一支聖誕熱紅酒、一盒日式零食或曲奇，甚至一個美食禮籃，都比擺設更受歡迎。不過對主人家來說，最想收到的可能是「不用自己下廚」：如果你是派對搞手，不妨直接<a href="{U}/catering/christmas/" {IN}>預訂聖誕到會</a>，把時間留給朋友。</p>
{xcta('對方甚麼都不缺？可能只缺一班和他好好吃飯的人！今個聖誕為他送上一場聚餐體驗，美食由 Kitchen AO 準備，笑聲及回憶就由大家負責。', XL, '送一份聖誕聚餐體驗', IMG2)}

{eb("TOGETHER · 相聚")}
<h2 id="together">最好的聖誕禮物，是與重要的人一起度過的時光</h2>
{countdown(U, IN)}
<p>你可以從以上推薦名單中直接送禮，或從中找到送禮的靈感。但聖誕節最值得珍惜的，始終是與家人、另一半及朋友相聚的時光。</p>
<p>今個聖誕，找個日子與他們好好聚會吧！Kitchen AO 提供多款<a href="{U}/catering/christmas/" {IN}>聖誕到會</a>及派對美食選擇，讓你不用整天留在廚房忙着準備，更可以投入聚會，陪伴身邊重要的人。想預先構思派對食物，可參考<a href="{U}/blog/christmas-food-hong-kong/" {IN}>聖誕小食及派對食物推介</a>；想比較酒店火雞，可參考<a href="{U}/blog/hotel-christmas-turkey-hong-kong/" {IN}>酒店到會比較</a>。</p>
{xcta('禮物可以遲些拆，聖誕美食就要趁熱吃！交給 Kitchen AO 為你炮製美食，讓大家有一個吃得開心的聖誕。', XL, '立即探索 Kitchen AO 聖誕到會套餐', IMG1)}

{eb("FAQ · 常見問題")}
<h2 id="faq">聖誕禮物推薦常見問題</h2>
{faq_html(FAQ)}
{xcta('60 款聖誕禮物都選好了，還未想好聖誕吃甚麼？看看 Kitchen AO 的聖誕到會套餐，讓今年聖誕由拆禮物開心到吃完甜品。', XL, '查看聖誕到會菜單及套餐', IMG2)}
{series("b3", U, IN)}
<p class="src">資料於 2026 年 12 月 13 日整理。產品價錢、優惠及存貨以各品牌及商戶最新公布為準。</p>
</div>
'''
TOC = [('budget', '01', '按預算選禮及 Top 10'), ('couples', '02', '情侶及夫妻'), ('parents', '03', '父母及長輩'),
       ('kids', '04', '小朋友及中學生'), ('friends', '05', '朋友及同事'), ('nothing', '06', '甚麼都不缺的人'), ('together', '07', '與重要的人相聚'), ('faq', '08', '常見問題')]

import re as _r, html as _h
def _pick(sub):
    for c in (GF+GW+BF+BH+PK+PH+KD+TN+FR+CW):
        if sub in c:
            m=_r.search(r'<img src="([^"]+)"',c); return _h.unescape(m.group(1))
    raise SystemExit('no img '+sub)
PRODS=[(_pick(a),b,c) for a,b,c in [('Miss Dior', '女朋友', 'Miss Dior 香水'), ('Apple Watch', '男朋友', 'Apple Watch SE 3'), ('LEGO', '小朋友', 'LEGO 林寶堅尼跑車'), ('Coach MILA', '老婆', 'Coach MILA 皮夾'), ('WF-C510', '情侶', 'Sony 藍牙耳機'), ('Le Creuset', '父母', 'Le Creuset 花形碟')]]
KV = dict(html=gkv('CHRISTMAS PARTY GUIDE · 禮物篇', '聖誕禮物推薦', '送禮指南', '60', '款實用聖誕禮物', [], 'red', '2026 聖誕禮物推薦：60 款實用聖誕禮物送禮指南', badge='🎄 聖誕派對必讀', products=PRODS, bg=BGS['C'][1]))
OUT = os.path.join(HERE, 'christmas-gift-ideas-hong-kong-BLOG-WORDPRESS.html')
import re as _rr
def _splith3(m):
    t=m.group(2); k,sep,r=t.partition('：')
    if not sep: k,sep,r=t.partition('，')
    return m.group(1)+(f'<span class="ghm">{k}</span><span class="ghs">{r}</span>' if sep else t)+'</h3>'
BODY=_rr.sub(r'(<h3 class="grp"[^>]*>)(.*?)</h3>',_splith3,BODY)
wrap(OUT, KV, TOC, BODY, FAQ, '2026-12-13', 10)
mockup(OUT, os.path.join(HERE, 'christmas-gift-ideas-hong-kong-mockup.html'), '2026 聖誕禮物推薦：60 款實用聖誕禮物，按對象及預算選禮（情侶、家人、朋友、同事）')
