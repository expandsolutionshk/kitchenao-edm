# B3｜聖誕禮物推薦 2026（50 款，按對象及預算）→ WordPress HTML（B2 版型）
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from design import kv as gkv, budget_tags, rnav, eb, tiles, tabs
g = lambda *a, **k: gift(*a, h='h4', **k)
G = lambda L: '<div class="gifts">' + ''.join(L) + '</div>'

GF = [  # 女朋友
 g('LANEIGE Water Sleeping Mask EX 水潤睡眠面膜', '240', '女朋友追劇追到夜深？睡前敷上這款補濕睡眠面膜，第二朝依然神采飛揚。', 'https://hk.laneige.com/tc_l/water-sleeping-mask-ex.html', 'https://hk.laneige.com/media/catalog/product/_/h/_hq__final_sleeping_mask_texture_productsub_3369x4211_260810_1_.jpg?optimize=low&fit=bounds&height=1000&width=1000'),
 g('Dior Addict Lip Glow 潤色護唇膏', '350', '按唇部酸鹼值呈現自然唇色，素顏約會也有好氣色，是女生聖誕禮物的熱門之選。', 'https://www.dior.com/en_hk/beauty/products/dior-addict-lip-glow-E000002178.html', 'https://images.matas.dk/encode/3348901729208_20241206123300.jpg'),
 g('Charlotte Tilbury The Bella Sofia 四色眼影', '455', '四種易暈染色調，日常淡妝到節日閃妝都可以輕鬆駕馭。', 'https://www.charlottetilbury.com/hk/product/luxury-palette-the-bella-sofia', 'https://images.ctfassets.net/wlke2cbybljx/43GJjO4Jy7ZHXVhhoX5Sj9/0aad69e32afbfc29e48abb494b48fbea/The_Bella_Sofia_Luxury_Palette_Packshot.png?w=660&h=660&fit=fill&q=80&fm=webp', sale='341.25'),
 g('Pandora Family Always Encircled 吊墜項鍊', '699', '純銀吊墜設計簡潔，平安夜親手為她戴上，令今年聖誕更有紀念價值。', 'https://hk.pandora.net/en/necklaces/pendant-necklaces/family-always-encircled-pendant-necklace/391455C01-60.html', 'https://hk.pandora.net/dw/image/v2/BKNF_PRD/on/demandware.static/-/Sites-pandora-master-catalog/default/dw1a1b24d3/productimages/main_rect_center/391455C01_RGB.jpg?q=70&sfrm=png&bgcolor=F7F7F7&sw=810'),
 g('Coach MILA 小號經典 Signature 帆布翻蓋皮夾', '1,250', '輕巧皮夾有六個卡槽，放進小手袋也不佔位，日常出門輕鬆又實用。', 'https://hongkong.coach.com/goods/CAT56?color=B4XHG', 'https://s7d2.scene7.com/is/image/Coach/cat56_b4xhg_a0?fmt=jpeg&wid=1800&hei=1800'),
 g('Panasonic nanoe® 直髮器 EH-HS0J', '1,380', '快速加熱，幫女朋友整理瀏海及髮型，約會前少一點手忙腳亂。', 'https://www.panasonic.hk/zh-cht/item/8213--eh-hs0j', 'https://www.panasonic.hk/usm.ashx/e/100/vEnAA_HGiM2Uve9fgSievJaywLvtUxOuhHVUar7q_DfHG33-Jnj3bvQ49sDVzC4pv80gb5wqaXBTmfIwvIPzg9jVZ3LQMdV1UGf0y8DmlxEBHYs1Uer2iLGFU-wFhLrVRzmcssdmcWIBzzhkuCvxfx2AA0tEU-O9j64jePnwb1Un5NGCOfKtrCA-NU4yjRPjirY2DEdm/c_6SNKcQDW-MxJuYdulQYUce1Gser8JX3J73EykqD~DKe6TUPee3eAc5'),
 g('Miss Dior Eau de Parfum 香水', '1,645', '玫瑰花香成為你們的聖誕暗號，往後一聞到就想起彼此。', 'https://www.dior.com/en_hk/beauty/products/miss-dior-eau-de-parfum-E000001556.html', 'https://www.dior.com/dw/image/v2/BGXS_PRD/on/demandware.static/-/Sites-master_dior/default/dw4dfba263/Y0000393/Y0000393_E000001556_E01_RHC.jpg?sw=1024'),
]
GW = [  # 老婆
 g('Francfranc Imabari Basic Bath Towel（粉紅色）', '180', '日本今治毛巾柔軟吸水，讓老婆每天洗澡後都有舒服的享受。', 'https://hk.francfranc.net/zh/collections/towel/products/1105170080797', 'https://hk.francfranc.net/cdn/shop/files/1105170080797_d1_1800x1800.jpg?v=1759417861'),
 g('Jo Malone English Pear & Freesia 護手霜', '255', '英國梨香氣配合滋潤配方，讓忙碌的太太雙手也得到呵護。', 'https://www.jomalone.com.hk/en-e-hk/product/25956/131194/bath-body/english-pear-freesia-hand-cream', 'https://www.jomalone.com.hk/media/export/cms/products/1000x1000/jo_sku_L2FS01_1000x1000_0.png'),
 g('Zara Home ORCHIDÉE LUMIÈRE 香薰蠟燭', '259', '蘭花與黑雲呢拿香氣伴老婆享受獨處時光；如果你同時分擔家務，她一定更開心。', 'https://www.zarahome.com/hk/zh-hk/180-%E5%85%8Borchidee-lumiere-%E9%A6%99%E8%96%B0%E8%A0%9F%E7%87%AD-l45493705', 'https://static.zarahome.net//assets/public/6489/0742/288b49b5b687/07415642d086/45493705603-a7/45493705603-a7.jpg?ts=1771231792881&f=auto&w=768&f=auto'),
 g('CABEAU The Neck\'s Evolution S3 頸枕', '418', '兩側加高承托頭部，下次旅行老婆在機上也可以睡得舒服。', 'https://www.fortress.com.hk/zh-hk/product/the-neck-s-evolution-s3-tne-%E9%A0%B8%E6%9E%95/p/BP_13297229?variant=13297229', 'https://medias.fortress.com.hk/publishing/FTRHK-13297229-FRONT-zoom.png?version=1795526711&imageresize=686_686', sale='318'),
 g('iLIVI V10 負離子速乾無葉風筒', '599', '高速摩打令頭髮更快吹乾，讓老婆可以多看半集劇。', 'https://www.fortress.com.hk/zh-hk/product/v10-%E8%B2%A0%E9%9B%A2%E5%AD%90%E9%80%9F%E4%B9%BE%E7%84%A1%E8%91%89-%E9%A2%A8%E7%AD%92/p/BP_13356022?variant=13356014', 'https://medias.fortress.com.hk/publishing/FTRHK-13356014-FRONT-zoom.png?version=1769734605&imageresize=686_686'),
 g('Just Bloom Aurianne 雙色永生玫瑰花盒', '880', '結婚多年也要記得送花。永生玫瑰不用打理，象徵長久的浪漫。', 'https://www.justbloomhk.com/products/aurianne', 'https://www.justbloomhk.com/cdn/shop/files/aurianne-dual-tone-cream-pink-preserved-rose-flower-box-justbloomhk_5ab3e794-7250-4efa-9741-2ecb1d7bc2c1.jpg?v=1753672824&width=1000'),
 g('Ariana Grande × Swarovski 蜻蜓手鐲', '1,850', '漸層彩色水晶點綴造型，讓老婆在聖誕聚會上成為焦點。', 'https://www.swarovski.com/zh_TW-HK/p-M5737400/', 'https://asset.swarovski.com/images/$size_1450/t_swa002/c_scale%2Cdpr_2.0%2Cf_auto%2Cw_913/5737400_ms1/ariana-grande-x-swarovski-%E6%89%8B%E9%90%B2--%E6%B7%B7%E5%90%88%E5%BC%8F%E5%88%87%E5%89%B2--%E8%9C%BB%E8%9C%93--%E6%BC%B8%E5%B1%A4%E8%89%B2--%E9%8D%8D%E7%99%BD%E9%87%91%E8%89%B2-swarovski-5737400.jpg'),
]
BF = [  # 男朋友
 g('Momax 1-Power X 10,000mAh 內置線流動電源', '179', '支援 20W 快充，可同時為三部裝置充電，男朋友以後不用再和你爭用流動電源。', 'https://hk.momax.net/products/1-power-x-battery-pack-10000mah-with-built-in-usb-c-cable', 'https://www.momax.net/cdn/shop/files/IP152_Y_image_01_1500.png?v=1756702375&width=1400'),
 g('Sony WF-C510 真無線藍牙耳機', '599', '送給愛聽歌的男朋友，再附上你為他準備的歌單，最長 11 小時續航。', 'https://www.sony.com.hk/zh/headphones/products/wf-c510?sku=wf-c510-wc-e', 'https://sony.scene7.com/is/image/sonyglobalsolutions/C510_Primary_image_Blue?$S7Product$&fmt=png-alpha', sale='499'),
 g('WPM ZD-10 咖啡研磨機', '800', '男朋友每朝都要喝咖啡？研磨粗幼可調，請他每天多沖一杯給你。', 'https://www.wpmcoffee.com/zh/products/zd-10', 'https://www.wpmcoffee.com/cdn/shop/files/ZD-10_RD_e9ceca9d-d538-4415-8633-76b13e6814ad.jpg?v=1692850305&width=823'),
 g('Casio G-SHOCK DW-5600RL-1 經典方形電子錶', '940', '防震防水的經典方形錶，有型又耐用，男朋友約會遲到再沒有藉口。', 'https://shopcasio.jebsen.com/tc/dw-5600rl-1.html', 'https://shopcasio.jebsen.com/media/catalog/product/cache/cb5ea301e4bd0563ba4fee9356d9c620/d/w/dw-5600rl-1.png'),
 g('Razer BlackWidow V4 X 機械式遊戲鍵盤', '1,049', '為男朋友的打機基地升級，自訂 RGB 燈效比聖誕燈飾更搶眼。', 'https://www.razer.com/hk-en/gaming-keyboards/Razer-BlackWidow-V4-X/RZ03-04700100-R3M1', 'https://assets3.razerzone.com/PLzI2tqn5yvkACwHGHUyJsIV8KU=/1500x1000/https%3A%2F%2Fmedias-p1.phoenix.razer.com%2Fsys-master-phoenix-images-container%2Fh8f%2Fh57%2F9640099217438%2Fblackwidow-v4-black-x-500x500.png', sale='799'),
 g('Yamaha F310 木結他入門套裝', '1,190', '連調音器及入門配件，送給想學結他的男朋友，明年聖誕就等他為你彈一曲。', 'https://www.tomleemusic.com.hk/products/yamaha-f310-acoustic-guitar-package-natural', 'https://www.tomleemusic.com.hk/cdn/shop/products/1558463806-59534600_1_665x665.jpg?v=1623147327'),
 g('Apple Watch SE 3 智能手錶', '1,999', '記錄運動數據及日程，也可以幫他記住你們的紀念日。', 'https://www.apple.com/hk/shop/buy-watch/apple-watch-se', 'https://store.storeimages.cdn-apple.com/1/as-images.apple.com/is/se-case-select-202609-midnight_GEO_HK?wid=5120&hei=3280&fmt=p-jpg&qlt=80&.v=Kzl5VjJlYy8yNE5uZ1M0cU0rKzBvS0o0R2lBNTRjZDA5aExFbzF1UWU1MStCQ0dZeWxHTEpOZkMzb0ZnOEhUV1N4akdjaWsxOXRHMzdmYXdzRTJINmF6d2liSm1jaWN5V1Z1b0xsZXJkanJGMFgweXZYTWFFVXJyZlhaM1l2RTE'),
]
BH = [  # 老公
 g('小米 S301 電動鬚刨', '189', '360 度浮動刀頭貼合面形，實用又不會出錯的男士聖誕禮物。', 'https://www.mi.com/hk/product/xiaomi-electric-shaver-s301/buy/', 'https://i02.appmifile.com/860_item_hk/04/08/2023/69bceb4444c266d557fda5b3f4fae259.png?thumb=1&w=1440&h=1440&f=webp&q=85'),
 g('Moleskine × Kaweco 經典鋼筆', '378', '送給喜歡寫字的老公，書寫流暢穩定，記下腦海中每個想法。', 'https://www.moleskine.com/en-hk/shop/writing-tools/kaweco-x-moleskine/kaweco-classic-collection/fountain-pen-black-8056598854909.html', 'https://www.moleskine.com/dw/image/v2/BFRN_PRD/on/demandware.static/-/Sites-masterCatalog_Moleskine/default/dwb43528d2/images/large-PDP/gtin_8056598854909_01.jpg?sh=1100&sfrm=png'),
 g('Samuel Ashley Robyn 皮革掛頸證件套', '399', '每天上班拍卡都用得着，耐用的皮革配件陪他應付每天的工作。', 'https://samuelashley.com/zh/collections/card-holders/products/robyn-leather-id-badge-holder', 'https://samuelashley.com/cdn/shop/products/A2027-Robyn-Black-Front_900x.jpg?v=1756979133'),
 g('梁蘇記手開縮骨遮', '478', '香港老字號雨傘，三摺設計方便攜帶。老公記得帶遮，也記得接你下班。', 'https://xn--zzvu34dizc.com/collections/%E6%89%8B%E9%96%8B%E7%B8%AE%E9%AA%A8%E9%81%AE/products/%E5%8D%8A%E5%BE%91-22-5%E4%B8%89%E7%B8%AE', 'https://xn--zzvu34dizc.com/cdn/shop/files/LSK0462_1000x.jpg?v=1706594784'),
 g('Nike Structure 26 男子公路跑步鞋', '899', '老公想開始跑步？足弓承托設計讓他跑得更遠，你也可以陪他一起練跑。', 'https://www.nike.com.hk/product/IQ0457-001/detail.htm', 'https://static.nike.com.hk/resources/product/IQ0457-001/IQ0457-001_BL1.png', sale='809'),
 g('OSIM uGun Mini 細界之槍按摩槍', '1,080', '運動後放鬆肌肉，第二天不怕肌肉痠痛。', 'https://www.osim.com.hk/zh-HK/product/category/WIP/uGun-Mini-Pocket-Sized-Massage-Gun', 'https://prod-cdn.omc.osim.com/-/jssmedia/project/osim/osim-pdp/product-key-images/ugun-mini-pocket-sized-massage-gun-grey.png?rev=42f14bef23a74aa2a0e4f75e6613619b', sale='468'),
 g('Yaber T1 Pro 超便攜 180 度旋轉投影機', '1,699', '180 度旋轉投影，把天花板變成銀幕，躺在床上也可以一起看電影。', 'https://www.fortress.com.hk/zh-hk/product/t1-pro-%E8%B6%85%E4%BE%BF%E6%94%9C180%C2%B0-%E6%97%8B%E8%BD%89%E6%8A%95%E5%BD%B1%E6%A9%9F-%E6%8A%95%E5%BD%B1%E6%A9%9F/p/BP_13962428?variant=13962428', 'https://medias.fortress.com.hk/publishing/FTRHK-13962428-FRONT-zoom.png?version=1769662231&imageresize=686_686', sale='1,599'),
]
PK = [  # 父母：餐桌及廚房
 g('Le Creuset 陶瓷花形碟（Shell Pink）', '260', '可放入微波爐的花形碟，媽媽翻熱小菜也像開出一朵花。', 'https://www.lecreuset.com.hk/zh_HK/pdp/flower-plate/SW0211.html?dwvar_SW0211_color=060', 'https://www.lecreuset.com.hk/on/demandware.static/-/Sites-lcapac-master-catalog/default/dwe5d0e64d/common/catalog/product/6/0/60211157770015_02.jpg'),
 g('Nespresso Original「精彩時刻」10 筒粉囊套裝', '512', '100 粒多款口味咖啡粉囊，讓爸媽每天在家享受咖啡店時光。', 'https://www.nespresso.com/hk/zh/order/capsules/original/wo-moments-of-the-day-10-sleeve-assortment-2023', 'https://www.nespresso.com/ecom/medias/sys_master/public/27688815624222/Nespresso-Welcome-Pack-Moments-Box-Sleeve-Cover-2000x2000.png'),
 g('Philips HD9252/81 Essential 健康空氣炸鍋', '1,198', '七款預設烹調模式，操作簡單，下次回家可以一家人一起試新食譜。', 'https://www.philips.com.hk/', 'https://www.yohohongkong.com/_next/image?url=https%3A%2F%2Fwww1.yohohongkong.com%2Fimages%2F202112%2Fgoods_img%2F54260_P_1639367826139.png&w=960&q=100', sale='998'),
]
PH = [  # 父母：起居及放鬆
 g('小米智能直流變頻循環扇', '459', '送風距離長達 10 米，令家中空氣更流通。', 'https://www.mi.com/hk/product/xiaomi-smart-desktop-air-circulation-fan/buy/', 'https://i02.appmifile.com/229_item_hk/19/03/2025/06b0fc9e81d4ca3d484721387bb3a483.png?thumb=1&w=1440&h=1440&f=webp&q=85'),
 g('Philips 600i AC0650/20 智能空氣清新機', '1,098', 'HEPA 濾網過濾微塵，讓長輩在家中享受潔淨空氣。', 'https://www.philips-da.com.hk/zh-hant/products/air-purifier-600i-series-ac065020', 'https://shoplineimg.com/64c71c8369a31200669c73d4/65f020775d69f6001467fa81/800x.webp?source_format=png', sale='888'),
 g('Boneco U200 超聲波加濕器', '1,168', '冬天家中太乾燥？細緻水霧為長輩的家添一點濕潤。', 'https://www.fortress.com.hk/zh-hk/product/bon-u200-%E8%B6%85%E8%81%B2%E6%B3%A2%E5%8A%A0%E6%BF%95%E6%A9%9F/p/BP_11930983?variant=11930983', 'https://medias.fortress.com.hk/publishing/FTRHK-11930983-FRONT-zoom.png?version=1769530551&imageresize=686_686', sale='998'),
 g('OSIM uCozy V2 手暖暖枕（OS-2261）', '1,380', '仿人手揉捏兼溫感熱敷，長輩一邊看電視一邊放鬆肩頸。使用前請留意長輩的身體狀況。', 'https://www.osim.com.hk/product/category/Portable-Small-Massagers/uCozy-V2-Neck-Shoulders-Massager', 'https://prod-cdn.omc.osim.com/-/jssmedia/project/osim/osim-pdp/product-key-images/ucozy-v2-neck-shoulders-massager.png?rev=23ff0fa258bf4dc988c6337ae2dc4699'),
]
KD = [
 g('新雅《我們的身體》互動翻翻書', '188', '小朋友每天問「為甚麼」？超過 20 個互動機關，讓爸媽輕鬆解答身體知識。', 'https://www.sunyabookclub.com.hk/', 'https://sunya-prod-pub.oss-cn-hongkong.aliyuncs.com/prod/9789620870378/9789620870378_bc_01.jpg', sale='169.2'),
 g('LEGO Technic Lamborghini Revuelto 超級跑車', '1,399', '和小車迷一起砌出可用手機遙控的跑車，適合 10 歲左右喜歡動手的小朋友。', 'https://lego.kidslandgroup.com/zh-hant/products/lamborghini-revuelto-super-sports-car', 'https://shoplineimg.com/5e749cfc65b7fe00122e1bdd/68806bf057f7e5000c4ddc2d/800x.webp?source_format=jpg', sale='1,329'),
]
TN = [
 g('DOMYOS 2kg–10kg 可調節鑄鐵啞鈴套裝', '299', '支持升中後投入運動的孩子打好基礎。建議在教練指導下循序漸進訓練。', 'https://www.decathlon.com.hk/p/2kg-10kg-%E5%8F%AF%E8%AA%BF%E7%AF%80%E9%91%84%E9%90%B5%E5%95%9E%E9%88%B4%E5%A5%97%E8%A3%9D-domyos-8600004.html', 'https://contents.mediadecathlon.com/p2330120/k$dc87bb8823423b507fd0af43709e2e00/2kg-10kg-%E5%8F%AF%E8%AA%BF%E7%AF%80%E9%91%84%E9%90%B5%E5%95%9E%E9%88%B4%E5%A5%97%E8%A3%9D-domyos-8600004.jpg?f=768x0&format=auto'),
 g('YASHICA MF-2 Camera Super DX 菲林相機', '899', '內置閃光燈，讓孩子做派對攝影師，沖曬後才揭曉驚喜。', 'https://www.yashica.com/product-page/yashica-mf-2-camera-super-dx', 'https://static.wixstatic.com/media/44cf9f_b0492824c3ff44dbbee69bab7677f7db~mv2.webp/v1/fill/w_623,h_623,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/44cf9f_b0492824c3ff44dbbee69bab7677f7db~mv2.webp'),
]
FR = [  # 朋友
 g('LUSH Dirty 香水膏', '160', '薄荷與檀香香氣，小巧方便隨身攜帶，送給文青好友隨時補香。', 'https://www.lush.com/hk/zh_hk/p/dirty-solidperfume', 'https://www.lush.com/cdn-cgi/image/width=384,f=auto/https://unicorn.lush.com/media/thumbnails/products/dirty_solid_perfume_pack_11g_2024_cdc2d5c9_thumbnail_4096.png'),
 g('CASETiFY 背帶與掛繩（Black/Gold 6mm）', '279', '可調長度背帶，送給經常找不到手機的朋友。', 'https://www.casetify.com/zh_HK/product/rope-cross-body-strap', 'https://cdn-stamplib.casetify.com/cms/image/111652f38335e2ceb7f32727c570975c.png'),
 g('卡坦島 CATAN 基礎中文版桌遊', '320', '送桌遊順便約定下次聚會，遊戲策略隨時考驗大家的友情。', 'https://shop.capstone.hk/products/catan-chi-ver', 'https://shoplineimg.com/58a2ff7159d5240cd200049b/6094fedaa67490001475a636/800x.webp?source_format=png'),
 g('RUFFWEAR Front Range 狗狗胸背帶', '469', '四點可調節，柔軟舒適，給朋友的毛孩換新裝。', 'https://feroxoutdoor.com.hk/products/ruffwear-front-range-harness', 'https://feroxoutdoor.com.hk/cdn/shop/files/30503_Front-Range-Harness-Spring-Mountains_TOP_STUDIO.png?v=1706316785&width=990', sale='422'),
 g('PETKIT Eversweet Max 無線智能飲水機', '859', '貓狗的私人水吧，手機 App 記錄飲水習慣，讓養寵物的朋友更放心。', None, 'https://www.yohohongkong.com/_next/image?url=https%3A%2F%2Fwww1.yohohongkong.com%2Fimages%2F202407%2Fgoods_img%2F148022_P_1720639017133.png&w=960&q=100'),
 g('Kodak PIXPRO FZ55 輕便數碼相機', '1,200', '五倍光學變焦，記錄每次聚會的開心時刻。', 'https://www.fortress.com.hk/zh-hk/product/pixpro-fz55-%E8%BC%95%E4%BE%BF%E7%9B%B8%E6%A9%9F/p/BP_13591971?variant=13591971', 'https://medias.fortress.com.hk/publishing/FTRHK-13591971-FRONT-zoom.png?version=1769694685&imageresize=686_686', sale='1,050'),
 g('Samsonite BE-HER 女士背囊', '1,680', '好友轉新工作？多格收納背囊陪她展開人生新一頁。', 'https://www.samsonite.com.hk/en/be-her/backpack-s/ss-144370-1041.html', 'https://www.samsonite.com.hk/dw/image/v2/AAWQ_PRD/on/demandware.static/-/Sites-Samsonite/default/dwb740b658/images/be-her-backpack/hi-res/144370_1041_hi-res_FRONT34_1.JPG?sw=900&sh=1350'),
]
CW = [  # 同事
 g('Moleskine 經典筆記本', '178', '附書籤的經典筆記本，讓喜歡計劃的同事記下新一年的工作大計。', 'https://www.moleskine.com/zh-hk/', 'https://www.moleskine.com/dw/image/v2/BFRN_PRD/on/demandware.static/-/Sites-masterCatalog_Moleskine/default/dw070d7109/images/large-PDP/gtin_8051272892734_01.jpg?sh=1100&sfrm=png'),
 g('Logitech LIFT 人體工學垂直滑鼠', '599', '57 度垂直握持設計，讓每天處理大量電郵的同事手腕更輕鬆。', 'https://www.logitechclub.com/', 'https://www.logitechclub.com/cdn/shop/products/logitech-lift-vertical-mouse-graphite-front-view..jpg?v=1779777887&width=1220', sale='339'),
 g('Jo Malone London English Pear & Freesia 擴香組合', '815', '香氣持續數個月，讓同事下班後享受私人香氛時光。適合團隊合送或特別致謝。', 'https://www.jomalone.com.hk/en-e-HK/product/25969/25850/home-collection/english-pear-freesia-scent-surroundtm-diffuser', 'https://www.jomalone.com.hk/media/export/cms/products/1000x1000/jo_sku_L3AL01_1000x1000_0.png'),
 g('Sony ULT FIELD 3 可攜式無線喇叭', '1,399', '送給公司負責籌備聚會的同事，最長 24 小時續航，下次聚會玩通宵也可以。適合團隊合送。', 'https://www.sony.com.hk/en/wireless-speakers/products/ult-field-3', 'https://sony.scene7.com/is/image/sonyglobalsolutions/Primary-image_black?$S7Product$&fmt=png-alpha'),
]
assert sum(map(len, [GF, GW, BF, BH, PK, PH, KD, TN, FR, CW])) == 50

FAQ = [
 ('聖誕禮物送甚麼好？2026 年有哪些實用聖誕禮物推薦？', '2026 年實用的聖誕禮物包括藍牙耳機、智能手錶、流動電源、香氛用品、美容家電及生活小家電。選購前先考慮收禮人的興趣、生活習慣及預算，再挑選合適的品牌及款式，避免單純追潮流。'),
 ('聖誕禮物女生送甚麼好？', '女生聖誕禮物可從美妝、香水、首飾及美髮用品入手，例如潤色護唇膏、眼影、吊墜項鍊或直髮器。如果不肯定對方用甚麼牌子，香氛護手霜及永生花盒都是不容易出錯的選擇。'),
 ('聖誕禮物男生送甚麼好？', '男生聖誕禮物以實用科技及興趣用品最受歡迎，例如流動電源、藍牙耳機、手錶、機械鍵盤及咖啡用品。預算較高可考慮智能手錶或投影機。'),
 ('情侶之間送甚麼實用的禮物比較好？', '可選擇對方日常經常使用的用品，例如耳機、手錶、護膚品、銀包及美髮用品。想增加共同回憶，可考慮家用投影機、桌遊、雙人工作坊或一起安排聖誕聚餐。'),
 ('男朋友甚麼都不缺，要送甚麼？', '可以送一次體驗、升級版日常用品或有紀念價值的禮物，例如安排一場私人電影之夜、送他喜歡的咖啡器材，或親手製作記錄兩人回憶的相簿。重點是心意及對方的喜好，而不是價錢。'),
 ('送父母及長輩聖誕禮物要注意甚麼？', '優先考慮使用方便、實際需要及家居空間，例如簡單易用的家電、咖啡用品或餐具。按摩器等產品要留意使用限制及長輩的身體狀況。如果父母甚麼都不缺，安排一頓家庭聚餐也是一份窩心的禮物。'),
 ('10 歲小朋友聖誕禮物有甚麼推薦？', '10 歲左右的小朋友可考慮符合年齡標示的 LEGO Technic 積木、兒童科普讀物或其他興趣用品。選購時留意產品適用年齡，再配合孩子的興趣及能力。'),
 ('送同事聖誕禮物有甚麼禁忌？', '避免過分私人、價錢過高或可能令對方尷尬的禮物，並留意公司收受禮物的政策。一般同事可選筆記本等實用辦公用品；千元級的電子產品及香氛較適合團隊合送或特別致謝。'),
]

def section_cta(t, href, label, img): return xcta(t, href, label, img)
BODY = f'''<div class="aoq">
<p class="lead">2026 年<strong>聖誕禮物</strong>送甚麼好？男朋友可以送科技潮物，女朋友適合香水首飾，父母及長輩可送小家電，朋友及同事則可選辦公室小物。還未有頭緒的話，不妨從對方的生活細節入手。</p>
<p>Kitchen AO 小編精選 50 款<strong>聖誕禮物推薦</strong>，涵蓋 HK$100 至 HK$2,000 預算，由實用電子產品、香氛美妝到居家好物，按女生、男生、父母、小朋友、朋友及同事分類，無論送給誰，都可以找到令對方會心微笑的選擇。</p>
{budget_tags([('HK$100–299',['流動電源','電動鬚刨','護手霜','睡眠面膜','兒童繪本','香水膏']),('HK$300–599',['藍牙耳機','眼影','桌遊','人體工學滑鼠','鋼筆','風筒']),('HK$600–1,099',['機械鍵盤','跑鞋','首飾','咖啡研磨機','永生花盒']),('HK$1,100–2,000',['智能手錶','投影機','皮夾','按摩器','香水','數碼相機'])])}
<p class="note gnote">本文價錢為各品牌網站參考價，資料於 2026 年 12 月核對，實際售價、優惠及存貨以商戶公布為準。</p>

{eb("FOR HER · 女生")}
<h2 id="women">聖誕禮物女生推薦：女朋友及老婆的心意之選</h2>
<p>女生最想收到甚麼禮物？比起一個名牌手袋，她常用的唇膏顏色、喜歡的香氣，往往更能打動她。注重打扮的女生，可以考慮首飾、皮具或美容家電；忙碌的太太，可能更想要一段舒服的 me time。</p>
<h3 class="grp" id="gf">女朋友聖誕禮物：美妝、首飾及香水</h3>
{G(GF)}
<h3 class="grp" id="wife">老婆聖誕禮物：讓太太享受 Me Time 的好物</h3>
{G(GW)}
{xcta('送完禮物，聖誕夜不想留在廚房？約幾對好友開個聖誕派對，美食交給 Kitchen AO，熱食保溫送到家中，留下時間拆禮物。', '/catering/christmas/', '查看聖誕派對到會套餐', '2026/11/2026-XMAS-IG-10-600x750.jpg')}

{eb("FOR HIM · 男生")}
<h2 id="men">聖誕禮物男生推薦：男朋友、老公及男士禮物</h2>
<p>男生最想收到甚麼禮物？有人收到新耳機會興奮一整晚，有人對手錶設計研究得津津有味，亦有人最享受親手沖一杯咖啡。想想對方的興趣，靈感自然出現。</p>
<h3 class="grp" id="bf">男朋友聖誕禮物：科技、咖啡及音樂</h3>
{G(BF)}
<h3 class="grp" id="husband">老公聖誕禮物：成熟男士的品味升級</h3>
<p>結婚多年，問老公想要甚麼禮物，他多數只會說「不用買了」。但看看他的舊鬚刨、穿了幾年的跑鞋，送禮靈感其實就在眼前。</p>
{G(BH)}
{xcta('聖誕聚會想有份量十足的主菜？聖誕寶藏箱煙燻慢煮美國牛翼板肉，以復古寶箱原箱送上，開箱一刻就是驚喜。', '/product-category/christmas-party-catering-set/treasure-box-beef/', '查看聖誕寶藏箱', '2026/11/2026-XMAS-IG-11-600x750.jpg')}

{eb("FOR FAMILY · 父母及長輩")}
<h2 id="parents">父母及長輩聖誕禮物：照顧起居及家居舒適</h2>
<p>問爸媽想收到甚麼聖誕禮物，他們多數只會說「你有空回家吃飯就夠」。既然他們着重的不是價錢，不如從生活習慣出發，選擇方便操作、容易融入日常的家居用品。</p>
<h3 class="grp" id="kitchen">送爸媽的餐桌好物及廚房小家電</h3>
{G(PK)}
<h3 class="grp" id="home">照顧長輩起居：舒適家居及放鬆身心</h3>
{G(PH)}
{xcta('送完禮物，又要爸媽煮十幾人的聖誕飯？今個聖誕換你做東。原隻黃油雞聖誕套餐 5 至 16 人都有，三代同堂吃得開心。', '/product-category/christmas-party-catering-set/golden-roast-chicken/', '查看原隻黃油雞聖誕套餐', '2026/11/2026-XMAS-IG-10-600x750.jpg')}

{eb("FOR KIDS · 小朋友")}
<h2 id="kids">小朋友及中學生聖誕禮物：由閱讀、積木到興趣發展</h2>
<p>小朋友拆禮物時的興奮表情，總是節日最可愛的畫面。每個年齡階段的興趣及能力都不一樣，選一份可以陪伴孩子探索世界的禮物。</p>
<h3 class="grp" id="child">兒童聖誕禮物：閱讀及積木</h3>
{G(KD)}
<h3 class="grp" id="teen">中學生聖誕禮物：運動及攝影</h3>
{G(TN)}
{xcta('約其他家庭一起開親子聖誕派對？兒童套餐份量剛好、小朋友容易入口，大人小朋友都可以盡興。', '/product-category/party/children/', '查看兒童派對套餐', '2023/10/202308-KIDS-thumbnail_%E5%B7%A5%E4%BD%9C%E5%8D%80%E5%9F%9F-1-300x300.jpg')}

{eb("FOR FRIENDS · 朋友及同事")}
<h2 id="friends">朋友及同事聖誕禮物：實用又得體</h2>
<p>好朋友在人生路上互相扶持，工作上的好拍檔則與你並肩作戰。今年送份禮物，多謝他們這一年的照顧。</p>
<h3 class="grp" id="friend">朋友聖誕禮物：文青小物到毛孩用品</h3>
{G(FR)}
<h3 class="grp" id="colleague">同事聖誕禮物：陪伴工作日常</h3>
{G(CW)}
<p>如果公司聖誕派對玩抽籤式交換禮物，不知道誰會收到你的禮物，可以參考 HK$100 至 HK$500 的<a href="{U}/blog/christmas-gift-exchange-ideas/" {IN}>聖誕交換禮物推薦</a>。</p>
{xcta('十幾位同事開派對，還是全公司過百人慶祝？Kitchen AO 聖誕到會由 5 至 100 人以上都有，可提供正式報價及收據。', '/corporate-catering-hk/', '查看公司聖誕派對到會', '2026/11/catering-hongkong-corporate-opt.jpg')}

{eb("GIFT TIPS · 送禮貼士")}
<h2 id="nothing">甚麼都不缺的人送甚麼？比名牌更難忘的禮物</h2>
<p>最難送禮的，未必是要求高的人，而是你覺得他已經甚麼都有。遇上甚麼都不缺的男朋友、父母或朋友，不妨從體驗、情感價值及日常用品升級入手：</p>
{tiles([('exp','體驗型禮物','一起參加陶藝工作坊、調香體驗或一次小旅行，相處的快樂比禮物本身更值得記住。',False),
 ('cup','高質消耗品','知道對方愛喝的咖啡豆或常用的護膚品？送他這些消耗品，一定用得着，也令他感到你記得他的習慣。',False),
 ('up','升級日常用品','老公每天用的鬚刨、爸爸用了多年的風筒，換上新的用品，也換上新的使用體驗。',False),
 ('pen','手作禮物','一張手寫感謝卡、一件刻上名字的小物，有時比昂貴禮物更貴重。',False),
 ('din','一場聖誕聚餐','對方甚麼都不缺，可能只缺一班和他好好吃飯的人。訂一份<a href="'+U+'/catering/christmas/" '+IN+'>聖誕到會套餐</a>，笑聲及回憶由大家負責。',True)])}
<p>禮物準備好，聖誕食物也可以參考<a href="{U}/blog/christmas-food-hong-kong/" {IN}>聖誕小食及派對食物推介</a>；想比較酒店火雞，可參考<a href="{U}/blog/hotel-christmas-turkey-hong-kong/" {IN}>酒店到會比較</a>。</p>
<div class="cta"><a href="{U}/catering/christmas/" {IN}>查看聖誕到會套餐 ›</a><a class="o" href="https://wa.me/85269011987" {IN}>WhatsApp 查詢</a></div>

{eb("FAQ · 常見問題")}
<h2 id="faq">聖誕禮物推薦常見問題</h2>
{faq_html(FAQ)}
<p class="src">資料於 2026 年 12 月 13 日整理。產品價錢、優惠及存貨以各品牌及商戶最新公布為準。</p>
</div>
'''
TOC = [('pt', '第一部分', '按對象選禮'), ('women', '01', '女生：女朋友及老婆'), ('men', '02', '男生：男朋友及老公'), ('parents', '03', '父母及長輩'),
       ('kids', '04', '小朋友及中學生'), ('friends', '05', '朋友及同事'),
       ('pt', '第二部分', '送禮貼士'), ('nothing', '06', '甚麼都不缺的人'), ('faq', '07', '常見問題')]

import re as _r, html as _h
def _pick(sub):
    for c in (GF+GW+BF+BH+PK+PH+KD+TN+FR+CW):
        if sub in c:
            m=_r.search(r'<img src="([^"]+)"',c); return _h.unescape(m.group(1))
    raise SystemExit('no img '+sub)
PRODS=[(_pick(a),b) for a,b in [('Miss Dior', '女朋友'), ('Apple Watch', '男朋友'), ('LEGO', '小朋友'), ('Pandora', '老婆'), ('WF-C510', '情侶'), ('Le Creuset', '父母')]]
KV = dict(html=gkv('CHRISTMAS GIFT GUIDE 2026', '聖誕禮物推薦', '送禮指南', '50', '款實用聖誕禮物', ['女生', '男生', '父母', '小朋友', '同事'], 'red', '2026 聖誕禮物推薦：50 款實用聖誕禮物送禮指南', products=PRODS))
OUT = os.path.join(HERE, 'christmas-gift-ideas-hong-kong-BLOG-WORDPRESS.html')
import re as _re
_M=[('women','聖誕禮物女生推薦',14,'FOR HER'),('men','聖誕禮物男生推薦',14,'FOR HIM'),('parents','父母及長輩聖誕禮物',7,'FOR FAMILY'),('kids','小朋友聖誕禮物',4,'FOR KIDS'),('friends','朋友及同事聖誕禮物',11,'FOR FRIENDS')]
_pos=[BODY.index(f'<p class="eb2">', BODY.index(f'{t} · ')-400) for *_,t in _M]
_pos=[BODY.rindex('<p class="eb2">',0,BODY.index(t+' · ')+1) for *_,t in _M]
_end=BODY.rindex('<p class="eb2">',0,BODY.index('GIFT TIPS · '))
_parts=[BODY[_pos[k]:(_pos[k+1] if k+1<len(_pos) else _end)] for k in range(len(_M))]
BODY=BODY[:_pos[0]]+tabs([(k,l,n,p) for (k,l,n,_),p in zip(_M,_parts)])+'\n'+BODY[_end:]
wrap(OUT, KV, TOC, BODY, FAQ, '2026-12-13', 10)
mockup(OUT, os.path.join(HERE, 'christmas-gift-ideas-hong-kong-mockup.html'), '2026 聖誕禮物推薦：50 款實用聖誕禮物，按對象及預算選禮（情侶、家人、朋友、同事）')
