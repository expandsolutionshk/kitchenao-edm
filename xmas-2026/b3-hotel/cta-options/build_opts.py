import json
UP='https://aoaodelivery.com/wp-content/uploads/'; LP='https://aoaodelivery.com/catering/christmas/'
IN='target="_blank" rel="noopener"'
D=[('2026/11/2026-XMAS-IG-10-768x960.jpg','燒南乳香慢煮原隻黃油雞','聖誕金雞獻禮 HK$1,688 起'),
   ('2026/11/2026-XMAS-IG-11-768x960.jpg','寶箱煙燻慢煮美國牛翼板肉','聖誕寶藏箱 HK$1,928 起'),
   ('2026/11/20_26xmas-bowl-jai-600x600.jpg','雙重龍蝦三重芝士煲仔鍋飯','XMAS SPECIAL'),
   ('2026/11/20_26xmas-korea-rice-768x768.jpg','玫瑰醬泡菜海蝦意大利飯','XMAS SPECIAL'),
   ('2026/11/20_26xmas-prawn-salad-768x768.jpg','紅寶神石榴煙火雞胸蜜桃沙律','XMAS SPECIAL')]
G='#C8A24A'
A=('<div class="b3oa"><div class="tx"><p class="kk">KITCHEN AO · CHRISTMAS</p><p class="hh">火雞以外，再加一道聖誕主菜</p></div><div class="sl">'
 +''.join(f'<a href="{LP}" {IN}><img src="{UP}{i}" alt="{n}" loading="lazy"><span>{n}</span></a>' for i,n,_ in D)
 +f'</div><a class="cta" href="{LP}" {IN}>查看聖誕到會套餐 ›</a></div>')
B=('<div class="b3ob"><div class="hd"><div><p class="kk">KITCHEN AO 聖誕主菜</p><p class="hh">想配搭更豐富？加配熱食主菜</p></div><span class="ar"><button type="button" aria-label="上一個">‹</button><button type="button" aria-label="下一個">›</button></span></div><div class="sl">'
 +''.join(f'<a class="cd" href="{LP}" {IN}><img src="{UP}{i}" alt="{n}" loading="lazy"><b>{n}</b><small>{p}</small></a>' for i,n,p in D)
 +f'</div><a class="cta" href="{LP}" {IN}>查看全部聖誕到會套餐（5 至 100 人）›</a></div>')
C=('<div class="b3oc"><div class="fd">'+''.join(f'<img src="{UP}{i}" alt="{n}" loading="lazy" style="animation-delay:{k*3}s">' for k,(i,n,_) in enumerate(D[:4]))+'<span class="dt"><i></i><i></i><i></i><i></i></span></div>'
 '<div class="tx"><p class="kk">PAIR WITH KITCHEN AO</p><p class="hh">8 至 10 人派對，<br>火雞以外加一道熱食主菜</p><ul><li>原隻黃油雞或煙燻牛肉，主菜、小食及甜品已配好</li><li>12 月 12 日至 27 日熱食保溫送到全港</li></ul>'
 f'<div class="bt"><a class="cta" href="{LP}" {IN}>查看聖誕到會套餐 ›</a><a class="gh" href="https://wa.me/85269011987" {IN}>WhatsApp 查詢</a></div></div></div>')
CSS=('.b3oa,.b3ob,.b3oc{margin:18px 0 6px;font-family:-apple-system,"PingFang HK",sans-serif;container-type:inline-size}'
 '.b3oa p,.b3ob p,.b3oc p{margin:0!important}.b3oa a,.b3ob a,.b3oc a{text-decoration:none!important}'
 '.b3oa .kk,.b3ob .kk,.b3oc .kk{font-size:11px;letter-spacing:.24em;color:'+G+';font-weight:800}'
 '.b3oa .hh,.b3ob .hh,.b3oc .hh{font:900 19px/1.35 "Chiron Sung HK","Noto Serif TC","Songti TC",serif;color:#2b2420;margin-top:4px!important}'
 '.b3oa .sl,.b3ob .sl{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch}.b3oa .sl::-webkit-scrollbar,.b3ob .sl::-webkit-scrollbar{display:none}'
 '.b3oa .cta,.b3ob .cta,.b3oc .cta{display:inline-block;background:#1A1A1A;color:#F7CE46!important;font-weight:800;font-size:14px;padding:11px 20px;border-radius:30px;letter-spacing:.06em;white-space:nowrap}'
 # A
 '.b3oa{background:#FBF7EE;border-top:1px solid '+G+';border-bottom:1px solid '+G+';padding:18px 18px 20px;display:grid;grid-template-columns:1fr auto;gap:14px 18px;align-items:center}'
 '.b3oa .sl{grid-column:1/-1;order:3}.b3oa .sl a{flex:0 0 112px;scroll-snap-align:start;text-align:center;color:#3f3a33!important;font-size:12.5px;line-height:1.35}'
 '.b3oa .sl img{width:96px!important;height:96px!important;object-fit:cover;border-radius:50%!important;display:block;margin:0 auto 8px!important;border:2px solid #fff;box-shadow:0 0 0 1px '+G+'}'
 '@container (max-width:520px){.b3oa{grid-template-columns:1fr}.b3oa .cta{order:4;text-align:center}}'
 # B
 '.b3ob{border:1px solid #E8D9B2;border-radius:14px;padding:18px;background:#fff}'
 '.b3ob .hd{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:14px}'
 '.b3ob .ar{display:flex;gap:8px}.b3ob .ar button{width:34px;height:34px;border-radius:50%;border:1px solid '+G+';background:#fff;color:'+G+';font-size:20px;line-height:1;cursor:pointer;padding:0}'
 '.b3ob .cd{flex:0 0 calc((100% - 36px)/4);scroll-snap-align:start;color:#2b2420!important}'
 '.b3ob .cd img{width:100%!important;aspect-ratio:4/5;object-fit:cover;border-radius:10px!important;display:block;margin:0 0 8px!important}'
 '.b3ob .cd b{display:block;font-size:13.5px;line-height:1.4}.b3ob .cd small{display:block;color:#9A7B2E;font-size:12px;font-weight:700;margin-top:2px}'
 '.b3ob .cta{display:block;text-align:center;margin-top:14px}'
 '@container (max-width:520px){.b3ob .cd{flex-basis:44%}.b3ob .ar{display:none}}'
 # C
 '.b3oc{display:grid;grid-template-columns:40% 1fr;background:linear-gradient(135deg,#561412,#3A0E0C);border-radius:14px;overflow:hidden;color:#F4EBDD;border:1px solid '+G+'}'
 '.b3oc .fd{position:relative;min-height:240px;background:#2a1a14}'
 '.b3oc .fd img{position:absolute;inset:0;width:100%!important;height:100%!important;object-fit:cover;margin:0!important;border-radius:0!important;opacity:0;animation:b3f 12s infinite}'
 '@keyframes b3f{0%{opacity:0}4%{opacity:1}25%{opacity:1}29%{opacity:0}100%{opacity:0}}'
 '.b3oc .dt{position:absolute;left:0;right:0;bottom:10px;display:flex;justify-content:center;gap:6px}.b3oc .dt i{width:6px;height:6px;border-radius:50%;background:rgba(255,255,255,.5)}'
 '.b3oc .tx{padding:22px 22px 24px}.b3oc .hh{color:#fff}.b3oc ul{margin:12px 0 16px!important;padding:0!important;list-style:none}'
 '.b3oc li{position:relative;padding-left:18px;margin:6px 0!important;font-size:14px;line-height:1.6;color:#F4EBDD}.b3oc li:before{content:"✦";position:absolute;left:0;color:'+G+';font-size:11px;top:2px}'
 '.b3oc .bt{display:flex;flex-wrap:wrap;gap:10px}.b3oc .cta{background:linear-gradient(180deg,#F3DB93,#C99A3A);color:#3A0E0C!important}'
 '.b3oc .gh{display:inline-block;border:1px solid '+G+';color:#F4EBDD!important;font-weight:700;font-size:14px;padding:10px 18px;border-radius:30px}'
 '@container (max-width:520px){.b3oc{grid-template-columns:1fr}.b3oc .fd{min-height:0;aspect-ratio:4/3}}')
JS='document.querySelectorAll(".b3ob").forEach(function(w){var s=w.querySelector(".sl"),b=w.querySelectorAll(".ar button");b[0].onclick=function(){s.scrollBy({left:-s.clientWidth*.8,behavior:"smooth"})};b[1].onclick=function(){s.scrollBy({left:s.clientWidth*.8,behavior:"smooth"})}})'
json.dump({'css':CSS,'A':A,'B':B,'C':C,'js':JS},open('opts.json','w'),ensure_ascii=False)
print(len(CSS),len(A),len(B),len(C))
