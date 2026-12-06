# -*- coding: utf-8 -*-
# 聖誕 LP：SEO＋GEO 更新（2026-12-06）
# 用法：python3 patch_lp_seo_geo.py <輸入 LP html> <輸出 html>
import sys
s = open(sys.argv[1], encoding='utf-8').read()
s = s.replace('Open it → 開箱金光', 'Open it › 開箱金光')


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (old[:60], s.count(old))
    s = s.replace(old, new)


B2 = 'https://aoaodelivery.com/blog/christmas-food-hong-kong/'
css = '''<style>
.axl .sr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));max-width:900px;margin:0 auto 28px;border:1px solid var(--ln,#E6DCCB);background:#fff}
.axl .sr a{display:block;padding:18px 18px 16px;text-decoration:none!important;color:inherit!important;border-left:1px solid #EFE6D2;transition:background .2s}
.axl .sr a:first-child{border-left:0}.axl .sr a:hover{background:#FFFDF6}
.axl .sr .k{display:block;font:700 10.5px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.18em;color:#9A7B2E;margin-bottom:8px}
.axl .sr .n{display:block;font-family:"Songti TC","Noto Serif TC",serif;font-size:17px;color:#1A1816;margin-bottom:4px}
.axl .sr .m{display:block;font-size:12.5px;color:#6b5f52;line-height:1.55;min-height:3.1em}
.axl .sr .p{display:flex;align-items:baseline;gap:8px;margin-top:10px;flex-wrap:wrap}.axl .sr .p b{font-size:16px;color:#1A1816}.axl .sr .p i{font-style:normal;font-size:12px;color:#9A7B2E}
.axl .sr .x{display:inline-block;margin-top:10px;font:700 11px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.14em;color:#111;border-bottom:1px solid #C8A24A;padding-bottom:3px}
.axl .pfx{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));max-width:900px;margin:22px auto 0;border-top:1px solid #C8A24A;border-bottom:1px solid #E6DCCB}
.axl .pfx div{padding:14px 12px;font-size:13px;line-height:1.5;text-align:center;border-left:1px solid #EFE6D2}.axl .pfx div:first-child{border-left:0}
.axl .pfx b{display:block;font:700 10.5px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.16em;color:#9A7B2E;margin-bottom:6px}
.axl .occ .oc.b2c{grid-column:1/-1;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;border-top:1px solid #C8A24A}
.axl .occ .oc.b2c h3{margin:0 0 4px}.axl .occ .oc.b2c p{margin:0}
.axl .lupd{max-width:900px;margin:18px auto 0;font-size:12.5px;color:#7a7065;letter-spacing:.04em}
@media(max-width:760px){.axl .sr{grid-template-columns:1fr}.axl .sr a{border-left:0;border-top:1px solid #EFE6D2}.axl .sr a:first-child{border-top:0}.axl .sr .m{min-height:0}.axl .pfx{grid-template-columns:1fr 1fr}.axl .pfx div:nth-child(3){border-left:0}.axl .pfx div:nth-child(n+3){border-top:1px solid #EFE6D2}}
</style>'''

BIMG = 'https://aoaodelivery.com/wp-content/uploads/2026/12/b2-kv-christmas-food-1760x990-1-768x432.jpg'
bcss = '''<style>
.axl .lpbg .grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;max-width:1100px;margin:0 auto}
.axl .lpbg .c{display:flex;flex-direction:column;background:#fff;border:1px solid #E6DCC8;overflow:hidden;text-decoration:none!important;color:inherit!important;transition:box-shadow .25s,transform .25s}
.axl .lpbg .c:hover{box-shadow:0 16px 36px rgba(20,18,16,.12);transform:translateY(-3px)}
.axl .lpbg .im{position:relative;aspect-ratio:16/9;overflow:hidden;background:#F3F0EA}
.axl .lpbg .im img{position:absolute;inset:0;width:100%!important;height:100%!important;object-fit:cover;margin:0!important;transition:transform .6s}
.axl .lpbg .c:hover .im img{transform:scale(1.04)}
.axl .lpbg .tx{display:flex;flex-direction:column;flex:1;padding:22px 22px 20px}
.axl .lpbg .k{font:700 10.5px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.2em;color:#9A7B2E;margin:0 0 10px}
.axl .lpbg h3{font-size:19px;line-height:1.45;margin:0 0 10px;color:#1A1A1A}
.axl .lpbg .d{font-size:14px;line-height:1.75;color:var(--sub);margin:0 0 18px}
.axl .lpbg .ft{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:10px;padding-top:16px;border-top:1px solid #EFE6D2}
.axl .lpbg .tags{display:flex;flex-wrap:wrap;gap:5px}
.axl .lpbg .tg{display:inline-flex;align-items:center;height:26px;padding:0 9px;border-radius:20px;background:#FBF6EA;border:1px solid #E8D9B2;color:#8A6D24;font:700 12px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;white-space:nowrap}
.axl .lpbg .tg:before{content:"#";color:#C8A24A;margin-right:2px}
.axl .lpbg .more{flex:0 0 auto;font:700 13px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.08em;color:#111;border-bottom:1.5px solid #C8A24A;padding-bottom:3px}
.axl .lpbg .all{text-align:center;margin:26px 0 0}
.axl .lpbg .all a{font:700 13px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.12em;color:#9A7B2E!important;text-decoration:none!important;border-bottom:1px solid #C8A24A;padding-bottom:3px}
@media(max-width:860px){.axl .lpbg .grid{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;scrollbar-width:none;padding:0 2px}.axl .lpbg .grid::-webkit-scrollbar{display:none}.axl .lpbg .c{flex:0 0 82%;scroll-snap-align:start}.axl .lpbg .c:hover{transform:none}.axl .lpbg .grid:has(.c:only-child) .c{flex-basis:100%}}
@media(min-width:861px){.axl .lpbg .grid:has(.c:only-child){grid-template-columns:minmax(0,560px);justify-content:center}.axl .lpbg .grid:has(.c:nth-child(2):last-child){grid-template-columns:repeat(2,minmax(0,420px));justify-content:center}}
</style>'''
bzh = ('<section class="s lpbg" id="guide"><div class="w"><div class="sh"><small>Christmas Journal</small><h2>聖誕派對攻略</h2><p>籌備聖誕派對前，先看看小食配搭、份量及預算建議。</p></div><div class="grid">'
       '<a class="c" href="' + B2 + '"><div class="im"><img src="' + BIMG + '" alt="聖誕小食及派對食物推介：烤火雞、烤牛肉、聖誕蛋糕及馬卡龍" width="768" height="432" loading="lazy" decoding="async"></div>'
       '<div class="tx"><p class="k">KITCHEN AO JOURNAL</p><h3>聖誕小食及派對食物推介｜香港人聖誕餐點準備攻略</h3><p class="d">按「小食、沙律、主菜、主食、甜品」五類配搭，附人數份量公式、預算及送貨小貼士。</p>'
       '<div class="ft"><div class="tags"><span class="tg">聖誕小食</span><span class="tg">派對食物</span></div><span class="more">閱讀全文</span></div></div></a>'
       '</div><p class="all"><a href="https://aoaodelivery.com/blog/">查看全部文章 ›</a></p></div></section>\n')
ben = ('<section class="s lpbg" id="guide-en"><div class="w"><div class="sh"><small>Christmas Journal</small><h2>Christmas Party Guides</h2><p>Snack ideas, portions and budget tips before you plan your Christmas party.</p></div><div class="grid">'
       '<a class="c" href="' + B2 + '"><div class="im"><img src="' + BIMG + '" alt="Christmas food and party snack ideas: roast turkey, roast beef, Christmas cake and macarons" width="768" height="432" loading="lazy" decoding="async"></div>'
       '<div class="tx"><p class="k">KITCHEN AO JOURNAL</p><h3>Christmas Food Ideas for Hong Kong Parties</h3><p class="d">Plan around five groups: snacks, salads, mains, rice or pasta, and desserts, with portion guides, budgets and delivery tips.</p>'
       '<div class="ft"><div class="tags"><span class="tg">Christmas snacks</span><span class="tg">Party food</span></div><span class="more">Read more</span></div></div></a>'
       '</div><p class="all"><a href="https://aoaodelivery.com/blog/">View all articles ›</a></p></div></section>\n')
# 方案 B：OneDegree 式矮卡＋浮出按鈕（2026-12-06 選定）
bcss = """<style>
.axl .lpbg .grid{display:grid;grid-template-columns:repeat(3,minmax(0,340px));justify-content:center;gap:26px;padding-bottom:24px}
.axl .lpbg .c{position:relative;display:flex;flex-direction:column;background:#fff;border-radius:22px;box-shadow:0 10px 30px rgba(60,40,15,.10);text-decoration:none!important;color:inherit!important;transition:transform .25s,box-shadow .25s}
.axl .lpbg .c:hover{transform:translateY(-4px);box-shadow:0 16px 36px rgba(60,40,15,.14)}
.axl .lpbg .im{position:relative;aspect-ratio:16/8.5;overflow:hidden;border-radius:22px 22px 0 0;background:#1a1714}
.axl .lpbg .im img{position:absolute;inset:0;width:100%!important;height:100%!important;object-fit:cover;margin:0!important;transition:transform .6s}
.axl .lpbg .c:hover .im img{transform:scale(1.04)}
.axl .lpbg .tx{padding:18px 20px 40px}
.axl .lpbg .k{display:block;font:700 10.5px/1.4 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.2em;color:#9A7B2E;margin:0 0 8px}
.axl .lpbg h3{font-size:17.5px;line-height:1.45;margin:0 0 8px;color:#1A1A1A}
.axl .lpbg .d{font-size:13.5px;line-height:1.7;color:#6b5f52;margin:0}
.axl .lpbg .cta{position:absolute;left:50%;bottom:-20px;transform:translateX(-50%);background:#fff;border:1px solid #E8D9B2;border-radius:40px;padding:12px 28px;font:700 13px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.1em;color:#9A7B2E;white-space:nowrap;box-shadow:0 6px 16px rgba(60,40,15,.12);transition:background .25s,color .25s,border-color .25s}
.axl .lpbg .c:hover .cta{background:#C8A24A;color:#111;border-color:#C8A24A}
.axl .lpbg .all{text-align:center;margin:30px 0 0}
.axl .lpbg .all a{font:700 13px/1 "Helvetica Neue","PingFang HK",Arial,sans-serif;letter-spacing:.12em;color:#9A7B2E!important;text-decoration:none!important;border-bottom:1px solid #C8A24A;padding-bottom:3px}
@media(max-width:760px){.axl .lpbg .grid{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:16px;scrollbar-width:none;padding:4px 4px 28px;justify-content:flex-start}.axl .lpbg .grid::-webkit-scrollbar{display:none}.axl .lpbg .c{flex:0 0 84%;scroll-snap-align:center}.axl .lpbg .grid:has(.c:only-child){justify-content:center}.axl .lpbg .grid:has(.c:only-child) .c{flex-basis:92%}.axl .lpbg .c:hover{transform:none}}
</style>"""
def bcard(href, alt, k, t, d, cta):
    return ('<a class="c" href="' + href + '"><div class="im"><img src="' + BIMG + '" alt="' + alt + '" width="768" height="432" loading="lazy" decoding="async"></div>'
            '<div class="tx"><span class="k">' + k + '</span><h3>' + t + '</h3><p class="d">' + d + '</p></div><span class="cta">' + cta + '</span></a>')
bzh = ('<section class="s lpbg" id="guide"><div class="w"><div class="sh"><small>Christmas Journal</small><h2>聖誕派對攻略</h2><p>籌備聖誕派對前，先看看小食配搭、份量及預算建議。</p></div><div class="grid">'
       + bcard(B2, '聖誕小食及派對食物推介：烤火雞、烤牛肉、聖誕蛋糕及馬卡龍', '聖誕小食 · 派對食物', '聖誕小食及派對食物推介｜香港人聖誕餐點準備攻略', '五類配搭、人數份量公式、預算及送貨小貼士。', '閱讀全文')
       + '</div><p class="all"><a href="https://aoaodelivery.com/blog/">查看全部文章 ›</a></p></div></section>\n')
ben = ('<section class="s lpbg" id="guide-en"><div class="w"><div class="sh"><small>Christmas Journal</small><h2>Christmas Party Guides</h2><p>Snack ideas, portions and budget tips before you plan your Christmas party.</p></div><div class="grid">'
       + bcard(B2, 'Christmas food and party snack ideas: roast turkey, roast beef, Christmas cake and macarons', 'CHRISTMAS SNACKS · PARTY FOOD', 'Christmas Food Ideas for Hong Kong Parties', 'Five food groups, portion guides, budgets and delivery tips.', 'Read more')
       + '</div><p class="all"><a href="https://aoaodelivery.com/blog/">View all articles ›</a></p></div></section>\n')
# 手機版＋預留位置＋眉題改 Kitchen AO Blog（2026-12-06）
bcss = bcss.replace('</style>', """
.axl .lpbg .c.soon{box-shadow:none;border:1px dashed #D9C89A;background:#FFFDF8;cursor:default}
.axl .lpbg .c.soon:hover{transform:none;box-shadow:none}
.axl .lpbg .c.soon .im{display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#1a1714 0%,#2a2219 100%)}
.axl .lpbg .c.soon .im span{font:italic 400 26px/1 Baskerville,"Baskerville Old Face",Georgia,serif;color:#E4C77E;letter-spacing:.04em}
.axl .lpbg .c.soon .cta{background:#FBF6EA;color:#b5a27a;border-color:#EADFC4;box-shadow:none}
.axl .lpbg .c.soon:hover .cta{background:#FBF6EA;color:#b5a27a;border-color:#EADFC4}
@media(max-width:760px){
.axl .lpbg .sh p{font-size:13.5px}
.axl .lpbg .grid{gap:14px;padding:4px 18px 30px;margin:0 -16px;scroll-padding:0 18px}
.axl .lpbg .c{flex:0 0 76%;border-radius:18px;scroll-snap-align:start}
.axl .lpbg .grid:has(.c:only-child) .c{flex-basis:88%}
.axl .lpbg .im{aspect-ratio:16/7.5;border-radius:18px 18px 0 0}
.axl .lpbg .tx{padding:14px 16px 34px}
.axl .lpbg .k{font-size:9.5px;letter-spacing:.14em;margin-bottom:6px}
.axl .lpbg h3{font-size:15.5px;line-height:1.4;margin-bottom:6px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.axl .lpbg .d{font-size:12.5px;line-height:1.6;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.axl .lpbg .cta{padding:10px 22px;font-size:12px;bottom:-17px}
.axl .lpbg .c.soon .im span{font-size:21px}
.axl .lpbg .all{margin-top:18px}
}
</style>""")
SOON_ZH = ('<div class="c soon" aria-hidden="true"><div class="im"><span>Coming Soon</span></div><div class="tx"><span class="k">聖誕攻略 · 即將推出</span><h3>更多聖誕派對攻略</h3><p class="d">新一篇聖誕攻略即將上架，敬請留意。</p></div><span class="cta">即將推出</span></div>')
SOON_EN = ('<div class="c soon" aria-hidden="true"><div class="im"><span>Coming Soon</span></div><div class="tx"><span class="k">CHRISTMAS GUIDES · COMING SOON</span><h3>More Christmas Party Guides</h3><p class="d">A new Christmas guide is on its way.</p></div><span class="cta">Coming soon</span></div>')
bzh = bzh.replace('<small>Christmas Journal</small>', '<small>Kitchen AO Blog</small>')
ben = ben.replace('<small>Christmas Journal</small>', '<small>Kitchen AO Blog</small>')
bzh = bzh.replace('<h2>聖誕派對攻略</h2>', '<h2>編輯推介｜聖誕到會必看攻略</h2>')
ben = ben.replace('<h2>Christmas Party Guides</h2>', '<h2>Editor’s Picks: Christmas Catering Guides</h2>')
bcss = bcss.replace('</style>', '.axl .lpbg .grid:has(.c:only-child){display:flex;justify-content:center;overflow:visible}.axl .lpbg .grid:has(.c:only-child) .c{flex:0 1 380px;max-width:380px}@media(max-width:760px){.axl .lpbg .grid:has(.c:only-child){margin:0;padding:4px 0 30px}.axl .lpbg .grid:has(.c:only-child) .c{flex:0 1 100%;max-width:420px}}</style>')
bcss = bcss.replace('</style>', '@media(max-width:760px){.axl .lpbg .grid,.axl .lpbg .grid:has(.c:only-child){display:flex;flex-direction:column;align-items:center;overflow:visible;scroll-snap-type:none;margin:0;padding:4px 0 30px;gap:44px}.axl .lpbg .grid .c,.axl .lpbg .grid:has(.c:only-child) .c{flex:0 0 auto;width:100%;max-width:380px}}</style>')
# 簡約版卡片：去眉題標籤及簡介，標題縮短（2026-12-06）
import re as _re
bzh = _re.sub(r'<span class="k">[^<]*</span><h3>[^<]*</h3><p class="d">[^<]*</p>', '<h3>聖誕小食及派對食物推介</h3>', bzh)
ben = _re.sub(r'<span class="k">[^<]*</span><h3>[^<]*</h3><p class="d">[^<]*</p>', '<h3>Christmas Party Food Ideas</h3>', ben)
bzh = bzh.replace('<p>籌備聖誕派對前，先看看小食配搭、份量及預算建議。</p>', '')
ben = ben.replace('<p>Snack ideas, portions and budget tips before you plan your Christmas party.</p>', '')
bcss = bcss.replace('</style>', '.axl .lpbg .tx{padding:18px 20px 36px;text-align:center}.axl .lpbg h3{margin:0;font-size:18px}@media(max-width:760px){.axl .lpbg .tx{padding:16px 16px 32px}.axl .lpbg h3{font-size:16.5px}}</style>')
bcss = bcss.replace('</style>', '.axl .lpbg .im,.axl .lpbg .grid .c .im{aspect-ratio:16/9!important}</style>')
i = s.find('<section class="s" id="pax"')
s = s[:i] + bcss + '\n' + bzh + css + '\n' + s[i:]
j = s.find('<section class="s" id="pax-en"')
s = s[:j] + ben + s[j:]

rep('<h2>按人數揀聖誕套餐</h2><p>輸入出席人數，即時建議合適的聖誕到會套餐。</p></div>\n',
    '<h2>按人數揀聖誕到會套餐</h2><p>三大系列適合 5 至 100 人，輸入出席人數，即時建議合適的聖誕到會套餐。</p></div>\n'
    '<div class="sr"><a href="#series"><span class="k">5 – 40 PAX</span><span class="n">聖誕寶藏箱</span><span class="m">煙燻慢煮美國牛翼板肉，復古寶箱盛載</span><span class="p"><b>HK$1,928 起</b><i>EARLY88 後 HK$1,697 起</i></span><span class="x">查看套餐 ›</span></a>'
    '<a href="#series"><span class="k">5 – 40 PAX</span><span class="n">聖誕金雞獻禮</span><span class="m">燒南乳香慢煮原隻黃油雞，專屬木箱盛載</span><span class="p"><b>HK$1,688 起</b><i>EARLY88 後 HK$1,485 起</i></span><span class="x">查看套餐 ›</span></a>'
    '<a href="#series"><span class="k">48 – 100 PAX</span><span class="n">聖誕開箱雙寶</span><span class="m">原隻黃油雞 × 煙燻牛翼板肉兩大主菜</span><span class="p"><b>HK$12,418 起</b><i>EARLY88 後 HK$10,928 起</i></span><span class="x">查看套餐 ›</span></a></div>\n')
zpx = '<tr><td>100 人以上</td><td>到會報價查詢</td><td></td></tr></tbody></table></div></section>'
rep(zpx, zpx.replace('</tbody></table></div></section>', '</tbody></table>'
    '<div class="pfx"><div><b>每位約</b>HK$226 至 386（原價）</div><div><b>供應及送貨</b>12 月 12 日至 27 日</div><div><b>早鳥優惠</b>12 月 13 日前 EARLY88 享 88 折</div><div><b>送貨</b>熱食保溫送到・全港送貨</div></div></div></section>'))

rep('<h2>Choose a Christmas Set by Headcount</h2><p>Enter your headcount for an instant Christmas catering set suggestion.</p></div>\n',
    '<h2>Choose a Christmas Catering Set by Headcount</h2><p>Three series for 5 to 100 guests. Enter your headcount for an instant Christmas catering set suggestion.</p></div>\n'
    '<div class="sr"><a href="#series-en"><span class="k">5 – 40 PAX</span><span class="n">Christmas Treasure Box</span><span class="m">Smoked slow-cooked US beef chuck flap in a vintage treasure box</span><span class="p"><b>From HK$1,928</b><i>From HK$1,697 with EARLY88</i></span><span class="x">View sets ›</span></a>'
    '<a href="#series-en"><span class="k">5 – 40 PAX</span><span class="n">Christmas Golden Roast</span><span class="m">Slow-cooked red beancurd whole yellow chicken in a wooden box</span><span class="p"><b>From HK$1,688</b><i>From HK$1,485 with EARLY88</i></span><span class="x">View sets ›</span></a>'
    '<a href="#series-en"><span class="k">48 – 100 PAX</span><span class="n">Christmas Twin Treasures</span><span class="m">Whole yellow chicken and smoked beef chuck flap, two showpiece mains</span><span class="p"><b>From HK$12,418</b><i>From HK$10,928 with EARLY88</i></span><span class="x">View sets ›</span></a></div>\n')
epx = '<tr><td>100+ guests</td><td>catering quote enquiry</td><td></td></tr></tbody></table></div></section>'
rep(epx, epx.replace('</tbody></table></div></section>', '</tbody></table>'
    '<div class="pfx"><div><b>PER GUEST</b>About HK$226 to 386 (original price)</div><div><b>AVAILABLE</b>12 to 27 December</div><div><b>EARLY BIRD</b>12% off with EARLY88 until 13 Dec</div><div><b>DELIVERY</b>Delivered hot across Hong Kong</div></div></div></section>'))

# 加配區 B2 卡已改為 KOL 下方的 Blog 卡區（2026-12-06）

zans = '聖誕派對菜單可按「小食、沙律、主菜、主食、甜品」五類配搭：開餐前先上方便拿取的一口小食暖場，例如雞翼、迷你漢堡及芝士拼盤，最後以一口甜品作結。'
zfq = '<details><summary>聖誕到會包括餐具嗎？</summary><p>落單時可選擇是否需要碟及餐具，亦可加配食物夾等用品。</p></details></div></div></section>'
rep(zfq, zfq.replace('</details></div></div></section>', '</details><details><summary>聖誕派對除了主菜，還應準備甚麼小食？</summary><p>' + zans + '詳細配搭可參考<a href="' + B2 + '">聖誕小食及派對食物推介</a>；聖誕套餐亦可直接加配單點小食。</p></details></div><p class="lupd">最後更新：2026 年 12 月 6 日</p></div></section>'))
eans = 'Plan your Christmas party menu around five groups: snacks, salads, mains, rice or pasta, and desserts. Start with easy-to-pick finger food such as chicken wings, mini burgers and a cheese platter, and finish with bite-sized desserts.'
efq = '<details><summary>Is cutlery included?</summary><p>You can choose plates and cutlery when ordering, and add serving tongs and other supplies.</p></details></div></div></section>'
rep(efq, efq.replace('</details></div></div></section>', '</details><details><summary>Besides the mains, what snacks should I prepare for a Christmas party?</summary><p>' + eans + ' You can also add à la carte snacks to any Christmas set.</p></details></div><p class="lupd">Last updated: 6 December 2026</p></div></section>'))

eq = '{\\"@type\\": \\"Question\\", \\"name\\": \\"Besides the mains, what snacks should I prepare for a Christmas party?\\", \\"acceptedAnswer\\": {\\"@type\\": \\"Answer\\", \\"text\\": \\"' + eans + ' You can also add à la carte snacks to any Christmas set.\\"}}'
zq = '{\\"@type\\": \\"Question\\", \\"name\\": \\"聖誕派對除了主菜，還應準備甚麼小食？\\", \\"acceptedAnswer\\": {\\"@type\\": \\"Answer\\", \\"text\\": \\"' + zans + '聖誕套餐亦可直接加配單點小食。\\"}}'
rep('and add serving tongs and other supplies.\\"}}]}":"', 'and add serving tongs and other supplies.\\"}}, ' + eq + ']}":"')
rep('亦可加配食物夾等用品。\\"}}]}";', '亦可加配食物夾等用品。\\"}}, ' + zq + ']}";')

rep('聖誕大餐外送覆蓋全港', '聖誕到會外送覆蓋全港')
rep('We deliver Christmas dinners across Hong Kong', 'We deliver Christmas catering across Hong Kong')
assert '→' not in s
open(sys.argv[2], 'w', encoding='utf-8').write(s)
print('ok', len(s))

# ===== 2026-12-06：標題結構＋產品結構化資料＋圖片 alt =====
import re as _re2
s = open(sys.argv[2], encoding='utf-8').read()
# 1) 餐牌卡及套餐介紹 slider 的產品名 H2 改 H3
n0 = s.count('<h2')
s = _re2.sub(r'<h2 (style="text-align:center !important;font-family:\'Songti TC\'[^"]*")>(聖誕開箱雙寶套餐|Christmas Twin Treasures Set)</h2>', r'<h3 \1>\2</h3>', s)
s = _re2.sub(r'(<p class="vd" style="margin-top:0">[^<]*</p>)<h2>([^<]*)</h2>', r'\1<h3 class="pdh">\2</h3>', s)
print('H2 減少', n0 - s.count('<h2'))
css2 = '<style>.bxl .pd h3.pdh{font-weight:400;font-size:clamp(24px,2.6vw,32px);line-height:1.35;margin:6px 0 8px;text-align:left}@media(max-width:640px){.bxl .pd h3.pdh{font-size:22px}}</style>\n'
k = s.find('<div class="ao-zh"')
s = s[:k] + css2 + s[k:]
# 2) 聖誕樹拼盤圖片 alt
s = s.replace('<img class="t1" src="https://aoaodelivery.com/wp-content/uploads/2026/11/xmas-tree-platter-1-t.webp" alt=""', '<img class="t1" src="https://aoaodelivery.com/wp-content/uploads/2026/11/xmas-tree-platter-1-t.webp" alt="聖誕樹芝士火腿拼盤"')
s = s.replace('<img class="t2" src="https://aoaodelivery.com/wp-content/uploads/2026/11/xmas-tree-platter-2-t.webp" alt=""', '<img class="t2" src="https://aoaodelivery.com/wp-content/uploads/2026/11/xmas-tree-platter-2-t.webp" alt="聖誕樹芝士火腿拼盤近鏡：Coppa、Salame、Pepperoni 及水牛芝士"')
# 3) 產品結構化資料（ItemList＋Product＋AggregateOffer），按語言輸出
import json as _json
U = 'https://aoaodelivery.com'
def plist(en):
    p = U + ('/en' if en else '')
    items = [
        ('Christmas Treasure Box · Smoked Slow-Cooked US Beef Chuck Flap Feast' if en else '聖誕寶藏箱．煙燻慢煮美國牛翼板肉盛宴', '/product-category/christmas-party-catering-set/treasure-box-beef/', '/wp-content/uploads/2026/11/20_26xmas-beef-box-768x768.jpg', 1928, 9888, 6,
         'Christmas catering set for 5 to 40 guests with smoked slow-cooked US beef chuck flap in a vintage treasure box and eight new Christmas dishes.' if en else '5 至 40 人聖誕到會套餐，主菜為寶箱煙燻慢煮美國牛翼板肉，配八款聖誕新菜。'),
        ('Christmas Golden Roast · Slow-Cooked Red Beancurd Whole Yellow Chicken' if en else '聖誕金雞獻禮．燒南乳香慢煮原隻黃油雞', '/product-category/christmas-party-catering-set/golden-roast-chicken/', '/wp-content/uploads/2026/11/20_26xmas-chicken-2-768x768.jpg', 1688, 9288, 6,
         'Christmas catering set for 5 to 40 guests with a slow-cooked red beancurd whole yellow chicken in a wooden box and eight new Christmas dishes.' if en else '5 至 40 人聖誕到會套餐，主菜為燒南乳香慢煮原隻黃油雞，配八款聖誕新菜。'),
        ('Christmas Twin Treasures · Whole Yellow Chicken × Smoked US Beef Chuck Flap' if en else '聖誕開箱雙寶．燒南乳香慢煮原隻黃油雞 × 煙燻慢煮美國牛翼板肉', '/product-category/christmas-party-catering-set/twin-treasures-chicken-beef/', '/wp-content/uploads/2026/11/2026-XMAS-IG-16-768x960.jpg', 12418, 22888, 4,
         'Christmas catering set for 48 to 100 guests with both signature mains and eight new Christmas dishes.' if en else '48 至 100 人聖誕到會套餐，同時送上原隻黃油雞及煙燻美國牛翼板肉兩大主菜，配八款聖誕新菜。'),
    ]
    out = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Christmas Catering Sets 2026' if en else '2026 聖誕到會套餐', 'itemListElement': []}
    for i, (n, path, img, lo, hi, cnt, d) in enumerate(items, 1):
        out['itemListElement'].append({'@type': 'ListItem', 'position': i, 'item': {
            '@type': 'Product', 'name': n, 'description': d, 'image': U + img, 'url': p + path,
            'brand': {'@type': 'Brand', 'name': 'Kitchen AO'},
            'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'HKD', 'lowPrice': str(lo), 'highPrice': str(hi), 'offerCount': str(cnt), 'availability': 'https://schema.org/InStock'}}})
    return _json.dumps(out, ensure_ascii=False)
js = '<script>(function(){var en=/^en/i.test(document.documentElement.lang||""),s=document.createElement("script");s.type="application/ld+json";s.text=en?' + _json.dumps(plist(True), ensure_ascii=False) + ':' + _json.dumps(plist(False), ensure_ascii=False) + ';document.head.appendChild(s);})();</script>\n'
s = s.rstrip('\n') + '\n' + js
assert '→' not in s
open(sys.argv[2], 'w', encoding='utf-8').write(s)
print('ok2', len(s))

# ===== 2026-12-06：價錢跟產品頁（WooCommerce）=====
s = open(sys.argv[2], encoding='utf-8').read()
fix = [
    ('data-p="5,388" data-e="4,741"', 'data-p="5,588" data-e="4,917"'),
    ('data-p="4,588" data-e="4,037"', 'data-p="4,548" data-e="4,002"'),
    ('data-p="15,368" data-e="13,524"', 'data-p="15,638" data-e="13,761"'),
    ('金雞獻禮 HK$5,388', '金雞獻禮 HK$5,588'), ('Golden Roast HK$5,388', 'Golden Roast HK$5,588'),
    ('寶藏箱 HK$4,588', '寶藏箱 HK$4,548'), ('Treasure Box HK$4,588', 'Treasure Box HK$4,548'),
    ('開箱雙寶（HK$15,368）', '開箱雙寶（HK$15,638）'), ('Twin Treasures (HK$15,368)', 'Twin Treasures (HK$15,638)'),
    ('HK$226 至 386', 'HK$229 至 386'), ('HK$226 to 386', 'HK$229 to 386'),
]
for a, b in fix:
    c = s.count(a)
    print(c, a)
    assert c >= 1, a
    s = s.replace(a, b)
for bad in ['5,388', '4,588', '15,368', '4,741', '4,037', '13,524', '226 至', '226 to']:
    assert bad not in s, bad
open(sys.argv[2], 'w', encoding='utf-8').write(s)
print('ok3')

# ===== 2026-12-06：H1 內文縮短＋首句放價錢日期；書面語 =====
s = open(sys.argv[2], encoding='utf-8').read()
old_zh = '<p>Kitchen AO 聖誕到會套餐專為 5 至 100 人的聖誕聚會而設，由家庭聖誕大餐、好友派對到公司聖誕派對，都可以按人數揀選。今年三大系列分別以寶箱煙燻慢煮美國牛翼板肉、燒南乳香慢煮原隻黃油雞為主角，配前菜、沙律、意粉及飯和甜品，一份聖誕到會餐單就能照顧全場賓客。不論是在家慶祝的聖誕節到會，還是公司 Xmas 到會，網上揀好套餐即可預訂，聖誕外賣直送府上或辦公室。'
new_zh = '<p>2026 年 Kitchen AO 聖誕到會套餐 HK$1,688 起，適合 5 至 100 人，12 月 12 日至 27 日熱食保溫送到全港。主菜為煙燻慢煮美國牛翼板肉及燒南乳香慢煮原隻黃油雞，家庭聖誕大餐及公司聖誕派對均適用，網上即可預訂。'
old_en = "<p>Kitchen AO brings Christmas catering in Hong Kong to gatherings of 5 to 100 guests, from family Christmas dinners and parties with friends to office Christmas parties. Simply choose by headcount. This year's three series star our smoked slow-cooked US beef chuck flap in a treasure box and a slow-cooked red beancurd whole yellow chicken, with starters, salads, pasta and rice, and dessert. Whether it is Xmas catering at home or Xmas party catering for the office, you can book it all online."
new_en = "<p>Kitchen AO Christmas catering sets for 2026 start from HK$1,688 for 5 to 100 guests, delivered hot across Hong Kong from 12 to 27 December. The mains are smoked slow-cooked US beef chuck flap and slow-cooked red beancurd whole yellow chicken, ideal for family dinners and office Christmas parties. Book online in minutes."
for a, b in [(old_zh, new_zh), (old_en, new_en)]:
    assert s.count(a) == 1, a[:30]
    s = s.replace(a, b)
fix = [
    ('按人數揀聖誕到會套餐', '按人數選聖誕到會套餐'),
    ('按人數揀聖誕套餐', '按人數選聖誕到會套餐'),
    ('按場合揀套餐', '按場合選套餐'),
    ('按人數揀套餐', '按人數選套餐'),
    ('揀家庭聖誕套餐', '選購家庭聖誕套餐'),
    ('應揀哪個套餐', '應選哪個套餐'),
    ('>按人數揀<', '>按人數選<'),
    ('提早幾多日預訂', '提早多少日預訂'),
    ('左右滑動睇更多', '左右滑動查看更多'),
]
for a, b in fix:
    c = s.count(a); print(c, a); assert c >= 1, a
    s = s.replace(a, b)
t = _re.sub(r'/\*.*?\*/', '', s, flags=_re.S)
for bad in ['揀', '幾多', '睇', '嘅', '唔']:
    assert bad not in t, bad
open(sys.argv[2], 'w', encoding='utf-8').write(s)
print('ok4')
