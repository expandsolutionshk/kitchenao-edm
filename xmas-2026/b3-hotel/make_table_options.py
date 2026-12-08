# B3 比較表：3 個設計方案（同一頁）
from bs4 import BeautifulSoup
s=open('b3-hotel-christmas-turkey-BLOG-WORDPRESS.html',encoding='utf-8').read()
i=s.index('<table class="ao-rtable b3t"'); j=s.index('</table>',i)+8
CUR=s[i:j]
soup=BeautifulSoup(CUR,'html.parser')
R=[]
for tr in soup.select('tbody tr'):
    td=tr.find_all('td')
    rh=td[0]; a=rh.find('a'); en=rh.find('small',class_='en'); pick=rh.find('small',class_='pick')
    c=td[1]; sm=c.find_all('small'); menu=''; note=''
    for x in sm:
        if 'nt' in (x.get('class') or []): note=x.decode_contents()
        else: menu=x.decode_contents()
    typ=''.join(t for t in c.find_all(string=True,recursive=False)).strip()
    pr=td[3]; pb=pr.find('b').get_text(); ps=pr.find('small'); ps=ps.decode_contents() if ps else ''
    R.append(dict(name=a.get_text(),href=a.get('href'),en=en.get_text() if en else '',pick=bool(pick),typ=typ,menu=menu,note=note,
                  pax=td[2].get_text(),price=pb,psub=ps,per=td[4].get_text(),deliv=td[5].get_text(),kao='kao' in (tr.get('class') or [])))
def tclass(t): return 'party' if '多款主菜' in t or '派對' in t else 'side'
def dcls(d): return 'yes' if ('送' in d and '自取' not in d) else 'no'

# ---- B：卡片 ----
def card(r):
    return (f'<article class="oc {"kao" if r["kao"] else ""}"><header><div><b>{r["name"]}</b><small>{r["en"] or ("🎄 編輯私心之選" if r["kao"] else "")}</small></div>'
            f'<span class="dl {dcls(r["deliv"])}">{r["deliv"]}</span></header>'
            f'<div class="ob"><span class="tp {tclass(r["typ"])}">{r["typ"]}</span>'
            f'<div class="nums"><div><small>人數</small><b>{r["pax"]}</b></div><div><small>價錢</small><b class="pz">{r["price"]}</b></div><div><small>每位</small><b>{r["per"]}</b></div></div>'
            +(f'<p class="ps">{r["psub"]}</p>' if r["psub"] else '')
            +(f'<p class="mn">{r["menu"]}</p>' if r["menu"] else '')
            +(f'<p class="nt">{r["note"]}</p>' if r["note"] else '')+'</div></article>')
B='<div class="ogrid">'+''.join(card(r) for r in R)+'</div>'

# ---- C：精簡表＋展開菜式 ----
def crow(r):
    det=''
    if r['menu'] or r['note'] or r['psub']:
        det=(f'<details><summary>查看菜式及優惠</summary>'+(f'<p>{r["menu"]}</p>' if r['menu'] else '')+(f'<p class="ps">{r["psub"]}</p>' if r['psub'] else '')+(f'<p class="nt">{r["note"]}</p>' if r['note'] else '')+'</details>')
    return (f'<tr class="{"kao" if r["kao"] else ""}"><td class="h"><b>{r["name"]}</b><small>{r["en"] or ("🎄 編輯私心之選" if r["kao"] else "")}</small></td>'
            f'<td><span class="tp {tclass(r["typ"])}">{r["typ"]}</span>{det}</td><td class="n">{r["pax"]}</td><td class="n"><b class="pz">{r["price"]}</b><small>{r["per"]}／位</small></td>'
            f'<td class="n"><span class="dl {dcls(r["deliv"])}">{r["deliv"]}</span></td></tr>')
C=('<div class="ctw"><table class="ct"><thead><tr><th>酒店</th><th>內容</th><th>人數</th><th>價錢</th><th>送貨</th></tr></thead><tbody>'
   +''.join(crow(r) for r in R)+'</tbody></table></div>')

# 現有方案：取 blog 內 CSS 相關規則
import re
css_cur=' '.join(re.findall(r'\.ao-rtable[^{]*\{[^}]*\}|\.b2x \.b3t[^{]*\{[^}]*\}|\.b2x \.b3tw\{[^}]*\}|\.b2x small\.nt\{[^}]*\}|\.b2x \.b3t td small\.nt,\.b2x small\.nt\{[^}]*\}',s))
CSS='''
body{margin:0;background:#F4EFE6;font-family:-apple-system,"PingFang HK","Microsoft JhengHei",sans-serif;color:#3f3a33}
.wrap{max-width:900px;margin:0 auto;padding:24px 16px}
h1{font-size:22px;margin:0 0 6px}.lead{color:#666;font-size:14px;margin:0 0 22px}
.opt{background:#fff;border-radius:14px;padding:18px;margin:0 0 30px}.opt h2{font-size:18px;margin:0 0 4px}.opt .d{font-size:13.5px;color:#7a6f61;margin:0 0 14px}
.b2x .b3tw{overflow-x:auto;border:1px solid #EBE3D2;border-radius:10px}
.ao-rtable{width:100%;border-collapse:collapse;font-size:14.5px}
.tp{display:inline-block;font-size:12.5px;font-weight:800;padding:3px 10px;border-radius:20px;white-space:nowrap}
.tp.party{background:#B03426;color:#fff}.tp.side{background:#F3E4BD;color:#6b4e12}
.dl{display:inline-block;font-size:12.5px;font-weight:800;padding:3px 10px;border-radius:20px;white-space:nowrap}
.dl.yes{background:#E6F3EA;color:#1f6b3a}.dl.no{background:#F1ECE4;color:#6b6257}
.pz{color:#1A1A1A;font-size:17px}.ps{color:#9A7B2E;font-size:12.5px;margin:4px 0 0;line-height:1.55}.nt{color:#B03426;font-weight:700;font-size:12.5px;margin:6px 0 0;line-height:1.55}
.mn{font-size:12.5px;line-height:1.7;color:#5c544a;margin:8px 0 0}.mn b{color:#9A7B2E}
/* B cards */
.ogrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.oc{border:1px solid #EADFC8;border-radius:14px;overflow:hidden;background:#FFFDF8;display:flex;flex-direction:column}
.oc header{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;padding:12px 14px;background:#1A1A1A;color:#F7CE46}
.oc header b{display:block;font-size:16px}.oc header small{display:block;font-size:11.5px;color:#D9C48A;margin-top:2px}
.oc .ob{padding:12px 14px 14px}
.oc .nums{display:grid;grid-template-columns:1fr 1.3fr 1fr;gap:8px;margin:10px 0 0;padding:10px 0;border-top:1px dashed #E8D9B2;border-bottom:1px dashed #E8D9B2}
.oc .nums small{display:block;font-size:11.5px;color:#9A8f7e}.oc .nums b{font-size:15px}
.oc.kao{border:2px solid #C8A24A;background:#FFF6DD}.oc.kao header{background:linear-gradient(135deg,#B03426,#7E1A12);color:#fff}
@media(max-width:640px){.ogrid{grid-template-columns:1fr}}
/* C compact */
.ctw{overflow-x:auto;border:1px solid #EBE3D2;border-radius:12px}
.ct{width:100%;border-collapse:collapse;font-size:14.5px;min-width:560px}
.ct th{background:#FBF5E6;color:#6b4e12;text-align:left;padding:10px 12px;font-size:13px;border-bottom:2px solid #C8A24A}
.ct td{padding:12px;border-top:1px solid #F0E7D6;vertical-align:top}
.ct tbody tr:nth-child(even) td{background:#FFFCF6}
.ct td.h b{display:block;color:#1A1A1A}.ct td.h small{display:block;font-size:11.5px;color:#9a8f7e}
.ct td.n{white-space:nowrap}.ct td.n small{display:block;font-size:12px;color:#8a8073}
.ct details{margin-top:6px}.ct summary{cursor:pointer;font-size:12.5px;color:#9A7B2E;font-weight:700}
.ct details p{font-size:12.5px;line-height:1.7;margin:6px 0 0}.ct details p b{color:#9A7B2E}
.ct tr.kao td{background:#FFF3D6!important;border-top:2px solid #C8A24A}
'''
page=(f'<!doctype html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>B3 比較表設計方案</title><style>{CSS}{css_cur}</style></head><body><div class="wrap">'
 '<h1>B3 酒店到會比較表｜3 個設計方案</h1><p class="lead">內容相同，只換版面。手機請收窄視窗或用手機開啟。</p>'
 f'<section class="opt"><h2>方案 A：現有表格（金色酒店欄）</h2><p class="d">資料最齊，一眼比較所有數字；菜式清單令表格較長，手機要左右滑動。</p><div class="b2x"><div class="b3tw">{CUR}</div></div></section>'
 f'<section class="opt"><h2>方案 B：卡片式（每間酒店一張卡）</h2><p class="d">電腦版兩欄、手機一欄，毋須左右滑動；人數、價錢、每位排成一行，菜式放卡內。適合手機閱讀。</p>{B}</section>'
 f'<section class="opt"><h2>方案 C：精簡表格＋展開菜式</h2><p class="d">表格只留重點數字，菜式及優惠收在「查看菜式及優惠」內，表格短而整齊；內容類型及送貨用顏色標籤區分。</p>{C}</section>'
 '</div></body></html>')
open('b3-table-options.html','w',encoding='utf-8').write(page); print(len(R),len(page))
