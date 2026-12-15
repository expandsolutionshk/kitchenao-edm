# 聖誕禮物 Blog（B3／B4）共用：B2 版型外殼（封面＋右側聖誕欄）、產品卡、檢查
import re, json, html, urllib.parse as up, os
HERE = os.path.dirname(os.path.abspath(__file__))
U = 'https://aoaodelivery.com'; UP = U + '/wp-content/uploads/'
IN = 'target="_blank" rel="noopener"'
EX = 'target="_blank" rel="nofollow noopener"'
E = html.escape
B2 = open('/sessions/great-festive-darwin/mnt/Downloads/b2-christmas-food-hong-kong-WORDPRESS.html', encoding='utf-8').read()
CSS0 = open(os.path.join(HERE, 'style.css'), encoding='utf-8').read()
EK = open(os.path.join(HERE, 'ekv.css'), encoding='utf-8').read()
LOGO = open(os.path.join(HERE, 'logo.html'), encoding='utf-8').read()

GIFT_CSS = '''
.b2x .aoq .ans .tw{margin:10px 0 0!important}
.b2x .aoq .ans .tw td{background:#fff!important;color:#3f3a33!important;font-size:14.5px!important;line-height:1.7!important}
.b2x .aoq .ans .tw td:first-child{color:#1A1A1A!important;font-weight:800;white-space:nowrap;background:#FBF7EE!important}
.aoq .gifts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:10px 0 22px;counter-reset:gf}
.aoq .gf{counter-increment:gf;background:#fff;border:1px solid #E8DFCC;border-radius:14px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 2px 10px rgba(60,40,10,.05);transition:box-shadow .2s,transform .2s}
.aoq .gf:hover{box-shadow:0 8px 22px rgba(60,40,10,.12);transform:translateY(-2px)}
.aoq .gf .ph{position:relative;background:#fff;aspect-ratio:1/1;width:100%;border-bottom:1px solid #F1EADB}
.aoq .gf .ph:before{content:counter(gf);position:absolute;z-index:2;left:10px;top:10px;min-width:26px;height:26px;padding:0 6px;border-radius:13px;background:radial-gradient(circle at 35% 30%,#E04A3F 0,#B3261E 60%,#7E1712 100%);color:#fff;font:800 12.5px/26px -apple-system,"PingFang HK","Helvetica Neue",Arial,sans-serif;text-align:center;font-variant-numeric:tabular-nums;box-shadow:0 0 0 2px #fff,0 0 0 3px #C8A24A}
.b2x .aoq .gf .ph{overflow:hidden}
.b2x .aoq .gf .ph img{position:absolute!important;left:12%!important;top:12%!important;width:76%!important;height:76%!important;max-width:76%!important;max-height:76%!important;object-fit:contain!important;object-position:50% 50%!important;margin:0!important;padding:0!important;border:0!important;border-radius:0!important;box-shadow:none!important;display:block!important;background:#fff!important}
.aoq .gf .ph.st{padding:0}.aoq .gf .ph.st:before{color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.6);z-index:1}
.b2x .aoq .gf .ph.st img{left:0!important;top:0!important;width:100%!important;height:100%!important;max-width:100%!important;max-height:100%!important;object-fit:cover!important}
.aoq .gf .ph .tier{position:absolute;right:8px;top:8px;background:#1A1A1A;color:#F7CE46;font-size:11.5px;font-weight:800;padding:3px 8px;border-radius:20px;line-height:1.3;z-index:1}
.aoq .gf .ph .sm{position:absolute;right:8px;bottom:8px;background:rgba(0,0,0,.55);color:#fff;font-size:11px;padding:2px 7px;border-radius:10px}
.aoq .gf .tx{padding:12px 14px 14px;display:flex;flex-direction:column;flex:1;gap:6px}
.aoq .gf .br{font-size:11px;font-weight:700;letter-spacing:.14em;color:#A8873A;text-transform:uppercase;line-height:1.3;display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}
.b2x .aoq .gf h3,.b2x .aoq .gf h4{font-size:15.5px!important;line-height:1.5!important;font-weight:700!important;letter-spacing:.01em!important;margin:0!important;color:#2B2722!important;padding:0!important;border:0!important;background:none!important;min-height:2.9em;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.b2x .aoq .gf h3:before,.b2x .aoq .gf h4:before,.b2x .aoq .gf h3:after,.b2x .aoq .gf h4:after{display:none!important}
.aoq .gf .pr{display:flex;flex-wrap:wrap;gap:4px 8px;align-items:baseline;line-height:1.2}
.aoq .gf .pr strong{font-size:18px;font-weight:900;color:#A8322A}
.aoq .gf .pr s{color:#9a917e;font-size:13px}
.aoq .gf .pr small{font-size:11.5px;color:#8a8070;border:1px solid #E1D6BE;border-radius:4px;padding:1px 5px}
.b2x .aoq .gf p.ds,.b2x .aoq .gf p.inc{font-size:14px!important;line-height:1.65!important;margin:0!important;color:#5c544a!important;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.b2x .aoq .gf p.inc{font-size:13px!important;color:#7a7060!important;background:#FBF7EE;border-radius:8px;padding:6px 8px!important;-webkit-line-clamp:4}
.aoq .gf .vh{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.aoq .gf .go{margin-top:auto;display:block;text-align:center;font-size:13.5px;font-weight:800;color:#1A1A1A!important;text-decoration:none!important;border:1.5px solid #1A1A1A;border-radius:30px;padding:7px 10px}
.aoq .gf .go:hover{background:#1A1A1A;color:#F7CE46!important}
.aoq .gf .go.na{border-color:#E1D6BE;color:#8a8070!important;font-weight:600}
@media(max-width:900px){.aoq .gifts{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:480px){.aoq .gifts{gap:10px}.aoq .gf .tx{padding:10px 10px 12px;gap:5px}.b2x .aoq .gf h3,.b2x .aoq .gf h4{font-size:14px!important}.aoq .gf .pr strong{font-size:16px}.b2x .aoq .gf p.ds{font-size:13px!important;-webkit-line-clamp:4}.b2x .aoq .gf p.inc{display:none}.aoq .gf .ph .tier{font-size:10.5px;padding:2px 6px}.aoq .gf .br{font-size:10.5px;letter-spacing:.06em}.aoq .gf .go{font-size:12.5px;padding:6px 6px}}
.b2x .aoq .gf h3,.b2x .aoq .gf h4,.b2x .aoq .gf p.ds,.b2x .aoq .gf p.inc{display:block!important;-webkit-line-clamp:unset!important;overflow:visible!important}
@media(min-width:768px){.b2x .aoq .tbar{flex-wrap:wrap;overflow-x:visible}.b2x .aoq .tbar button{flex:1 1 auto!important;flex-direction:column!important;align-items:center!important;padding:9px 10px!important;font-size:14px!important;gap:2px!important}}
.b2x .aoq .tw:not(.btab) table:has(thead th:nth-child(2):last-child){min-width:0!important}.b2x .aoq .tw:not(.btab) table:has(thead th:nth-child(2):last-child) td:last-child,.b2x .aoq .tw:not(.btab) table:has(thead th:nth-child(2):last-child) th:last-child{white-space:nowrap;text-align:right;width:1%}.b2x .aoq .tw:not(.btab):has(table thead th:nth-child(2):last-child){overflow-x:visible}
.aoq h3.grp{margin:22px 0 4px!important}
'''

BRANDS = ['Ariana Grande × Swarovski', 'Moleskine × Kaweco', 'Jo Malone London', 'Charlotte Tilbury', 'Samuel Ashley', 'Le Creuset', 'Just Bloom', 'Zara Home', 'Furu Furu',
 'LOG-ON', 'MUJI', 'IKEA', 'Donki', 'Nikka', 'LANEIGE', 'Dior', 'Pandora', 'Coach', 'Panasonic', 'Francfranc', 'Jo Malone', 'CABEAU', 'M&S', 'Xiaomi', 'Yaber', 'Boneco', 'PETKIT', 'Kodak PIXPRO', 'Momax', 'Sony', 'WPM', 'Casio',
 'Razer', 'Yamaha', 'Apple', '小米', 'Moleskine', '梁蘇記', 'Nike', 'OSIM', 'Yaber', 'Nespresso', 'Philips', 'Boneco', '新雅', 'LEGO', 'DOMYOS', 'YASHICA', 'LUSH', 'CASETiFY',
 'RUFFWEAR', 'PETKIT', 'Kodak', 'Samsonite', 'Logitech']
def _split(name):
    if name.startswith('Miss Dior'): return 'Dior', name
    if name.startswith('卡坦島'): return 'CATAN', name
    for b in sorted(BRANDS, key=len, reverse=True):
        if name.startswith(b):
            t = name[len(b):].strip()
            return b, (t if len(t) > 3 else name)
    return '', name
def _num(x):
    try: return float(str(x).replace(',', ''))
    except: return 0
def _tier(p):
    return 'HK$100 以下' if p < 100 else '$100–299' if p < 300 else '$300–599' if p < 600 else '$600–1,099' if p < 1100 else '$1,100 以上'
def gift(name, price, desc, url, imgurl, sale=None, alt=None, sub=None, h='h3', stock=False, shop=None):
    """產品卡（統一版面）：編號、預算標籤、品牌、產品名、價錢、簡介、官網按鈕。"""
    br, title = _split(name)
    eff = _num(sale) if sale else _num(price)
    pr = f'<strong>HK${sale or price}</strong><small>參考價</small>'
    img = (f'<img src="{E(imgurl)}" alt="{E(alt or name)}" loading="lazy" referrerpolicy="no-referrer">' if imgurl else '')
    ph = f'<div class="ph{" st" if stock else ""}">{img}<span class="tier">{_tier(eff)}</span>' + ('<span class="sm">示意圖</span>' if stock else '') + '</div>'
    go = f'<a class="go" href="{E(url)}" {EX}>{("零售店：" + shop) if shop else "官方網站"} ›</a>' if url else '<span class="go na">門市有售</span>'
    inc = (f'<p class="inc">包括：{"、".join(sub)}</p>') if sub else ''
    return f'<div class="gf">{ph}<div class="tx">' + (f'<span class="br">{br}</span>' if br else '') + (f'<{h}><span class="vh">{br} </span>{title}</{h}>' if br and title != name else f'<{h}>{name}</{h}>') + f'<div class="pr">{pr}</div><p class="ds">{desc}</p>{inc}{go}</div></div>'

SF = '<svg class="sf" style="{p}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M12 5l-2-2M12 5l2-2M12 19l-2 2M12 19l2 2" stroke="currentColor" stroke-width="1.4" fill="none" stroke-linecap="round"/></svg>'
def xcta(text, href, label, img=None, eyebrow='CHRISTMAS CATERING 2026'):
    m = re.match(r'(.+?[？！。])(.*)$', text)
    head, sub = (m.group(1), m.group(2).strip()) if m and m.group(2).strip() else (text, '')
    if len(sub) > 24:
        mid = len(sub) / 2
        cut = [i for i, ch in enumerate(sub) if ch in '，！？。；' and 6 < i < len(sub) - 4]
        if cut:
            k = min(cut, key=lambda i: abs(i - mid))
            sub = sub[:k + 1] + '<br>' + sub[k + 1:]
    sub = f'<span>{sub}</span>' if sub else ''
    return (f'<div class="xcta xbg">{SF.format(p="left:22px;top:20px;width:26px")}{SF.format(p="right:28px;bottom:22px;width:18px")}'
            f'<small>{eyebrow}</small><b>{head}</b>{sub}<a href="{U}{href}" {IN}>{label}</a></div>')

def faq_html(FAQ):
    return ''.join(f'<details class="faq"{" open" if k == 0 else ""}><summary>{q}</summary><div class="a">{a}</div></details>' for k, (q, a) in enumerate(FAQ))

def faq_ld(FAQ):
    strip = lambda s: re.sub('<[^>]+>', '', s)
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]}, ensure_ascii=False) + '</script>'


def _blocks(html):
    """拆出 aside 內最外層 div（按 div 配對）"""
    out=[]; i=0
    while True:
        j=html.find('<div', i)
        if j<0: break
        depth=0; k=j
        for m in re.finditer(r'<(/?)div\b[^>]*>', html[j:]):
            depth += -1 if m.group(1) else 1
            if depth==0: k=j+m.end(); break
        out.append(html[j:k]); i=k
    return out

def _reorder_aside(tail):
    a=tail.find('<aside>'); b=tail.find('</aside>', a)
    inner=tail[a+7:b]
    bl=_blocks(inner)
    get=lambda c: next(x for x in bl if x.startswith(f'<div class="{c}'))
    au, sbx, b2b, stick = get('sb sb-au'), get('sb sbx'), get('sb sb-b2b'), get('stick')
    sub=_blocks(stick[stick.find('>')+1:-6])
    toc=next(x for x in sub if 'stoc' in x[:40]); wa=next(x for x in sub if 'sb-wa' in x[:40])
    # 參考 qivation iaq1-full-sidebar：推廣區塊在上，目錄＋WhatsApp 置於 sticky 區跟住捲動
    new='\n'+au+'\n'+sbx+'\n'+b2b+'\n<div class="stick">'+toc+'\n'+wa+'</div>\n'
    return tail[:a+7]+new+tail[b:]

def wrap(out_path, KV, TOC, BODY, FAQ, date, read, sb_wa='聖誕派對想配搭菜單？'):
    """KV=dict(mh,kk,h,nb,ns,tg,img,alt,pos)；TOC=[(id,no,title) 或 ('pt',小標,標題)]"""
    i_kv = B2.index('<div class="kvw">'); head = B2[:i_kv]
    i_tb = B2.index('<div class="tb">'); i_tbend = B2.index('</div></div></div>', i_tb) + 18
    tail = B2[B2.index('</main>'):]
    ek = EK + ('.ao-ekv.a .ph{position:relative}.ao-ekv.a .ph .lgp{position:absolute;right:2.2cqw;top:2.2cqw;z-index:2;padding:max(5px,.8cqw) max(9px,1.4cqw);border-radius:40px;box-shadow:0 2px 8px rgba(0,0,0,.18)}'
               '.ao-ekv.a .ph .lgp .lo{height:max(16px,2.2cqw)!important;width:auto!important;max-width:none!important}.ao-ekv.a .mh{overflow:hidden}'
               f'.ao-ekv.a .ph .bg{{object-position:{KV.get("pos","50% 50%")}}}.ao-ekv.a .h{{white-space:nowrap;font-size:{KV.get("hs","8.2cqw")};letter-spacing:0}}.ao-ekv.a .tg{{white-space:nowrap;letter-spacing:0;font-size:max(10.5px,1.75cqw)}}'
               '@container (max-width:600px){.ao-ekv.a .ph .lgp{right:4cqw;top:4cqw;padding:1.2cqw 2.4cqw}.ao-ekv.a .ph .lgp .lo{height:max(16px,3.6cqw)!important}.ao-ekv.a .tg{font-size:3.4cqw}}')
    chars = ''.join(sorted(set(KV.get('kk','') + KV.get('h','') + KV.get('ns','') + KV.get('tg','') + KV.get('nb',''))))
    ft = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;900&family=Playfair+Display:ital,wght@1,900&display=swap&text=' + up.quote(chars, safe='') + '">'
    kv = KV['html'] if KV.get('html') else (ft + '<style>' + ek + '</style><div class="ao-ekv a"><div class="f"><div class="pp"><div class="mh"><span>' + KV['mh'] + '</span></div>'
          f'<div class="kk">{KV["kk"]}</div><div class="h">{KV["h"]}</div><div class="n"><b>{KV["nb"]}</b><span>{KV["ns"]}</span></div>'
          f'<div class="tg">{KV["tg"]}</div></div>'
          f'<div class="ph"><img class="bg" src="{UP}{KV["img"]}" alt="{E(KV["alt"])}" fetchpriority="high" decoding="async"><span class="lg lgp">{LOGO}</span></div></div></div>')
    toc = ''.join(f'<li class="pt"><small>{b}</small>{c}</li>' if a == 'pt' else f'<li><a href="#{a}"><i>{b}</i>{c}</a></li>' for a, b, c in TOC)
    nsec = sum(1 for a, _, _ in TOC if a != 'pt')
    mtoc = f'<details class="mtoc" id="mtoc"><summary><span>本篇目錄</span><em>共 {nsec} 節</em><i>▾</i></summary><ol class="sb-toc">{toc}</ol></details>'
    tail = re.sub(r'(<ol class="sb-toc"[^>]*>).*?(</ol>)', lambda m: m.group(1) + toc + m.group(2), tail, flags=re.S)
    tail = tail.replace('<span>2026-12-03</span>', f'<span>{date}</span>').replace('<span>約 12 分鐘</span>', f'<span>約 {read} 分鐘</span>')
    tail = tail.replace('<p class="sb-h">推介聖誕套餐</p>', '<p class="sb-h">精選聖誕套餐</p>')
    tail = re.sub(r'<div class="sb sb-eb xbg">.*?<span>[^<]*</span></div>\n?', '', tail, count=1, flags=re.S)
    assert 'EARLY88' not in tail and 'sb-eb' not in tail
    tail = re.sub(r'<div class="sb sb-wa xbg"><b>[^<]*</b>', f'<div class="sb sb-wa xbg"><b>{sb_wa}</b>', tail, count=1)
    tail = _reorder_aside(tail)
    for x in re.findall(r'<script type="application/ld\+json">.*?</script>', B2, re.S): head = head.replace(x, ''); tail = tail.replace(x, '')
    body = BODY.replace('<h2 id=', '<h2 class="ao-h2" id=')
    k = next(x for x in ('<div class="ans">', '<div class="tags4">', '<!--MTOC-->') if x in body)
    i = body.index(k); body = body[:i] + mtoc + '\n' + body[i:]
    from design import DESIGN_CSS
    css = CSS0 + GIFT_CSS + DESIGN_CSS
    css = re.sub(r'\.aoq h2\{[^}]*\}\n\.aoq h2 \.no\{[^}]*\}\n', '', css).replace('.aoq{max-width:860px;margin:0 auto;', '.aoq{')
    out = head + kv + '<style>' + css + '</style>\n' + body + tail + faq_ld(FAQ)
    m = re.search(r'(&text=)([^"&]+)', out)
    if m:
        old = up.unquote(m.group(2)); add = ''.join(sorted(set(KV.get('kk','') + KV.get('h','') + KV.get('tg','')) - set(old)))
        out = out.replace(m.group(0), m.group(1) + up.quote(old + add, safe=''), 1)
    open(out_path, 'w', encoding='utf-8').write(out)
    t = re.sub(r'<style.*?</style>|<script.*?</script>', '', out, flags=re.S); t = re.sub('<[^>]+>', '', t)
    bad = {w: t.count(w) for w in ['揀', '唔', '嘅', '咗', '睇', '幾多', '點樣', '——', '→', '聖誕大餐', '酒店級', '零負評', 'EARLY88', '咩', '仲', '喇', '佢', '冇', '係', '嚟', 'chatgpt', 'foodpanda']}
    print(os.path.basename(out_path), len(out), {k: v for k, v in bad.items() if v})
    return out

def mockup(blog_path, demo_out, h1):
    """用 B3 酒店 demo 外殼砌 mockup（換正文及 H1）"""
    d = open('/sessions/great-festive-darwin/mnt/kitchenao-edm/xmas-2026/b3-hotel/b3-hotel-demo.html', encoding='utf-8').read()
    b3 = open('/sessions/great-festive-darwin/mnt/kitchenao-edm/xmas-2026/b3-hotel/b3-hotel-christmas-turkey-BLOG-WORDPRESS.html', encoding='utf-8').read()
    i = d.find(b3[:200]); j = d.rfind('"FAQPage"'); j = d.find('</script>', j) + 9
    assert i > 0
    b = open(blog_path, encoding='utf-8').read()
    d = d[:i] + b + d[j:]
    d = re.sub(r'(<h1[^>]*>).*?(</h1>)', lambda m: m.group(1) + h1 + m.group(2), d, count=1, flags=re.S)
    d = d.replace('B3 酒店到會 2026', h1[:20])
    open(demo_out, 'w', encoding='utf-8').write(d)
