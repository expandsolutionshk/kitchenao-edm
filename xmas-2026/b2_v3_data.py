# -*- coding: utf-8 -*-
"""B2 v3：香港可訂購聖誕美食推介（整合自 B2-聖誕食物outline.docx，已移除指定商戶）"""
import html
def M(n, shop, price, desc, url, im, sale='', src='', addr='', note=''):
    return dict(n=n, shop=shop, price=price, sale=sale, desc=desc, url=url, im=im, src=src, addr=addr, note=note)
HK_SNK = [M('百花釀蟹鉗', '權發小廚', '$30／隻', '兩餸飯店也走進聖誕餐單！將中式飲宴主角金黃百花蟹鉗納入聖誕餐單，拎起就食得。', 'https://www.facebook.com/kuenfat.restaurant/', 'https://expandsolutionshk.github.io/kitchenao-edm/xmas-2026/img/kuenfat-crab-claw.jpg', src='權發小廚 Facebook')]
HK_SAL = [M('RF1 日式炙燒美國頂級牛肉沙律', 'RF1 SOZAI（city’super neighbourhood）', '$528／約 1 公斤', '炙燒牛肉配薯仔及翠綠沙律菜，再淋上蒜蓉沙律汁，讓肉食控也忍不住向前菜伸筷子。', 'https://southside.citysuper.com.hk/zh/collections/rf1/products/a05-rf1-japanese-seared-prime-us-beef-salad', 'https://southside.citysuper.com.hk/cdn/shop/files/ALaCarte_A05_1800x1800.jpg?v=1793981380'),
          M('青木瓜絲沙律（Som Tum）', '泰誇張 Thai Zab Verr', '$88 起', '爽脆青木瓜絲帶來泰式酸辣滋味，清新開胃；配搭聖誕烤肉與炸物，讓美食更有層次。', 'https://thaizabverr.oddle.me/zh_HK?productId=8a818e4782ebf2b00182ecd55a8b6302', 'https://s3-ap-southeast-1.amazonaws.com/v3-live.image.oddle.me/product/201SomTumgreenPapayasaladfb0f02.jpg', addr='西環石塘咀德輔道西 390A 號地舖', note='只限送貨至香港島或門市自取')]
HK_MAIN = [M('原隻燒火雞（配紅酒汁及金巴利醬）', '大家樂', '$979', '原隻火雞一上桌，聖誕電影畫面立即成真！紅酒汁與酸甜金巴利醬，讓切肉一刻更添儀式感。', 'https://www.eatcdc.com/order/store/520200324464640/mode/takeaway/item/f1aaefdf-e21f-4644-8f1d-09b2b599a510', 'https://content.aigens.com/image/R-d97kBkVvPM9unfBiC39YCr6tiDH-BNVi9O8nhmCtE=w512.jpg', '$699'),
           M('香料蜜餞烤火腿', '香港 W 酒店', '$2,888（8-10 人份量）', '另一聖誕主角！香料蜜餞烤火腿帶着歐陸節慶風情，鹹甜肉香值得一家人慢慢分享。', 'https://www.whongkong-shop.com/zh/spiced-honey-bonein-gammon-ham', 'https://expandsolutionshk.github.io/kitchenao-edm/xmas-2026/img/w-hotel-gammon-ham.jpg'),
           M('地下石爐燒鵝（全隻，可自行翻熱）', '季季紅', '$418', '港式聖誕美食也能有柴火香！以地下石爐燒製的原隻燒鵝，回家翻熱便可與家人分享。', 'https://www.redseasons.com.hk/product/%E5%9C%B0%E4%B8%8B%E7%9F%B3%E7%88%90%E7%87%92%E9%B5%9D-%E5%85%A8%E9%9A%BB-%E5%8F%AF%E8%87%AA%E8%A1%8C%E7%BF%BB%E7%86%B1/', 'https://www.redseasons.com.hk/wp-content/uploads/2022/02/product_6064427ef29f8.jpg', addr='屯門藍地大街 1 號', note='訂購滿 $1,200 即享免基本運費')]
HK_PAS = [M('海膽海鮮金蒜炒飯', 'AEON', '$266', '逛日式超市也能為聖誕餐桌尋寶，海膽、海鮮與金蒜齊聚炒飯，好食到食多幾碗。', 'https://www.aeoncity.com.hk/party_zh/020818969.html', 'https://www.aeoncity.com.hk/media/catalog/product/cache/2e2ed87a4d38688fd6d0f7ddfe358ad5/0/2/020818969.png', '$212'),
          M('澳洲菠菜苗、蟹肉、芝士意大利燉飯', '皇家太平洋酒店', '$158', '蟹肉的鮮甜、菠菜苗的清新與芝士的濃香，意大利燉飯也能為主菜獨當一面。', 'https://dining.royalpacific.com.hk/tc/gourmet-takeaway-and-delivery-pierside-alc/', 'https://dining.royalpacific.com.hk/assets/upload/371/risotto-6989aed78f73b.jpeg', '$142.2')]
HK_KID = [M('自選兒童意粉（Kids Pasta）', 'California Pizza Kitchen（CPK）', '$200（兩磅）', '小食客也有專屬主食！兩磅兒童意粉可選肉醬、番茄汁或忌廉汁，讓孩子自己揀心水口味。', 'https://www.cpk.com.hk/online-ordering-catering', 'https://static.wixstatic.com/media/cc8696_5e3dd8c5556b4f5ca1d878f39bb803ac~mv2.jpg')]
HK_CAKE = [M('經典意大利聖誕麵包（Classic Panettone）', '香港文華東方酒店', '$388', '不靠厚厚忌廉搶鏡，名酒店的經典意式甜麵包以蓬鬆質感取勝，切一片配熱茶，慢慢享受冬日下午。', 'https://hongkong.mandarinorientalshop.com/collections/christmas-cakes', 'https://hongkong.mandarinorientalshop.com/cdn/shop/files/ClassicPanettone_2048x.png?v=1795081785', '$349.2（網店早鳥價，適用條件以結帳為準）'),
           M('聖誕奇緣（12cm）士多啤梨忌廉蛋糕', 'A-1 Bakery', '$188', '紅彤彤士多啤梨遇上雪白忌廉，光看色彩已夠應節；喜歡清甜果香的朋友，吃過烤肉仍想留一口。', 'https://clickandcollect.a-1bakery.com.hk/zh_HK/item/detail.html?code=C089030123', 'https://clickandcollect.a-1bakery.com.hk/files/images/item/208925_10_normal.jpg', '$165.4（早鳥價）'),
           M('開心果夢幻聖誕樹', '東海堂', '$269', '今年就把聖誕樹搬到甜品桌！三重開心果風味配草莓紅桑子果香，既有堅果濃香也有清新酸甜。', 'https://www.aromebakery.com.hk/index.php/tc/category/xmas2026/PistachioChristmasDreamTree', 'https://cdn.aromebakery.com.hk/public/Product/_6af3da8ab7bf1.jpg')]
HK_SWEET = [M('聖誕薑餅人', 'The Forest Bakery 森林麵包', '$32', '本地餅店的薑餅人由師傅逐片畫上表情，香料曲奇既能充當甜品，也是送給小朋友的可愛伴手禮。', 'https://www.theforestbakery.com/products/xmas-gingerbreadman', 'https://shoplineimg.com/68d60ef7419cfe0055e8e2ce/6911a376faab3100120dc457/800x.webp?source_format=jpg'),
            M('五件泡芙禮盒', '西樹泡芙 Chez Choux', '$93', '食完肉食想轉一轉口味？酥脆泡芙藏着特濃吉士、朱古力及忌廉內餡，為冬日派對加添甜甜滋味。', 'https://chezchoux.com.hk/zh/#/products/88', 'https://ddp-public.s3-ap-southeast-1.amazonaws.com/ecom/dev/public/media/catalog/product/PUFF0015/3a61b9c5-aca0-4e4a-9f94-1e690f8a85bc.jpeg'),
            M('聖誕芝士撻禮盒', 'Bubble Bu Cakery', '$438（12 件）', '聖誕帽、薑餅人與聖誕樹都化身芝士撻，抹茶、開心果、泰式奶茶等口味讓甜品桌熱鬧起來。', 'https://bubblebucakery.com/product/christmas-gift-box-12/', 'https://i0.wp.com/bubblebucakery.com/wp-content/uploads/2026/11/bubble-bu-cakery-2026-christmas-box-8.jpg?resize=1147%2C1536&ssl=1')]
HK_CUP = [M('聖誕 Cupcake', 'Bakebae', '$400', '不用從打蛋開始忙一輪，現成可愛的聖誕小蛋糕給客人一人一款，不用爭。', 'https://bakebae.shoplineapp.com/products/%E8%81%96%E8%AA%95cupcake', 'https://shoplineimg.com/66437d1ff0a22e0073a6eebf/6901a837f0caca000ae053d6/800x.webp?source_format=jpg', '$380（網店顯示優惠）'),
          M('Christmassy Cupcakes', 'BOW Artisan Cakery', '$340（12 件）', '節日造型杯子蛋糕排成一列，像一棵棵的聖誕樹，成為大家爭相打卡的甜品。', 'https://dessertswithabow.com/collections/christmas/products/christmassy-cupcakes', 'https://dessertswithabow.com/cdn/shop/products/xmassy_mini_530x@2x.jpg?v=1639196659'),
          M('Christmas Snowflake Mini Cupcakes（24 件）', 'Patisserie Jane', '$588', '雪花飄進迷你蛋糕，一盒 24 件，適合多人聯歡，無須逐份切開，大家可趁遊戲空檔隨手拿一件。', 'https://www.patisseriejane.com/en/products/christmas-mini-cupcakes', 'https://shoplineimg.com/644837bbc5a3610089c4903f/6b0393fd6f0e9f00164b88f0/800x.webp?source_format=jpeg', '$438（網店早鳥價）')]
HK_CHOC = [M('聖誕倒數巧克力日曆', 'Venchi', '$270', '意大利 Venchi 聖誕朱古力把 24 天倒數藏進小格子，派對上輪流揭開驚喜，誰說日曆不能吃？', 'https://hk.venchi.com/zh/products/christmas-advent-calendar-vintage-dream', 'https://hk.venchi.com/cdn/shop/files/f8cae8cccfdd78e13755b569ca129949a025040b_107333_000_001.jpg?v=1795896007&width=960'),
           M('Christmas Chocolate Cracker', 'agnès b. CAFÉ', '$98', 'agnès b. 聖誕朱古力以拉炮式包裝帶來法式玩味，既能裝飾餐桌，也是朋友散場時的小小驚喜。', 'https://cafefleuriste.agnesb.com.hk/collections/sweet-treats/products/snowflake-ornament-copy', 'https://cafefleuriste.agnesb.com.hk/cdn/shop/files/DSC00352.jpg?crop=center&height=1080&v=1793005778&width=1080'),
           M('The Good Brownie', 'The Good Cake', '$290 起', '香港社企品牌炮製的濃郁布朗尼，可選 20 件小方塊或 10 件大份裝，再分給朋友，朱古力控不用爭最後一件。', 'https://www.thegoodcake.org/the-good-cake-stand/p/thegoodbrownie', 'https://images.squarespace-cdn.com/content/v1/595b0e602e69cfe1471a8eee/1565714990665-SSGGSALK00080EGR9C42/tgc_brownie.jpg?format=1000w')]
HK_MAC = [M('聖誕節慶馬卡龍（6 個）', 'Schoggi Meier', '$168', '本地手工朱古力品牌亦有節日馬卡龍，六件小巧甜點最適合在曲奇與蛋糕之間添上一抹法式色彩。', 'https://www.schoggimeier.com.hk/tc/product/%e8%81%96%e8%aa%95%e7%af%80%e6%85%b6%e9%a6%ac%e5%8d%a1%e9%be%8d6%e5%80%8b/', 'https://www.schoggimeier.com.hk/wp-content/uploads/2026/10/Festive-Holiday-Macaron-website-photo.jpg'),
          M('Macaron Gift Box（6 件）', 'Paul Lafayet', '$158', '由經典果香到堅果口味，法式餅店的繽紛馬卡龍適合自由配搭餐桌色調，細細一件也能吃出層次。', 'https://www.paullafayet.com/zh-hant/collections/macaron-gift-boxes/products/macaron-gift-box-6pcs', 'https://www.paullafayet.com/cdn/shop/products/MacaronGiftBoxes6pc-Traditional_206dd138-6e39-41be-954a-664268af40a6_1800x1800.jpg?v=1722587177'),
          M('聖誕節版本馬卡龍禮盒（8 件）', 'March Cake', '$240（預訂價）', '屯門手工蛋糕店將節日氣氛濃縮成八件馬卡龍，小巧禮盒既能放在甜品桌，也適合送給知心好友。', 'https://www.marchcake.com/en/product-page/%E8%81%96%E8%AA%95%E7%AF%80%E7%89%88%E6%9C%AC%E9%A6%AC%E5%8D%A1%E9%BE%8D%E7%A6%AE%E7%9B%92-%E5%85%AB%E4%BB%B6', 'https://static.wixstatic.com/media/d75341_c117ea6abb8f423a8f53e94995fc3951~mv2.jpg/v1/fill/w_699,h_707,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/d75341_c117ea6abb8f423a8f53e94995fc3951~mv2.jpg')]

def hk(items, label='編輯單點推介'):
    """媒體式介紹：標題、文字、大圖、圖片來源、商戶資料（參考 weekendhk 寫法）"""
    multi = len(items) > 1
    out = f'<p class="sub{" sw" if multi else ""}">{label}</p><div class="hk-list{"" if multi else " one"}">'
    for i in items:
        if i['im']:
            ph = (f'<figure class="hk-fig"><img src="{html.escape(i["im"])}" alt="{html.escape(i["n"])}｜{html.escape(i["shop"])}" loading="lazy" referrerpolicy="no-referrer">'
                  f'<figcaption>（圖片來源：{i.get("src") or i["shop"]}）</figcaption></figure>')
        else:
            ph = '<figure class="hk-fig"><span class="hk-noimg">相片待補（需商戶授權）</span><figcaption>（圖片來源：待補）</figcaption></figure>'
        pr = (f'原價 {i["price"]}｜優惠價 <b>{i["sale"]}</b>' if i['sale'] else f'<b>{i["price"]}</b>')
        out += (f'<article class="hk"><h4>{i["n"]}</h4><p class="hk-d">{i["desc"]}</p>{ph}'
                f'<ul class="hk-info"><li><span>商戶：</span>{i["shop"]}</li><li><span>價錢：</span>{pr}</li>'
                + (f'<li><span>地址：</span>{i["addr"]}</li>' if i.get('addr') else '') + (f'<li><span>備註：</span>{i["note"]}</li>' if i.get('note') else '')
                + f'<li><span>訂購：</span><a href="{html.escape(i["url"])}" target="_blank" rel="nofollow noopener">{"前往商戶 Facebook 專頁" if "facebook.com" in i["url"] else "按此前往商戶網站"}</a></li></ul></article>')
    return out + '</div>'

def aocta(k, t, d, btn, href='#', im=''):
    pic = f'<img src="{im}" alt="{t}" loading="lazy">' if im else ''
    cls = 'todo' if href == '#' else ''
    return (f'<div class="aoc{" has-im" if im else ""}">{pic}<div><small>KITCHEN AO｜{k}</small><b>{t}</b><p>{d}</p>'
            f'<a class="{cls}" href="{href}">{btn}</a></div></div>')

HK_CSS = '''
.hk-list{margin:6px 0 26px}
.hk{padding:0 0 22px;margin:0 0 22px;border-bottom:1px dashed #E2D6BC}
.hk:last-child{border-bottom:0;margin-bottom:0}
.hk h4{margin:0 0 8px;font-size:19px;color:#1A1A1A;font-weight:800;padding-left:12px;border-left:4px solid #C8A24A;line-height:1.4}
.hk-d{margin:0 0 12px!important;font-size:16px;line-height:1.9;color:#3f3a33}
.hk-fig{margin:0 0 12px;max-width:500px}
.hk-fig img{display:block;width:100%;height:auto;max-height:520px;object-fit:cover;margin:0 auto;border-radius:6px;background:#F5EFE2}
.hk-fig figcaption{margin-top:6px;font-size:12.5px;font-style:italic;color:#9A8F7E;text-align:left}
.hk-noimg{display:flex;align-items:center;justify-content:center;aspect-ratio:4/3;background:#F5EFE2;border-radius:6px;font-size:13px;color:#9A8F7E}
.hk-info{list-style:none;margin:0!important;padding:12px 14px!important;background:#FBF7EE;border-radius:8px;font-size:14px;line-height:1.8;color:#3f3a33}
.hk-info li{margin:0!important}.hk-info span{color:#9A7B2E;font-weight:700}.hk-info b{color:#B03426}
.hk-info a{color:#9A7B2E!important;font-weight:700;border-bottom:1px solid #C8A24A;text-decoration:none!important}
.aoc{display:flex;gap:18px;align-items:center;background:#111;color:#EDE6D8;border:1px solid #C8A24A;outline:1px solid rgba(200,162,74,.35);outline-offset:-6px;border-radius:4px;padding:22px 24px;margin:4px 0 30px}
.aoc img{width:120px;height:120px;object-fit:cover;flex:0 0 120px;border:1px solid #C8A24A}
.aoc small{display:block;font-size:11px;letter-spacing:.22em;color:#C8A24A;margin:0 0 6px}
.aoc b{display:block;font-size:18px;color:#fff;margin:0 0 6px}
.aoc p{margin:0 0 12px!important;font-size:14px;line-height:1.7;color:#CFC7B8}
.aoc a{display:inline-block;background:#C8A24A;color:#111!important;font-weight:800;font-size:13.5px;letter-spacing:.08em;padding:9px 18px;text-decoration:none!important}
.mtab td,.mtab th{vertical-align:top}
@media(max-width:640px){.hk h4{font-size:17px}.hk-d{font-size:15px}.aoc{flex-direction:column;text-align:center}.aoc img{width:100%;height:auto;aspect-ratio:1/1;flex:none}}
'''
