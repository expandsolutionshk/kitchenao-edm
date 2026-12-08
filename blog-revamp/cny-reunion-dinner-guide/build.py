# 團年飯 vs 開年飯 2027 改版（正文、FAQ、LD）
U='https://aoaodelivery.com'; UP=U+'/wp-content/uploads/'; IN='target="_blank" rel="noopener"'
def img(p,alt): return f'<img src="{UP}{p}" alt="{alt}" loading="lazy">'

DISH=[('2023/12/20221114_AOKitchen_-321-600x600.jpg','乳豬','鴻運當頭、紅皮赤壯','全隻 HK$988','/product/m0600-whole-spanish-style-crispy-suckling-pig-sliced-or-unsliced/','全隻西班牙脆嫩乳香乳豬'),
('2019/06/Posts-25-scaled-600x600.jpg','豬手','橫財就手','HK$388／隻','/product/m0500-honey-glazed-german-salted-pork-knuckle-1-pcs/','蜜糖德國鹹豬手'),
('2019/06/Posts-21-scaled-600x600.jpg','雞','金雞報喜、大吉大利','HK$428（1.5 隻）','/product/m0315-homemade-black-truffle-butter-baked-cornish-hen-1-5-chickens/','黑松露牛油慢焗法國黃油雞'),
('2023/12/KitchenAO_DEC2023-ALA-CARTE-06-600x600.jpg','鮑魚','包你發財','HK$268','/product/a3000-braised-abalone-vol-au-vent-with-mushrooms-in-oyster-sauce/','蠔油鮑汁野菌鮑魚酥')]
DISHH=('<div class="dsl" data-dsl><button type="button" class="dsl-b prev" aria-label="上一個">‹</button><div class="dsl-tr">'+''.join(f'<a class="dsl-c" href="{U}{h}" {IN}><span class="dsl-im"><img src="{UP}{i}" alt="{n}｜開年飯意頭菜 Kitchen AO" loading="lazy"></span><span class="dsl-tx"><span class="dsl-tag">{t}</span><b>{y}</b><span class="dsl-n">{n}</span><strong>{p}</strong><u>查看菜式 ›</u></span></a>' for i,t,y,p,h,n in DISH)+'</div><button type="button" class="dsl-b next" aria-label="下一個">›</button></div>'
 '<script>(function(){document.querySelectorAll("[data-dsl]").forEach(function(w){var t=w.querySelector(".dsl-tr");function go(d){var c=t.querySelector(".dsl-c");if(!c)return;t.scrollBy({left:d*(c.getBoundingClientRect().width+14),behavior:"smooth"})}w.querySelector(".prev").addEventListener("click",function(){go(-1)});w.querySelector(".next").addEventListener("click",function(){go(1)})})})();</script>')

FAQ=[('團年飯和開年飯有甚麼分別？','團年飯在除夕（農曆年最後一晚）吃，重點是一家團圓、總結過去一年；開年飯傳統上在年初二吃，寓意新一年「開年」，祈求興旺順利。現時不少公司亦會在新年開工後舉行開年飯，宴請員工。'),
('2027 年團年飯是哪一天？','2027 年農曆新年年初一為 2 月 6 日（星期六），除夕團年飯是 2 月 5 日（星期五）晚上。由於 2027 年農曆十二月只有 29 日，當晚是年廿九，並沒有年三十。'),
('2027 年開年飯是哪一天？','傳統開年飯在年初二，即 2027 年 2 月 7 日（星期日）。公司開年飯則多數在開工後至元宵（2 月 20 日）前舉行。'),
('冬至做冬和團年飯有甚麼分別？','冬至做冬在冬至當晚，2026 年為 12 月 22 日，廣東人有「冬大過年」之說，同樣是一家人團聚；團年飯則在除夕晚上，2027 年為 2 月 5 日（年廿九），重點是送舊迎新。'),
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
.aoq .dsl{position:relative;margin:8px 0 18px}
.aoq .dsl-tr{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding:2px 2px 6px;-webkit-overflow-scrolling:touch}
.aoq .dsl-tr::-webkit-scrollbar{display:none}
.aoq .dsl-c{flex:0 0 calc((100% - 28px)/3);scroll-snap-align:start;display:flex;flex-direction:column;background:#fff;border:1px solid #EED7B8;border-radius:14px;overflow:hidden;text-decoration:none!important;color:inherit!important;font-weight:400!important}
.aoq .dsl-im{display:block;aspect-ratio:1/1;background:#FFF9F0}
.aoq .dsl-im img{width:100%!important;height:100%!important;object-fit:contain!important;margin:0!important;border-radius:0!important;display:block}
.aoq .dsl-tx{display:flex;flex-direction:column;gap:4px;padding:12px 14px 14px;line-height:1.45}
.aoq .dsl-tag{align-self:flex-start;background:#C8102E;color:#fff;font-size:12px;font-weight:800;padding:2px 10px;border-radius:20px}
.aoq .dsl-tx b{font-size:17px;color:#8E1020}
.aoq .dsl-n{font-size:14px;color:#4A2A22}
.aoq .dsl-tx strong{font-size:15px;color:#B0122C}
.aoq .dsl-tx u{margin-top:4px;font-size:14px;font-weight:800;color:#B0122C;text-underline-offset:3px}
.aoq .dsl-b{position:absolute;top:calc(50% - 40px);z-index:2;width:38px;height:38px;border-radius:50%;border:1px solid #E9C46A;background:#A3122A;color:#F7CE46;font-size:22px;line-height:1;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.18)}
.aoq .dsl-b.prev{left:-12px}.aoq .dsl-b.next{right:-12px}
@media(max-width:640px){.aoq .dsl-c{flex-basis:calc((100% - 14px)/2)}.aoq .dsl-tx{padding:10px 10px 12px}.aoq .dsl-tx b{font-size:15px}.aoq .dsl-n{font-size:13px}.aoq .dsl-tx strong{font-size:14px}.aoq .dsl-b{width:32px;height:32px;font-size:18px}.aoq .dsl-b.prev{left:-6px}.aoq .dsl-b.next{right:-6px}}
.aoq .cards.c4{grid-template-columns:repeat(4,1fr)}
@media(max-width:860px){.aoq .cards.c4{grid-template-columns:repeat(2,1fr)}}
@media(max-width:640px){.aoq .cards.c4{grid-template-columns:1fr}}
.aoq .soon{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;background:#1A1A1A;color:#EDE6D8;border:1px solid #C8A24A;border-radius:14px;padding:18px 22px;margin:10px 0 26px}
.aoq .soon b{display:block;color:#F7CE46;font-size:18px}.aoq .soon span{font-size:15px}
.aoq .soon a{background:#F7CE46;color:#1A1A1A!important;text-decoration:none;padding:10px 18px;border-radius:30px;font-size:15px;white-space:nowrap}
.aoq .cal{border:1px solid #E8D9B2;border-radius:14px;background:#FFFDF8;padding:16px 16px 12px;margin:8px 0 24px}
.aoq .cal-h{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #1A1A1A;padding-bottom:8px;margin-bottom:8px}
.aoq .cal-h b{font-size:20px;color:#1A1A1A}.aoq .cal-h span{font-size:13px;color:#9A7B2E;font-weight:800;letter-spacing:.08em}
.aoq .cal-h{align-items:center}.aoq .cal-h b{flex:1 1 auto;text-align:center}.aoq .cal-p,.aoq .cal-x{flex:0 0 auto;width:34px;height:34px;border-radius:50%;border:1px solid #E9C46A;background:#A3122A;color:#F7CE46;font-size:20px;line-height:1;cursor:pointer;padding:0}.aoq .cal-p:disabled,.aoq .cal-x:disabled{opacity:.3;cursor:default}.aoq .cal-h span{flex:0 0 100%;order:5;text-align:center;margin-top:4px}.aoq .cal-h{flex-wrap:wrap}.aoq .cal-g .d.e{background:transparent}.aoq .cal-g .d em s{text-decoration:none;margin-right:2px}.aoq .cal-m[hidden]{display:none}
.aoq .cal-w,.aoq .cal-g{display:grid;grid-template-columns:repeat(7,1fr);gap:4px}
.aoq .cal-w span{text-align:center;font-size:12.5px;color:#8a8073;font-weight:800;padding:2px 0}
.aoq .cal-w span:nth-child(n+6){color:#A8322A}
.aoq .cal-g .d{min-height:64px;border-radius:8px;background:#F6F1E6;padding:5px 6px;display:flex;flex-direction:column;line-height:1.2}
.aoq .cal-g .d .t{display:flex;justify-content:space-between;align-items:baseline;gap:2px}.aoq .cal-g .d b{font-size:14px;color:#3f3a33}.aoq .cal-g .d .t i{font-style:normal;font-size:11px;opacity:.75;white-space:nowrap}
.aoq .cal-g .d em{font-style:normal;font-weight:800;font-size:13px;margin-top:4px}
.aoq .cal-g .d small{font-size:11px;opacity:.85}
.aoq .cal-g .d.ev{background:#A8322A;color:#fff}.aoq .cal-g .d.ev b{color:#fff}
.aoq .cal-g .d.hol{background:#F8D5CE;color:#7a1f18}.aoq .cal-g .d.hol b{color:#7a1f18}
.aoq .cal-g .d.ev2{background:#1A1A1A;color:#F7CE46}.aoq .cal-g .d.ev2 b{color:#F7CE46}
.aoq .cal-l{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;margin:10px 0 4px}
.aoq .cal-l i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.aoq .cal-l i.ev{background:#A8322A}.aoq .cal-l i.hol{background:#F8D5CE}.aoq .cal-l i.ev2{background:#1A1A1A}
.aoq .cal-n{font-size:13.5px;color:#5c544a;margin:4px 0 0;border-top:1px dashed #E8D9B2;padding-top:8px}
@media(max-width:640px){.aoq .cal{padding:12px 10px}.aoq .cal-g .d{min-height:54px;padding:4px}.aoq .cal-g .d em{font-size:11px;white-space:nowrap;letter-spacing:-.02em}.aoq .cal-g .d .t{flex-direction:column;align-items:flex-start;gap:0}.aoq .cal-g .d .t i{font-size:9.5px;letter-spacing:-.03em}.aoq .cal-h span{display:none}.aoq .cal-g .d{min-height:62px}.aoq .cal-g .d em{display:flex;flex-direction:column;line-height:1.15;font-size:10.5px}.aoq .cal-g .d em s{font-size:13px;margin:0}}
.aoq .dt{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:8px 0 22px}
.aoq .dt div{background:#FBF7EE;border:1px solid #E8D9B2;border-radius:12px;padding:14px 16px;text-align:center}
.aoq .dt small{display:block;color:#9A7B2E;font-weight:800;font-size:13px;letter-spacing:.08em}
.aoq .dt b{display:block;color:#A8322A;font-size:24px;line-height:1.3}
.aoq .dt span{font-size:14px;color:#5c544a}
@media(max-width:640px){.aoq .dt{grid-template-columns:1fr}}
'''
SOON=f'<div class="soon"><div><b>2027 開年飯套餐（早鳥優惠）即將推出</b><span>適合家庭新春聚會及公司開年飯，推出後將於首頁公布。</span></div><a href="{U}/" {IN}>前往 Kitchen AO 首頁 ›</a></div>'
import datetime as _dt
from lunardate import LunarDate as _LD
def _ln(m,d):
    n='一二三四五六七八九十'
    if d==1: return '正月' if m==1 else ('臘月' if m==12 else ('冬月' if m==11 else f'{n[m-1]}月'))
    if d<=10: return '初'+n[d-1]
    if d<20: return '十'+n[d-11]
    if d==20: return '二十'
    if d<30: return '廿'+n[d-21]
    return '三十'
_EV={(2026,12,22):('ev','🥣','冬至'),(2026,12,25):('hol','🎄','聖誕'),(2026,12,26):('hol','🎁','假期'),
 (2027,1,1):('hol','🎉','元旦'),(2027,1,23):('ev','💼','年尾飯'),
 (2027,2,5):('ev','🍲','團年飯'),(2027,2,6):('hol','🧧','新年'),(2027,2,7):('ev','🥢','開年飯'),(2027,2,8):('hol','🎊','假期'),(2027,2,9):('hol','🎊','補假'),(2027,2,20):('ev2','🏮','元宵')}
_NOTE={(2026,12):'冬至做冬：12 月 22 日（星期二）｜聖誕節公眾假期：12 月 25 及 26 日',
 (2027,1):'1 月 23 日（星期六，農曆十二月十六）傳統稱為「尾禡」，是公司年尾宴請員工的日子',
 (2027,2):'2027 年農曆十二月只有 29 日，除夕為年廿九（2 月 5 日）｜公司開年飯：多在開工後至元宵前'}
def _month(y,m,on):
    first=_dt.date(y,m,1); nd=(_dt.date(y+(m==12),m%12+1,1)-first).days
    cells='<div class="d e"></div>'*first.weekday()
    for d in range(1,nd+1):
        l=_LD.from_solar_date(y,m,d); c,ic,lab=_EV.get((y,m,d),('','',''))
        cells+=f'<div class="d {c}"><span class="t"><b>{d}</b><i>{_ln(l.month,l.day)}</i></span>'+(f'<em><s>{ic}</s>{lab}</em>' if lab else '')+'</div>'
    return (f'<div class="cal-m" data-m="{y}-{m}"{"" if on else " hidden"}><div class="cal-h"><button type="button" class="cal-p" aria-label="上一個月">‹</button><b>{y} 年 {m} 月</b><button type="button" class="cal-x" aria-label="下一個月">›</button><span>農曆新年飯局日曆</span></div>'
            '<div class="cal-w">'+''.join(f'<span>{w}</span>' for w in '一二三四五六日')+'</div>'
            f'<div class="cal-g">{cells}</div><p class="cal-n">{_NOTE[(y,m)]}</p></div>')
CAL=('<div class="cal" data-cal>'+_month(2026,12,False)+_month(2027,1,False)+_month(2027,2,True)+
 '<div class="cal-l"><span><i class="ev"></i>飯局</span><span><i class="hol"></i>公眾假期</span><span><i class="ev2"></i>傳統節日</span></div></div>'
 '<script>(function(){document.querySelectorAll("[data-cal]").forEach(function(c){var ms=[].slice.call(c.querySelectorAll(".cal-m"));function show(i){ms.forEach(function(m,k){m.hidden=k!==i});ms[i].querySelector(".cal-p").disabled=i===0;ms[i].querySelector(".cal-x").disabled=i===ms.length-1}var cur=ms.length-1;ms.forEach(function(m){m.querySelector(".cal-p").addEventListener("click",function(){if(cur>0){cur--;show(cur)}});m.querySelector(".cal-x").addEventListener("click",function(){if(cur<ms.length-1){cur++;show(cur)}})});show(cur)})})();</script>')
BODY=f'''<div class="aoq">
<p>農曆新年有兩頓重要飯局：除夕晚的<strong>團年飯</strong>，以及年初二的<strong>開年飯</strong>。兩頓飯都在新春期間，意義卻不一樣：團年飯重團圓，開年飯重興旺。本文整理兩者的分別、2027 年的日子、傳統習俗及意頭菜式，並附公司開年飯的安排重點及盆菜的由來。</p>
<div class="ans"><b class="t">團年飯 vs 開年飯：重點速覽</b><ol>
<li><b>團年飯：</b>除夕晚，2027 年為 2 月 5 日（星期五，年廿九），一家人團聚，總結過去一年。</li>
<li><b>開年飯：</b>年初二，2027 年為 2 月 7 日（星期日），寓意新一年開始，祈求興旺。</li>
<li><b>公司開年飯：</b>多在新年開工後至元宵（2 月 20 日）前舉行，老闆宴請員工。</li>
<li><b>意頭菜：</b>魚寓意年年有餘、雞寓意金雞報喜、髮菜蠔豉寓意發財好市。</li></ol></div>

<h2 id="diff"><span class="no">01</span>團年飯與開年飯有甚麼分別？一表看清</h2>
<p>農曆新年前後，香港人通常有三頓重要家宴：冬至做冬、除夕團年飯及年初二開年飯。廣東人有「冬大過年」的說法，做冬同樣講求一家團聚。</p>
<div class="tw"><table><thead><tr><th>項目</th><th>冬至（做冬）</th><th>團年飯</th><th>開年飯</th></tr></thead><tbody>
<tr><td>日子</td><td>冬至當晚</td><td>除夕（年三十或年廿九）晚上</td><td>年初二</td></tr>
<tr><td>最近日子</td><td>2026 年 12 月 22 日（星期二）</td><td>2027 年 2 月 5 日（星期五，年廿九）</td><td>2027 年 2 月 7 日（星期日）</td></tr>
<tr><td>意義</td><td>「冬大過年」，一家團聚</td><td>一家團圓、總結過去一年</td><td>新年「開年」、祈求興旺順利</td></tr>
<tr><td>和誰吃</td><td>家人</td><td>家人</td><td>家人、親友；公司則宴請員工</td></tr>
<tr><td>常見菜式</td><td>雞、燒味、湯圓</td><td>魚、雞、盆菜、髮菜蠔豉</td><td>雞、豬手、生菜、燒肉或乳豬</td></tr>
</tbody></table></div>

<h2 id="reunion"><span class="no">02</span>團年飯幾時食？2027 日子、由來及習俗</h2>
{CAL}
<p>團年飯在除夕晚上進行，即農曆年最後一晚。農曆十二月有大月及小月之分，大月除夕是年三十，小月則是年廿九。根據<a href="https://www.hko.gov.hk/tc/Observatorys-Blog/109092/%E9%80%A3%E7%BA%8C%E4%BA%94%E5%B9%B4%E6%B2%92%E6%9C%89%E5%B9%B4%E4%B8%89%E5%8D%81" {IN}>香港天文台</a>，2025 至 2029 年連續五年的農曆十二月都是小月，所以 2027 年的除夕是年廿九（2 月 5 日）。相傳源於古時歲末祭祀祖先的習俗，祭祀過後一家人圍坐吃飯，慶祝一年平安過去，迎接新一年。即使家人身處外地，不少人都會趕回家吃這頓飯。</p>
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
<p>傳統上，農曆十二月十六是「尾禡」，商戶會在這天宴請員工，答謝一年辛勞，2027 年為 1 月 23 日（星期六），現時不少公司的年尾聚餐亦在這段時間舉行。公司開年飯又稱「開工飯」，多數在新年開工後至元宵（2027 年 2 月 20 日）前舉行，形式由部門聚餐到全公司宴會都有。在辦公室以到會形式舉行，可省去往返酒樓的時間，同事亦較易交流。安排時可留意以下幾點：</p>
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
