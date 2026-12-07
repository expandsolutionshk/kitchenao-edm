# 團年飯 vs 開年飯 2027 改版（正文、FAQ、LD）
U='https://aoaodelivery.com'; UP=U+'/wp-content/uploads/'; IN='target="_blank" rel="noopener"'
def img(p,alt): return f'<img src="{UP}{p}" alt="{alt}" loading="lazy">'

DISH=[('2023/12/20221114_AOKitchen_-321-600x600.jpg','乳豬','鴻運當頭、紅皮赤壯','全隻 HK$988','/product/m0600-whole-spanish-style-crispy-suckling-pig-sliced-or-unsliced/','全隻西班牙脆嫩乳香乳豬'),
('2019/06/Posts-25-scaled-600x600.jpg','豬手','橫財就手','HK$388／隻','/product/m0500-honey-glazed-german-salted-pork-knuckle-1-pcs/','蜜糖德國鹹豬手'),
('2019/06/Posts-21-scaled-600x600.jpg','雞','金雞報喜、大吉大利','HK$428（1.5 隻）','/product/m0315-homemade-black-truffle-butter-baked-cornish-hen-1-5-chickens/','黑松露牛油慢焗法國黃油雞'),
('2023/12/KitchenAO_DEC2023-ALA-CARTE-06-600x600.jpg','鮑魚','包你發財','HK$268','/product/a3000-braised-abalone-vol-au-vent-with-mushrooms-in-oyster-sauce/','蠔油鮑汁野菌鮑魚酥')]
DISHH='<div class="cards c4">'+''.join(f'<div class="cd">{img(i,n+"｜開年飯意頭菜 Kitchen AO")}<div class="cx"><span class="n">{t}</span><b>{y}</b><p>{n}<br><strong>{p}</strong></p><a class="go" href="{U}{h}" {IN}>查看菜式 ›</a></div></div>' for i,t,y,p,h,n in DISH)+'</div>'

FAQ=[('團年飯和開年飯有甚麼分別？','團年飯在農曆年三十（除夕）晚上吃，重點是一家團圓、總結過去一年；開年飯傳統上在年初二吃，寓意新一年「開年」，祈求興旺順利。現時不少公司亦會在新年開工後舉行開年飯，宴請員工。'),
('2027 年團年飯是哪一天？','2027 年農曆新年年初一為 2 月 6 日（星期六），年三十團年飯是 2 月 5 日（星期五）晚上。'),
('2027 年開年飯是哪一天？','傳統開年飯在年初二，即 2027 年 2 月 7 日（星期日）。公司開年飯則多數在開工後至元宵（2 月 20 日）前舉行。'),
('團年飯的魚為甚麼不能吃光？','魚寓意「年年有餘」。傳統上會留下魚頭魚尾，象徵有頭有尾、財富及福氣延續到新一年。'),
('團年飯有哪些常見意頭菜？','常見的有魚（年年有餘）、雞（金雞報喜）、髮菜蠔豉（發財好市）、生菜（生財）、乳豬或燒肉（鴻運當頭）、豬手（橫財就手）、蝦（哈哈大笑）及鮑魚（包你發財）。'),
('公司開年飯（開工飯）要提早多久預訂？','農曆新年前後是到會的高峰，建議提早三至四星期查詢，熱門日子較快額滿。人數較多的公司開年飯，可先索取報價。'),
('盆菜為甚麼適合新年吃？','盆菜把多款食材層層堆疊在大盆內，寓意「盆滿缽滿」；大家圍著同一盆進食，亦象徵團結和睦。')]
FAQH=''.join(f'<details class="faq"{" open" if k==0 else ""}><summary>{q}</summary><div class="a">{a}</div></details>' for k,(q,a) in enumerate(FAQ))
import json
LD='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)+'</script>'
CSS=open('style.css',encoding='utf-8').read()+'''
.aoq .cd .go{display:inline-block;margin-top:8px;font-size:14px}
.aoq .cd p strong{color:#9A7B2E}
.aoq .cards.c4{grid-template-columns:repeat(4,1fr)}
@media(max-width:860px){.aoq .cards.c4{grid-template-columns:repeat(2,1fr)}}
@media(max-width:640px){.aoq .cards.c4{grid-template-columns:1fr}}
.aoq .soon{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;background:#1A1A1A;color:#EDE6D8;border:1px solid #C8A24A;border-radius:14px;padding:18px 22px;margin:10px 0 26px}
.aoq .soon b{display:block;color:#F7CE46;font-size:18px}.aoq .soon span{font-size:15px}
.aoq .soon a{background:#F7CE46;color:#1A1A1A!important;text-decoration:none;padding:10px 18px;border-radius:30px;font-size:15px;white-space:nowrap}
.aoq .dt{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:8px 0 22px}
.aoq .dt div{background:#FBF7EE;border:1px solid #E8D9B2;border-radius:12px;padding:14px 16px;text-align:center}
.aoq .dt small{display:block;color:#9A7B2E;font-weight:800;font-size:13px;letter-spacing:.08em}
.aoq .dt b{display:block;color:#A8322A;font-size:24px;line-height:1.3}
.aoq .dt span{font-size:14px;color:#5c544a}
@media(max-width:640px){.aoq .dt{grid-template-columns:1fr}}
'''
SOON=f'<div class="soon"><div><b>2027 開年飯套餐（早鳥優惠）即將推出</b><span>適合家庭新春聚會及公司開年飯，推出後將於首頁公布。</span></div><a href="{U}/" {IN}>前往 Kitchen AO 首頁 ›</a></div>'
BODY=f'''<div class="aoq">
<p>農曆新年有兩頓重要飯局：年三十晚的<strong>團年飯</strong>，以及年初二的<strong>開年飯</strong>。兩頓飯都在新春期間，意義卻不一樣：團年飯重團圓，開年飯重興旺。本文整理兩者的分別、2027 年的日子、傳統習俗及意頭菜式，並附公司開年飯的安排重點及盆菜的由來。</p>
<div class="ans"><b class="t">團年飯 vs 開年飯：重點速覽</b><ol>
<li><b>團年飯：</b>年三十晚，2027 年為 2 月 5 日（星期五），一家人團聚，總結過去一年。</li>
<li><b>開年飯：</b>年初二，2027 年為 2 月 7 日（星期日），寓意新一年開始，祈求興旺。</li>
<li><b>公司開年飯：</b>多在新年開工後至元宵（2 月 20 日）前舉行，老闆宴請員工。</li>
<li><b>意頭菜：</b>魚寓意年年有餘、雞寓意金雞報喜、髮菜蠔豉寓意發財好市。</li></ol></div>

<h2 id="diff"><span class="no">01</span>團年飯與開年飯有甚麼分別？一表看清</h2>
<div class="tw"><table><thead><tr><th>項目</th><th>團年飯</th><th>開年飯</th></tr></thead><tbody>
<tr><td>農曆日子</td><td>年三十（除夕）晚上</td><td>年初二</td></tr>
<tr><td>2027 年日子</td><td>2 月 5 日（星期五）</td><td>2 月 7 日（星期日）</td></tr>
<tr><td>意義</td><td>一家團圓、總結過去一年</td><td>新年「開年」、祈求興旺順利</td></tr>
<tr><td>和誰吃</td><td>家人</td><td>家人、親友；公司則宴請員工</td></tr>
<tr><td>常見菜式</td><td>魚、雞、盆菜、髮菜蠔豉</td><td>雞、豬手、生菜、燒肉或乳豬</td></tr>
</tbody></table></div>

<h2 id="reunion"><span class="no">02</span>團年飯幾時食？2027 日子、由來及習俗</h2>
<div class="dt"><div><small>年三十・團年飯</small><b>2 月 5 日</b><span>星期五</span></div><div><small>年初一</small><b>2 月 6 日</b><span>星期六</span></div><div><small>年初二・開年飯</small><b>2 月 7 日</b><span>星期日</span></div></div>
<p>團年飯在農曆年三十晚上進行。相傳源於古時歲末祭祀祖先的習俗，祭祀過後一家人圍坐吃飯，慶祝一年平安過去，迎接新一年。即使家人身處外地，不少人都會趕回家吃這頓飯。</p>
<h3>團年飯的傳統習俗</h3>
<ul class="dl">
<li><b>虛席以待：</b>有家人未能回家，會預留座位及碗筷，象徵一家團圓。</li>
<li><b>年年有餘：</b>魚不會吃光，留下魚頭魚尾，寓意福氣延續到新一年。</li>
<li><b>守歲：</b>吃過團年飯後，一家人一起迎接新年。</li>
</ul>

<h2 id="dishes"><span class="no">03</span>團年飯寓意：常見意頭菜式一覽</h2>
<p>團年飯及開年飯的菜式講求好意頭，以下是香港家庭常見的配搭：</p>
<div class="tw"><table><thead><tr><th>菜式</th><th>意頭</th><th>適合</th></tr></thead><tbody>
<tr><td>魚</td><td>年年有餘</td><td>團年飯</td></tr>
<tr><td>雞</td><td>金雞報喜、大吉大利</td><td>團年飯、開年飯</td></tr>
<tr><td>髮菜蠔豉</td><td>發財好市</td><td>團年飯、開年飯</td></tr>
<tr><td>生菜</td><td>生財</td><td>開年飯</td></tr>
<tr><td>乳豬、燒肉</td><td>鴻運當頭、紅皮赤壯</td><td>開年飯、公司開年</td></tr>
<tr><td>豬手</td><td>橫財就手</td><td>開年飯</td></tr>
<tr><td>蝦</td><td>哈哈大笑</td><td>團年飯、開年飯</td></tr>
<tr><td>鮑魚</td><td>包你發財</td><td>團年飯、開年飯</td></tr>
</tbody></table></div>

<h2 id="opening"><span class="no">04</span>開年飯幾時食？年初二傳統及 2027 公眾假期</h2>
<p>開年飯傳統上在年初二吃。舊時商戶會在年初二拜神，祈求新一年生意興隆，之後設宴款待夥計，因此有「開年」之說。現時開年飯除了是家庭聚會，亦演變成公司的「開工飯」，老闆宴請員工，寓意上下一心。</p>
<p>2027 年農曆新年公眾假期為年初一（2 月 6 日，星期六）、年初三（2 月 8 日，星期一），由於年初二適逢星期日，年初四（2 月 9 日，星期二）為補假，詳情可參考<a href="https://www.gov.hk/tc/about/abouthk/holiday/2027.htm" {IN}>香港政府一站通</a>。</p>

<h2 id="company"><span class="no">05</span>公司開年飯（開工飯）怎樣安排？意頭菜及到會配搭</h2>
<p>公司開年飯又稱「開工飯」，多數在新年開工後至元宵（2027 年 2 月 20 日）前舉行，形式由部門聚餐到全公司宴會都有。在辦公室以到會形式舉行，可省去往返酒樓的時間，同事亦較易交流。安排時可留意以下幾點：</p>
<ul class="dl">
<li><b>提早預訂：</b>農曆新年前後是到會高峰，建議提早三至四星期查詢。</li>
<li><b>選好意頭菜：</b>乳豬、雞及豬手是開年飯常見的主菜，切乳豬亦是不少公司的開年儀式。</li>
<li><b>照顧飲食需要：</b>預留素食份量，照顧初一十五或長期吃素的同事。</li>
<li><b>份量預留彈性：</b>按出席人數選套餐，人數未確定時可多預留一至兩人份量。</li>
<li><b>確認人數及送貨：</b>開工首星期辦公室較忙，宜預先安排收貨人及擺放位置。</li>
</ul>
<h3>Kitchen AO 開年飯意頭菜</h3>
{DISHH}
<p class="note">價錢以網站最新公布為準。</p>
{SOON}
<p>公司開年飯的預算、餐單及預訂時間表，可參考<a href="{U}/blog/company-event-catering-guide/" {IN}>公司活動到會指南</a>；人數較多或需要正式報價，可參考<a href="{U}/corporate-catering-hk/" {IN}>香港公司到會服務</a>。</p>

<h2 id="poon-choi"><span class="no">06</span>盆菜的由來：由圍村到全港餐桌</h2>
<p>說到農曆新年，不少家庭都會想起盆菜。根據香港流傳的說法，盆菜源於南宋末年：宋帝南逃至新界一帶，村民倉卒間用大木盆盛載最好的食材招待，成為盆菜的雛形。這些傳統可參考<a href="https://www.lcsd.gov.hk/CE/Museum/History/zh_TW/web/mh/index.html" {IN}>香港歷史博物館</a>的介紹。</p>
<p>盆菜的食材層層堆疊，愈往下吸收的醬汁愈多；大家圍著同一盆進食，象徵團結和睦，食材堆得愈高，寓意「盆滿缽滿」。</p>

<h2 id="faq"><span class="no">07</span>團年飯及開年飯常見問題</h2>
{FAQH}

<h2 id="next"><span class="no">08</span>準備新春聚會：開年飯到會</h2>
<p>不論是家庭新春聚會還是公司開年飯，先定好日子、人數及預算，再選擇意頭菜式。2027 開年飯套餐（早鳥優惠）推出後將於首頁公布；現在亦可按人數瀏覽到會套餐，或為公司開年飯索取報價。</p>
<div class="cta"><a href="{U}/product-category/party-set-by-people/" {IN}>按人數選到會套餐 ›</a><a class="o" href="{U}/catering-quote-enquiry/" {IN}>到會報價查詢</a></div>
<p class="src">資料於 2026 年 12 月 7 日更新。價錢及推出日期以 Kitchen AO 網站最新公布為準。</p>
</div>
'''
out='<style>'+CSS+'</style>\n'+BODY+LD
open('cny-reunion-dinner-guide-WORDPRESS.html','w',encoding='utf-8').write(out)
import re
t=re.sub(r'<style.*?</style>|<script.*?</script>','',out,flags=re.S);t=re.sub('<[^>]+>','',t)
print(len(out),{w:t.count(w) for w in ['揀','唔','嘅','咗','睇','幾多','點樣','——','→','推介','盆菜套餐','團年盆菜','2026 團年','早鳥優惠進行中','團年飯','開年飯']})
