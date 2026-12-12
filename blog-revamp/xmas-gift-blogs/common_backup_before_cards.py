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
.aoq .gifts{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin:8px 0 18px}
.aoq .gf{background:#fff;border:1px solid #EBE3D2;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.aoq .gf .ph{background:#fff;border-bottom:1px solid #F1EADB;display:flex;align-items:center;justify-content:center;aspect-ratio:4/3;padding:10px}
.aoq .gf .ph img{width:100%!important;height:100%!important;object-fit:contain!important;margin:0!important;border-radius:0!important;box-shadow:none!important;display:block}
.aoq .gf .tx{padding:12px 14px 14px;display:flex;flex-direction:column;flex:1}
.aoq .gf h3,.aoq .gf h4{font-size:17px!important;line-height:1.4!important;margin:0 0 6px!important;color:#1A1A1A!important;padding:0!important;border:0!important;background:none!important}
.aoq .gf .pr{display:flex;flex-wrap:wrap;gap:6px;align-items:baseline;margin:0 0 8px}
.aoq .gf .pr b{background:#1A1A1A;color:#F7CE46;font-size:13.5px;padding:2px 9px;border-radius:20px}
.aoq .gf .pr s{color:#9a917e;font-size:13px}
.aoq .gf .pr em{font-style:normal;color:#A8322A;font-weight:800;font-size:13.5px}
.aoq .gf p{font-size:14.5px;line-height:1.7;margin:0 0 10px;color:#5c544a}
.aoq .gf .go{margin-top:auto;font-size:14px;font-weight:700;color:#9A7B2E;text-decoration:none;border-bottom:1px solid #C8A24A;align-self:flex-start}
.aoq .gf.noimg .tx{border-top:4px solid #C8A24A}
.b2x .aoq .gf ul.sub{margin:0 0 10px!important;padding-left:18px!important;font-size:14px!important;line-height:1.65!important;color:#5c544a!important}
.b2x .aoq .gf ul.sub li{margin:0!important;font-weight:400!important;letter-spacing:0!important;font-size:14px!important;color:#5c544a!important}
.aoq .gf .ph.st{position:relative;padding:0}
.aoq .gf .ph.st img{object-fit:cover!important}
.aoq .gf .ph .sm{position:absolute;right:8px;bottom:8px;background:rgba(0,0,0,.55);color:#fff;font-size:11px;padding:2px 7px;border-radius:10px}
.aoq h3.grp{margin:22px 0 4px!important}
.aoq .xcta{display:flex;gap:14px;align-items:center;background:linear-gradient(120deg,#1A1A1A 0,#2B1A12 60%,#5A1A14 100%);color:#F3E6C8;border-radius:14px;padding:16px 18px;margin:18px 0 26px;border:1px solid #C8A24A}
.aoq .xcta img{width:92px!important;height:92px!important;object-fit:cover;border-radius:10px!important;margin:0!important;flex:none}
.aoq .xcta p{margin:0 0 8px;font-size:15px;line-height:1.7;color:#F3E6C8}
.aoq .xcta a.b{display:inline-block;background:#C8A24A;color:#1A1A1A!important;font-weight:800;padding:7px 14px;border-radius:30px;text-decoration:none;font-size:14px}
@media(max-width:640px){.aoq .gifts{grid-template-columns:1fr}.aoq .gf{flex-direction:row}.aoq .gf .ph{width:38%;flex:none;aspect-ratio:1/1;border-bottom:0;border-right:1px solid #F1EADB}.aoq .xcta{align-items:flex-start}.aoq .xcta img{width:70px!important;height:70px!important}}
'''

def gift(name, price, desc, url, imgurl, sale=None, alt=None, sub=None, h='h3', stock=False):
    """產品卡：H3 產品名、價錢、簡介、官網連結（nofollow）。imgurl 可為 None。"""
    pr = f'<b>HK${price}</b>' + (f'<em>優惠價 HK${sale}</em>' if sale else '')
    ph = (f'<div class="ph{" st" if stock else ""}"><img src="{E(imgurl)}" alt="{E(alt or name)}" loading="lazy" referrerpolicy="no-referrer">' + ('<span class="sm">示意圖</span>' if stock else '') + '</div>' if imgurl else '')
    go = f'<a class="go" href="{E(url)}" {EX}>官方網站 ›</a>' if url else ''
    sb = ('<ul class="sub">' + ''.join(f'<li>{x}</li>' for x in sub) + '</ul>') if sub else ''
    return f'<div class="gf{"" if imgurl else " noimg"}">{ph}<div class="tx"><{h}>{name}</{h}><div class="pr">{pr}</div><p>{desc}</p>{sb}{go}</div></div>'

def xcta(text, href, label, img):
    return f'<div class="xcta"><img src="{UP}{img}" alt="Kitchen AO 聖誕到會" loading="lazy"><div><p>{text}</p><a class="b" href="{U}{href}" {IN}>{label} ›</a></div></div>'

def faq_html(FAQ):
    return ''.join(f'<details class="faq"{" open" if k == 0 else ""}><summary>{q}</summary><div class="a">{a}</div></details>' for k, (q, a) in enumerate(FAQ))

def faq_ld(FAQ):
    strip = lambda s: re.sub('<[^>]+>', '', s)
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]}, ensure_ascii=False) + '</script>'

def wrap(out_path, KV, TOC, BODY, FAQ, date, read, sb_wa='聖誕派對想配搭菜單？'):
    """KV=dict(mh,kk,h,nb,ns,tg,img,alt,pos)；TOC=[(id,no,title) 或 ('pt',小標,標題)]"""
    i_kv = B2.index('<div class="kvw">'); head = B2[:i_kv]
    i_tb = B2.index('<div class="tb">'); i_tbend = B2.index('</div></div></div>', i_tb) + 18
    tail = B2[B2.index('</main>'):]
    ek = EK + ('.ao-ekv.a .ph{position:relative}.ao-ekv.a .ph .lgp{position:absolute;right:2.2cqw;top:2.2cqw;z-index:2;padding:max(5px,.8cqw) max(9px,1.4cqw);border-radius:40px;box-shadow:0 2px 8px rgba(0,0,0,.18)}'
               '.ao-ekv.a .ph .lgp .lo{height:max(16px,2.2cqw)!important;width:auto!important;max-width:none!important}.ao-ekv.a .mh{overflow:hidden}'
               f'.ao-ekv.a .ph .bg{{object-position:{KV.get("pos","50% 50%")}}}.ao-ekv.a .h{{white-space:nowrap;font-size:{KV.get("hs","8.2cqw")};letter-spacing:0}}.ao-ekv.a .tg{{white-space:nowrap;letter-spacing:0;font-size:max(10.5px,1.75cqw)}}'
               '@container (max-width:600px){.ao-ekv.a .ph .lgp{right:4cqw;top:4cqw;padding:1.2cqw 2.4cqw}.ao-ekv.a .ph .lgp .lo{height:max(16px,3.6cqw)!important}.ao-ekv.a .tg{font-size:3.4cqw}}')
    chars = ''.join(sorted(set(KV['kk'] + KV['h'] + KV['ns'] + KV['tg'] + KV['nb'])))
    ft = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;900&family=Playfair+Display:ital,wght@1,900&display=swap&text=' + up.quote(chars, safe='') + '">'
    kv = (ft + '<style>' + ek + '</style><div class="ao-ekv a"><div class="f"><div class="pp"><div class="mh"><span>' + KV['mh'] + '</span></div>'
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
    for x in re.findall(r'<script type="application/ld\+json">.*?</script>', B2, re.S): head = head.replace(x, ''); tail = tail.replace(x, '')
    body = BODY.replace('<h2 id=', '<h2 class="ao-h2" id=')
    i = body.index('<div class="ans">'); body = body[:i] + mtoc + '\n' + body[i:]
    css = CSS0 + GIFT_CSS
    css = re.sub(r'\.aoq h2\{[^}]*\}\n\.aoq h2 \.no\{[^}]*\}\n', '', css).replace('.aoq{max-width:860px;margin:0 auto;', '.aoq{')
    out = head + kv + '<style>' + css + '</style>\n' + body + tail + faq_ld(FAQ)
    m = re.search(r'(&text=)([^"&]+)', out)
    if m:
        old = up.unquote(m.group(2)); add = ''.join(sorted(set(KV['kk'] + KV['h'] + KV['tg']) - set(old)))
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
