# 公司活動到會指南 2027 改版（正文、FAQ、LD）
U='https://aoaodelivery.com'; UP=U+'/wp-content/uploads/'; IN='target="_blank" rel="noopener"'
EX='target="_blank" rel="nofollow noopener"'
BEST=U+'/blog/hongkong-catering-2026-e9-a6-99-e6-b8-af-e5-88-b0-e6-9c-83-e9-82-8a-e9-96-93-e5-a5-bd/'
BIZC='/product-category/%e5%95%86%e5%8b%99%e6%b4%bb%e5%8b%95/'
def img(p,alt): return f'<img src="{UP}{p}" alt="{alt}" loading="lazy">'

# ---- 活動餐單卡 ----
MENU=[('2024/10/211f9e82-25d0-4201-8f0a-aecb306182e0-2-600x600.jpg','會議茶點及 Tea Break','以一口大小的小食為主，取用方便，不會打斷會議節奏。可選皇家小食盒或輕食宴會套餐。',BIZC+'royal-snackers-box/','皇家小食盒'),
('2025/04/CAB-Commercial-Meal-Lv2_%E9%A0%81%E9%9D%A2_1-1-724x1024-1-600x600.jpg','員工午餐及培訓','每人一盒，派發快捷，亦方便按出席人數增減。全日培訓可把早上茶點、午餐及下午茶分時段送達。',BIZC+'commercial-lunch-box/','商務餐盒'),
('2025/05/IMG_6607-600x600.jpeg','春茗、年會及團年飯','熱盤主菜做主角，配迎賓小食、沙律及甜品。人數較多時，以分享式套餐為主，再加配單點熱盤。','/product-category/party/foot-party/','美食派對套餐'),
('2025/05/DSC02979-600x600.jpeg','Team Building 及公司聚會','自助形式最輕鬆，同事可隨意取用。肉類熱盤、意粉及炸物小食較受歡迎，飽肚又方便分享。','/product-category/party/meat-monster/','肉食獸盛盒'),
('2025/10/3812f95f-8a59-4cf6-9d53-8da4b98c8eae-2-600x600.jpg','開幕酒會及 PR 活動','站立形式以 Canapés 及 Finger Food 為主，擺盤要配合品牌形象；亦可加配印上公司 Logo 的馬卡龍。',BIZC+'a-bit-of-cuisines-gourmet-in-a-box/','九宮格小食'),
('2025/04/WhatsApp-Image-2025-04-12-at-4.08.18-PM-600x600.jpeg','Family Day 及戶外活動','選擇方便搬運、毋須翻熱的包裝；有小朋友參加，可加配兒童套餐。','/product-category/party/chill-box/','野餐盒')]
MENUH='<div class="cards">'+''.join(f'<div class="cd">{img(i,t+"到會｜Kitchen AO")}<div class="cx"><span class="n">{k+1:02d}</span><b>{t}</b><p>{d}</p><a class="go" href="{U}{h}" {IN}>{l} ›</a></div></div>' for k,(i,t,d,h,l) in enumerate(MENU))+'</div>'

GAL=('<div class="gal">'+img('2025/05/PHOTO-2025-03-14-16-33-29-600x600.jpeg','公司活動到會實景：自助餐檯')
     +img('2025/05/PHOTO-2025-03-14-16-33-31-600x600.jpeg','公司活動到會實景：自助小食盒')
     +img('2025/10/a586f78d-17b3-4074-a424-1ca787da3a1f-600x600.jpg','公司活動到會實景：西瓜杯')+'</div>'
     '<p class="cap">以上相片均來自 Kitchen AO 公司活動實景。</p>')

FAQ=[('公司活動到會每位預算大約多少？','視乎形式而定。以 Kitchen AO 為例，每人一盒的員工膳食餐盒 HK$79 起、商務餐盒 HK$108 起、高級餐盒 HK$248 起；分享式套餐按建議人數上限計算，輕食宴會約每位 HK$168 起，美食派對約每位 HK$231 起。以上未計運費及侍應等附加服務。'),
('公司春茗及年會到會要提早多久預訂？','一般公司活動建議提早一至兩星期預訂。2027 年農曆新年為 2 月 6 日，1 月至 2 月是團年飯、開年飯及春茗的高峰，熱門日子較快額滿，建議提早三至四星期查詢。'),
('會議茶點應該怎樣計算份量？','先按出席人數選擇套餐，人數用到建議上限時，每位價錢最低。會議超過兩小時，或茶點同時代替午餐，可加配一盒小食或飽肚的主食。'),
('有同事食素或有食物敏感，怎樣安排？','活動前可透過報名表收集飲食要求，再告知到會公司。Kitchen AO 設有「素」味人生素食套餐，6 至 8 人 HK$1,388 起，亦可按要求安排走五辛及無麩質菜式。'),
('熱食送到後可以保持溫度多久？','熱盤以保溫包裝送達，建議送達後盡快開席。活動時間較長，或需要分段上菜，可在查詢時提出保溫爐安排。'),
('遇上八號風球或黑色暴雨警告怎麼辦？','Kitchen AO 送貨前四小時內懸掛八號風球或黑色暴雨警告，可免費改期。公司活動亦應預先與場地確認延期安排。'),
('公司活動到會可以提供正式報價及收據嗎？','可以。Kitchen AO 可為公司活動提供正式報價及收據，方便公司報銷及存檔。')]
FAQH=''.join(f'<details class="faq"{" open" if k==0 else ""}><summary>{q}</summary><div class="a">{a}</div></details>' for k,(q,a) in enumerate(FAQ))
FAQH=FAQH.replace('方便公司報銷及存檔。</div>',f'方便公司報銷及存檔。詳情可參考<a href="{U}/corporate-catering-hk/" {IN}>香港公司到會服務</a>。</div>')
import json
LD='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)+'</script>'
CSS=open('style.css',encoding='utf-8').read()+'''
.aoq .cd .go{display:inline-block;margin-top:8px;font-size:14px}
.aoq .tl{list-style:none;padding:0;margin:8px 0 22px;border-left:3px solid #C8A24A}
.aoq .tl li{position:relative;padding:0 0 16px 22px;margin:0}
.aoq .tl li:before{content:"";position:absolute;left:-8px;top:8px;width:13px;height:13px;border-radius:50%;background:#1A1A1A;border:2px solid #C8A24A}
.aoq .tl li b{display:block;color:#1A1A1A;font-size:16px}
.aoq .tl li span{font-size:15.5px}
.aoq .wide{margin:6px 0 6px}.aoq .wide img{width:100%!important;aspect-ratio:16/9;object-fit:cover;border-radius:12px;margin:0!important;display:block}
'''
BODY=f'''<div class="aoq">
<p>春茗、年會、會議茶點、Team Building，公司活動的餐飲往往是同事最記得的細節。安排得宜，活動順利又體面；份量不足或遲到，就會成為大家記得的失誤。本文整理<strong>公司活動到會</strong>由規劃到執行的 5 個步驟：按活動類型選到會形式、計算每位預算、配搭餐單、核對報價，以及活動當日的送貨及保溫安排，並附 2027 年春茗及年會的預訂時間表。</p>
<div class="ans"><b class="t">公司活動到會：5 個步驟速覽</b><ol>
<li><b>定目的及人數：</b>內部聚餐還是客戶活動？站立還是坐下？出席人數多少？</li>
<li><b>計每位預算：</b>套餐價除以建議人數，再加運費及附加服務。</li>
<li><b>按活動配餐單：</b>會議茶點重方便，年會重熱盤，酒會重 Canapés。</li>
<li><b>核對報價：</b>運費、餐具、保溫、送達時間、改期及收據逐項確認。</li>
<li><b>安排當日細節：</b>收貨人、擺放位置、開席時間及活動後清理。</li></ol></div>

<h2 id="types"><span class="no">01</span>公司活動有哪些類型？到會形式及人數一覽</h2>
<p>不同活動對食物的要求各有不同。先確定活動類型、人數及形式，再決定用餐盒、分享式套餐還是 Canapés，預算及餐單就容易計劃得多。</p>
<div class="tw"><table><thead><tr><th>活動類型</th><th>常見人數</th><th>建議到會形式</th><th>重點</th></tr></thead><tbody>
<tr><td>員工午餐、內部會議</td><td>10–100 人</td><td>每人一盒餐盒</td><td>準時、派發快捷</td></tr>
<tr><td>會議茶點、Tea Break</td><td>12 人起</td><td>一口小食、小食盒</td><td>取用方便，不打斷會議</td></tr>
<tr><td>培訓及研討會（全日）</td><td>按活動而定</td><td>茶點、午餐、下午茶分時段送達</td><td>配合議程時間</td></tr>
<tr><td>春茗、年會、團年飯</td><td>20–100 人以上</td><td>熱盤主菜配迎賓小食及甜品</td><td>份量充足、熱食保溫</td></tr>
<tr><td>Team Building、公司聚會</td><td>10–100 人</td><td>自助形式分享式套餐</td><td>飽肚、方便分享</td></tr>
<tr><td>開幕酒會、PR 活動</td><td>20–100 人以上</td><td>Canapés、Finger Food</td><td>擺盤配合品牌形象</td></tr>
<tr><td>Family Day、戶外活動</td><td>按活動而定</td><td>野餐盒、兒童套餐</td><td>方便搬運、毋須翻熱</td></tr>
</tbody></table></div>
<p class="note">人數只供參考，實際安排可按活動調整。</p>

<h2 id="budget"><span class="no">02</span>公司活動到會預算怎樣計？每位價錢參考</h2>
<p>公司批出總預算後，先換算成每位預算，再按活動形式選擇合適檔次。比較不同套餐時，用「套餐價除以建議人數上限」計算每位價錢，才能公平比較。以下以 Kitchen AO 的價錢作參考：</p>
<div class="tw"><table><thead><tr><th>檔次</th><th>每位約</th><th>到會形式</th><th>適合活動</th></tr></thead><tbody>
<tr><td>日常</td><td>HK$79–108 起</td><td>員工膳食餐盒、商務餐盒</td><td>員工午餐、培訓</td></tr>
<tr><td>分享式</td><td>HK$138–231 起</td><td>百人慶典套餐（100 人 HK$13,800）、輕食宴會（12–16 人 HK$2,688 起）、美食派對（5–6 人 HK$1,388 起）</td><td>春茗、年會、茶會、部門聚餐</td></tr>
<tr><td>貴賓</td><td>HK$248 起</td><td>高級餐盒；大型活動可加侍應及飲品服務</td><td>客戶會議、董事會、貴賓接待</td></tr>
</tbody></table></div>
<p class="note">每位價錢按套餐價除以建議人數上限計算，未計運費及附加服務，只供參考。</p>
<h3>預算以外，要預留的額外費用</h3>
<ul class="dl">
<li><b>運費：</b>Kitchen AO 按地區計算，九龍 HK$70 起、新界 HK$60 起、港島 HK$180 起；單一訂單滿 HK$1,450 全港免運費（離島及邊境禁區除外）。</li>
<li><b>指定送達時間：</b>需要準時在某個時間送達，附加費 HK$200。</li>
<li><b>餐具及暖貼：</b>如場地沒有餐具，可加配即棄餐具。</li>
<li><b>侍應及飲品服務：</b>年會及大型活動可加配，按活動報價。</li>
</ul>
<p>想進一步了解每位價錢的計算方法及省錢技巧，可參考<a href="{BEST}" {IN}>香港到會邊間好</a>一文的價錢比較。</p>

<h2 id="menu"><span class="no">03</span>春茗、年會、會議茶點怎樣配餐單？按活動選菜式</h2>
<p>公司活動的賓客背景多元，餐單宜中西兼備，並以熱門菜式為主。以下按活動類型整理配搭方向：</p>
{MENUH}
<p>想在活動中加入品牌元素，可參考<a href="{U}/blog/laser-printed-food-party/" {IN}>激光打印食物</a>，把公司 Logo 印在馬卡龍或漢堡上，作為迎賓小食或紀念品。</p>

<h2 id="diet"><span class="no">04</span>有同事食素或有食物敏感？照顧飲食需要</h2>
<p>公司活動人數較多，飲食需要亦較多樣。落單前收集資料，可以避免活動當日有同事沒有合適的食物。</p>
<ul class="dl">
<li><b>透過報名表收集：</b>在活動報名表加入「飲食要求」一欄，例如素食、走五辛、無麩質或食物敏感。</li>
<li><b>預留素食份量：</b>Kitchen AO「素」味人生素食套餐 6 至 8 人 HK$1,388 起，可與主套餐一併送達。</li>
<li><b>清楚標示菜式：</b>請到會公司在餐枱標示菜式名稱，方便同事辨認含有致敏原的食物。</li>
<li><b>飲品要齊備：</b>基本有水、茶或咖啡、汽水或果汁；較正式場合可加配紅白酒或雞尾酒。</li>
</ul>
<p>素食安排的細節，可參考<a href="{U}/blog/vegetarian-catering-hong-kong/" {IN}>素食到會攻略</a>。</p>

<h2 id="checklist"><span class="no">05</span>選到會供應商要問甚麼？報價核對清單</h2>
<p>向到會公司查詢時，可以逐項確認以下內容，用同一套標準比較不同報價：</p>
<div class="tw"><table><thead><tr><th>項目</th><th>要問的問題</th><th>為甚麼重要</th></tr></thead><tbody>
<tr><td>人數及份量</td><td>建議多少人用？可否按人數增減？</td><td>避免份量不足</td></tr>
<tr><td>運費及附加費</td><td>按地區收費嗎？指定時間要加錢嗎？</td><td>計算真正每位成本</td></tr>
<tr><td>送達及收貨</td><td>送到樓下還是指定位置？由誰聯絡？</td><td>辦公室及場地多有收貨規定</td></tr>
<tr><td>保溫及餐具</td><td>熱食如何保溫？餐具是否已包括？</td><td>避免到場才發現要另外準備</td></tr>
<tr><td>改期及取消</td><td>要提前多久？惡劣天氣如何處理？</td><td>減少臨時改動的損失</td></tr>
<tr><td>報價單及收據</td><td>可否提供正式報價及收據？</td><td>公司報銷及存檔需要</td></tr>
</tbody></table></div>
<div class="card"><p class="kk">KITCHEN AO · 公司到會</p><p>Kitchen AO 靠著穩定又高質出品，開業5年以來深受大公司及明星捧場，已為超過 500 間企業及機構提供到會服務。由員工午餐、會議茶點到年會及春茗，可按人數及預算配搭餐單，並提供正式報價及收據。</p></div>
<p>想深入比較不同公司到會服務，可參考<a href="{U}/blog/hong-kong-company-catering-how-to-choose/" {IN}>香港公司到會選擇重點</a>；常見的伏位則可參考<a href="{U}/blog/catering-pitfalls-guide/" {IN}>香港到會避伏指南</a>。</p>

<h2 id="onday"><span class="no">06</span>活動當日要注意甚麼？送貨、擺放及保溫</h2>
<ul class="dl">
<li><b>指定收貨人：</b>安排一位同事負責與送貨團隊聯絡，確認食物數量及擺放位置。</li>
<li><b>預留緩衝時間：</b>送達時間建議比開席早最少 30 分鐘，預留擺放時間。Kitchen AO 派送時間為上午 11 時至晚上 8 時 30 分。</li>
<li><b>規劃取餐動線：</b>餐枱位置要有足夠空間，熱盤、冷盤及飲品分開擺放，避免人流擠擁。</li>
<li><b>注意食物溫度：</b>按<a href="https://www.cfs.gov.hk/tc_chi/index.html" {IN}>食物安全中心</a>建議，熱食應保持在攝氏 60 度以上，凍食應保持在攝氏 4 度或以下，食物不宜在室溫下放置太久。</li>
<li><b>活動後清理：</b>預先確認到會公司是否回收餐具及用品，還是由公司自行處理。</li>
</ul>
{GAL}
<div class="onsite"><div class="tx">
<p>年會、春茗及產品發佈會等大型活動，可安排 Kitchen AO 團隊到場擺設自助餐枱及提供侍應服務，讓主辦同事專心招待來賓。</p>
<ul><li><b>自助餐枱擺設：</b>按活動主題佈置餐枱及擺盤。</li><li><b>現場侍應服務：</b>活動期間補充食物，保持餐枱整齊。</li><li><b>飲品配搭：</b>可加配<a href="{U}/%e9%a3%b2%e5%93%81%e5%8f%8a%e9%9b%9e%e5%b0%be%e9%85%92%e6%9c%8d%e5%8b%99/" {IN}>飲品及雞尾酒服務</a>。</li></ul>
<div class="cta"><a href="{U}/corporate-catering-hk/" {IN}>香港公司到會服務 ›</a></div>
</div><img src="{UP}2023/11/IMG_2358.jpg" alt="Kitchen AO 團隊於公司活動現場擺設自助餐枱" loading="lazy"></div>

<h2 id="timeline"><span class="no">07</span>2027 春茗及年會旺季：到會預訂時間表</h2>
<p>2027 年農曆新年為 2 月 6 日。1 月是團年飯及年會的高峰，農曆新年後則是開年飯及春茗，熱門日子較快額滿。建議按以下時間表準備：</p>
<ol class="tl">
<li><b>活動前 4 星期</b><span>確定日期、場地、人數及每位預算，向到會公司索取報價。</span></li>
<li><b>活動前 2 至 3 星期</b><span>確認餐單、送達時間及附加服務，完成預訂。</span></li>
<li><b>活動前 1 星期</b><span>收集最終出席人數及飲食要求，通知到會公司。</span></li>
<li><b>活動前 1 至 2 天</b><span>與場地確認收貨安排、電源及擺放位置，並留意天氣預告。</span></li>
<li><b>活動當日</b><span>收貨人準時接收，核對數量後擺放，按時開席。</span></li>
</ol>
<p>公司團年飯及開年飯的菜式及日子安排，可參考<a href="{U}/blog/cny-reunion-dinner-guide/" {IN}>團年飯及開年飯攻略</a>。</p>

<h2 id="faq"><span class="no">08</span>公司活動到會常見問題</h2>
{FAQH}

<h2 id="next"><span class="no">09</span>準備好了嗎？為公司活動安排到會</h2>
<p>列好活動類型、人數及預算後，可以先瀏覽公司到會服務及套餐，或直接提出要求，由客服按活動配搭餐單及報價。</p>
<div class="cta"><a href="{U}/corporate-catering-hk/" {IN}>香港公司到會服務 ›</a><a class="o" href="{U}/catering-quote-enquiry/" {IN}>到會報價查詢</a></div>
<p class="src">資料於 2026 年 12 月 7 日更新。價錢、運費及派送安排以 Kitchen AO 網站最新公布為準。</p>
</div>
'''
out='<style>'+CSS+'</style>\n'+BODY+LD
open('company-event-catering-guide-WORDPRESS.html','w',encoding='utf-8').write(out)
import re
t=re.sub(r'<style.*?</style>|<script.*?</script>','',out,flags=re.S);t=re.sub('<[^>]+>','',t)
print(len(out),{w:t.count(w) for w in ['揀','唔','嘅','咗','睇','幾多','點樣','——','→','推介','酒店級','你嘅品牌','公司活動到會','春茗']})
