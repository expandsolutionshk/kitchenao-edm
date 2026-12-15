# 聖誕禮物 Blog 設計組件（creative direction 2026-12-13）
# 色系：聖誕紅 #8E1B1B／松綠 #1F4D3A／金 #C8A24A／米白 #FBF7EE；全部插畫為自繪 SVG，不用外部圖片
import urllib.parse as up
from common import U, UP, IN, LOGO, E

RED, DRED, PINE, GOLD, CREAM = '#B3261E', '#6E1414', '#1F4D3A', '#C8A24A', '#FBF7EE'

def _box(x, y, w, h, body, ribbon, lid=None, bow=True, rot=0):
    lid = lid or body
    cx = x + w / 2
    g = f'<g transform="rotate({rot} {cx} {y + h})">'
    g += f'<rect x="{x}" y="{y + h*0.18}" width="{w}" height="{h*0.82}" rx="6" fill="{body}"/>'
    g += f'<rect x="{x}" y="{y + h*0.18}" width="{w}" height="{h*0.82}" rx="6" fill="url(#shade)"/>'
    g += f'<rect x="{x - w*0.05}" y="{y + h*0.06}" width="{w*1.1}" height="{h*0.16}" rx="5" fill="{lid}"/>'
    g += f'<rect x="{cx - w*0.08}" y="{y + h*0.06}" width="{w*0.16}" height="{h*0.94}" fill="{ribbon}"/>'
    g += f'<rect x="{x}" y="{y + h*0.52}" width="{w}" height="{h*0.12}" fill="{ribbon}" opacity=".92"/>'
    if bow:
        r = w * 0.2
        g += (f'<path d="M{cx} {y + h*0.07} C{cx - r*1.6} {y - r*1.1} {cx - r*2.1} {y + r*0.2} {cx} {y + h*0.07}Z" fill="{ribbon}"/>'
              f'<path d="M{cx} {y + h*0.07} C{cx + r*1.6} {y - r*1.1} {cx + r*2.1} {y + r*0.2} {cx} {y + h*0.07}Z" fill="{ribbon}"/>'
              f'<path d="M{cx} {y + h*0.07} l{-r*0.7} {r*1.1} M{cx} {y + h*0.07} l{r*0.7} {r*1.1}" stroke="{ribbon}" stroke-width="{w*0.07}" stroke-linecap="round"/>'
              f'<circle cx="{cx}" cy="{y + h*0.07}" r="{w*0.07}" fill="{ribbon}"/><circle cx="{cx}" cy="{y + h*0.07}" r="{w*0.07}" fill="url(#shine)"/>')
    return g + '</g>'

def _orn(x, len_, r, col):
    return (f'<line x1="{x}" y1="0" x2="{x}" y2="{len_}" stroke="{GOLD}" stroke-width="1.6"/>'
            f'<rect x="{x - r*0.32}" y="{len_ - 2}" width="{r*0.64}" height="{r*0.42}" rx="2" fill="{GOLD}"/>'
            f'<circle cx="{x}" cy="{len_ + r*1.25}" r="{r}" fill="{col}"/><circle cx="{x}" cy="{len_ + r*1.25}" r="{r}" fill="url(#shine)"/>'
            f'<path d="M{x - r} {len_ + r*1.25} q{r} {r*0.5} {r*2} 0" stroke="#fff" stroke-opacity=".35" stroke-width="1.5" fill="none"/>')

def _flake(x, y, s, o=.55):
    a = f'<g transform="translate({x} {y})" stroke="#fff" stroke-opacity="{o}" stroke-width="{max(1.2, s/9):.1f}" stroke-linecap="round">'
    for k in range(3):
        a += f'<line x1="0" y1="{-s}" x2="0" y2="{s}" transform="rotate({k*60})"/>'
        a += f'<path d="M{-s*.28} {-s*.62} L0 {-s*.36} L{s*.28} {-s*.62} M{-s*.28} {s*.62} L0 {s*.36} L{s*.28} {s*.62}" fill="none" transform="rotate({k*60})"/>'
    return a + '</g>'

def _star(x, y, s, col=GOLD):
    return f'<path transform="translate({x} {y})" d="M0 {-s} L{s*.25} {-s*.25} L{s} 0 L{s*.25} {s*.25} L0 {s} L{-s*.25} {s*.25} L{-s} 0 L{-s*.25} {-s*.25}Z" fill="{col}"/>'

def illustration(variant='red', boxes_on=True):
    """禮物堆插畫（600x520）"""
    if variant == 'red':
        boxes = (_box(330, 210, 170, 250, PINE, RED, rot=2) + _box(110, 250, 250, 220, RED, GOLD) + _box(40, 380, 150, 110, GOLD, RED, rot=-4))
        orns = _orn(150, 70, 20, GOLD) + _orn(260, 40, 15, '#fff') + _orn(470, 90, 22, RED) + _orn(560, 50, 14, GOLD)
        tag_col = CREAM
    else:
        boxes = (_box(320, 220, 180, 240, RED, GOLD, rot=2) + _box(100, 260, 240, 210, GOLD, RED) + _box(380, 390, 150, 100, '#fff', RED, rot=4))
        orns = _orn(140, 60, 18, RED) + _orn(250, 30, 14, '#fff') + _orn(470, 80, 21, GOLD) + _orn(565, 45, 13, RED)
        tag_col = CREAM
    tag = (f'<g transform="rotate(-14 520 300)"><line x1="430" y1="226" x2="505" y2="262" stroke="{GOLD}" stroke-width="2"/>'
           f'<path d="M500 250 h82 a6 6 0 0 1 6 6 v46 a6 6 0 0 1 -6 6 h-82 l-18 -29Z" fill="{tag_col}"/>'
           f'<circle cx="503" cy="279" r="5" fill="{DRED if variant=="red" else PINE}"/>'
           f'<text x="545" y="286" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="17" fill="{DRED if variant=="red" else PINE}">For You</text></g>')
    deco = ''.join(_flake(x, y, s, o) for x, y, s, o in [(60, 170, 14, .5), (40, 300, 9, .35), (555, 200, 11, .45), (520, 470, 8, .3), (300, 150, 8, .35), (210, 210, 6, .3)])
    deco += _star(95, 230, 9) + _star(395, 160, 7, '#fff') + _star(560, 330, 8) + _star(240, 120, 6, GOLD)
    return (f'<svg class="ill" viewBox="0 0 600 520" aria-hidden="true"><defs>'
            f'<linearGradient id="shade" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>'
            f'<radialGradient id="shine" cx=".35" cy=".3" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".15"/></radialGradient></defs>'
            + (f'<ellipse cx="290" cy="492" rx="260" ry="18" fill="#000" opacity=".22"/>' if boxes_on else '') + f'{orns}{deco}' + (boxes + tag if boxes_on else '') + '</svg>')

KV_CSS = '''
.gkv{container-type:inline-size;margin:0 0 26px;border-radius:18px;overflow:hidden;position:relative}
.gkv *{box-sizing:border-box}
.gkv .f{position:relative;aspect-ratio:16/9;display:grid;grid-template-columns:47% 53%;background:radial-gradient(120% 90% at 75% 40%,#C2332A 0,#8E1B1B 45%,#4A0D0D 100%);color:#FBF3E4}
.gkv.green .f{background:radial-gradient(120% 90% at 75% 40%,#2E6B50 0,#1F4D3A 45%,#0F2A1F 100%)}
.gkv.red .f{background:linear-gradient(100deg,rgba(40,6,6,.78) 0,rgba(60,8,8,.45) 45%,rgba(40,6,6,.15) 100%),url(https://images.unsplash.com/photo-1671528434021-ec79d58e4b2e?fm=jpg&q=70&w=1600&auto=format&fit=crop) center/cover no-repeat,#5A0F0F}
.gkv.red .f:before{opacity:.28}
@container (max-width:600px){.gkv.red .f{background:linear-gradient(180deg,rgba(50,8,8,.12) 0,rgba(50,8,8,.35) 50%,rgba(35,5,5,.82) 100%),url(https://images.unsplash.com/photo-1671528434021-ec79d58e4b2e?fm=jpg&q=70&w=1000&auto=format&fit=crop) center/cover no-repeat,#5A0F0F}}
.gkv .f:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.55) 1px,transparent 1.6px),radial-gradient(rgba(255,255,255,.3) 1px,transparent 1.4px);background-size:46px 46px,29px 29px;background-position:0 0,13px 17px;opacity:.5;pointer-events:none}
.gkv .f:after{content:"";position:absolute;inset:1.6cqw;border:1px solid rgba(200,162,74,.55);border-radius:12px;pointer-events:none}
.gkv .tx{position:relative;z-index:2;padding:6cqw 0 5cqw 6cqw;display:flex;flex-direction:column;justify-content:center}
.gkv .eb{font:700 max(10px,1.35cqw)/1 -apple-system,"Helvetica Neue",Arial,sans-serif;letter-spacing:.3em;color:#E9C46A;margin:0 0 2cqw;display:flex;align-items:center;gap:1cqw}
.gkv .eb:before{content:"";width:3.2cqw;height:1px;background:#E9C46A}
.gkv .kk{font-family:"Noto Serif TC","Songti TC",serif;font-weight:500;font-size:2.6cqw;letter-spacing:.32em;margin:0;color:#FBF3E4}
.gkv .h{font-family:"Noto Serif TC","Songti TC",serif;font-weight:900;font-size:8.2cqw;line-height:1.05;margin:.6cqw 0 0;color:#fff;white-space:nowrap;text-shadow:0 .3cqw 1.2cqw rgba(0,0,0,.25)}
.gkv .n{display:flex;align-items:baseline;gap:1.2cqw;margin:2.2cqw 0 0}
.gkv .n b{font:italic 900 7cqw/1 "Playfair Display",Georgia,serif;color:#E9C46A}
.gkv .n span{font-family:"Noto Serif TC",serif;font-weight:900;font-size:2.6cqw;color:#fff}
.gkv .tg{display:flex;flex-wrap:wrap;gap:1cqw;margin:2.4cqw 0 0;padding:0;list-style:none}
.gkv .tg li{font-size:max(13px,1.9cqw);font-weight:700;color:#FBF3E4;border:1.5px solid rgba(233,196,106,.8);border-radius:30px;padding:.65cqw 1.8cqw;margin:0!important;line-height:1.3}
.gkv .lgs{display:grid;grid-template-columns:repeat(var(--n,4),minmax(0,1fr));gap:.9cqw;margin:2.4cqw 0 0;padding:0;list-style:none;max-width:calc(var(--n,4) * 10cqw)}
.gkv .lgs li{margin:0!important;background:#fff;border-radius:.9cqw;height:5.2cqw;display:flex;align-items:center;justify-content:center;padding:.8cqw 1cqw;box-shadow:0 .3cqw .9cqw rgba(0,0,0,.18)}
.gkv .lgs li img{max-width:100%!important;max-height:100%!important;width:auto!important;height:auto!important;object-fit:contain;margin:0!important;border-radius:0!important;box-shadow:none!important;display:block}
.gkv .lgs li.tx2{font:900 max(10px,1.5cqw)/1 -apple-system,"Helvetica Neue",Arial,sans-serif;color:#1A1A1A;letter-spacing:.02em;white-space:nowrap}
.gkv .ar{position:relative;z-index:1;display:flex;align-items:flex-end;justify-content:center}
.gkv .ill{width:104%;height:auto;margin:0 0 1cqw -2cqw;display:block}
.gkv .lg{position:absolute;right:3cqw;top:3cqw;z-index:3;background:#fff;border-radius:40px;padding:max(5px,.8cqw) max(9px,1.5cqw);display:inline-flex;align-items:center;box-shadow:0 2px 10px rgba(0,0,0,.2)}
.gkv .lg .lo{height:max(16px,2.2cqw)!important;width:auto!important;max-width:none!important;display:block}
@container (max-width:600px){
 .gkv .f{aspect-ratio:5/7;grid-template-columns:1fr;grid-template-rows:50% 50%}
 .gkv .ar{order:1;align-items:flex-end;overflow:hidden}.gkv .tx{order:2;padding:2cqw 7cqw 6cqw;justify-content:center}
 .gkv .ill{width:auto;height:100%;max-width:96%;margin:0 auto}
 .gkv .eb{font-size:2.6cqw;margin-bottom:3cqw}.gkv .eb:before{width:6cqw}
 .gkv .kk{font-size:4.6cqw}.gkv .h{font-size:12.5cqw}.gkv .n b{font-size:11cqw}.gkv .n span{font-size:4.6cqw}
 .gkv .tg li{font-size:3.9cqw;padding:1.3cqw 3.4cqw}.gkv .lgs{max-width:none;gap:2cqw}.gkv .lgs li{height:10cqw;border-radius:2cqw;padding:1.6cqw 2cqw}.gkv .lgs li.tx2{font-size:3cqw}.gkv .lg{right:5cqw;top:5cqw;padding:1.4cqw 2.8cqw}.gkv .lg .lo{height:3.8cqw!important}}
'''

def kv(eb, kk, h, nb, ns, tags, variant='red', alt='', logos=None, products=None, bg=None, badge=None):
    chars = ''.join(sorted(set(kk + h + ns + ''.join(tags))))
    ft = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;900&family=Playfair+Display:ital,wght@1,900&display=swap&text='
          + up.quote(chars + nb, safe='') + '">')
    cls = 'gkv' + (' red' if variant == 'red' else ' green')
    return (ft + f'<style>{KV_CSS}</style><div class="{cls}" role="img" aria-label="{E(alt)}"><div class="f"' + (f' style="background:{bg}"' if bg else '') + '>'
            f'<div class="tx">' + (f'<p class="bdg">{badge}</p>' if badge else '') + (f'<p class="eb">{eb.split(" · ")[0]}</p><p class="ebs">{eb.split(" · ")[1]}</p>' if ' · ' in eb else f'<p class="eb">{eb}</p>') + f'<p class="kk">{kk}</p><p class="h">{h}</p><div class="n"><b>{nb}</b><span>{ns}</span></div>'
            + ((f'<ul class="lgs" style="--n:{len(logos)}">' + ''.join((f'<li><img src="{E(u)}" alt="{E(n)} logo" loading="eager"></li>' if u else f'<li class="tx2">{n}</li>') for n, u in logos) + '</ul>') if logos else
               (('<ul class="tg">' + ''.join(f'<li>{t}</li>' for t in tags) + '</ul>') if tags else '')) + '</div>'
            + (f'<div class="ar col">{illustration(variant, False)}{collage(products)}</div>' if products else f'<div class="ar">{illustration(variant)}</div>') + f'<span class="lg">{LOGO}</span></div></div>')

# ---------- 正文組件 ----------
DESIGN_CSS_BASE = '''
.b2x .aoq .lead{font-size:17px!important;line-height:1.9!important;color:#3f3a33}
.aoq .tags4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:18px 0 8px;padding-top:12px}
.aoq .gtag{position:relative;border-radius:14px;padding:30px 14px 16px;color:#fff;box-shadow:0 6px 16px rgba(60,20,10,.14);text-decoration:none!important;display:block}
.aoq .gtag:before{content:"";position:absolute;top:10px;left:50%;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:#fff;box-shadow:inset 0 1px 2px rgba(0,0,0,.25)}
.aoq .gtag:after{content:"";position:absolute;top:-14px;left:50%;width:1.5px;height:26px;background:#C8A24A;transform:rotate(18deg);transform-origin:bottom}
.aoq .gtag.t1{background:linear-gradient(160deg,#C2332A,#8E1B1B)}.aoq .gtag.t2{background:linear-gradient(160deg,#2E6B50,#1F4D3A)}
.aoq .gtag.t3{background:linear-gradient(160deg,#D9B45B,#A9822F)}.aoq .gtag.t4{background:linear-gradient(160deg,#3A2A22,#1A1412)}
.aoq .gtag small{display:block;text-align:center;font-size:11px;letter-spacing:.2em;font-weight:800;opacity:.85}
.b2x .aoq .gtag b{display:block;text-align:center;font:800 21px/1.2 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif!important;font-variant-numeric:lining-nums tabular-nums;letter-spacing:.01em;margin:4px 0 10px;color:#fff}
.aoq .gtag ul{list-style:none;margin:0!important;padding:10px 0 0!important;border-top:1px dashed rgba(255,255,255,.45)}
.b2x .aoq .gtag li{margin:0!important;padding:3px 0!important;font-size:13.5px!important;line-height:1.5!important;color:#fff!important;opacity:.95;text-align:center}
.b2x .aoq .gtag li:before{display:none!important}
.aoq .gnote{font-size:12.5px!important;color:#8a8070!important;text-align:center;margin:6px 0 26px!important}
.aoq .rnav{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 30px;padding:14px;background:#FBF7EE;border:1px solid #EADFC8;border-radius:14px}
.aoq .rnav b{width:100%;font-size:13px;letter-spacing:.15em;color:#9A7B2E;margin:0 0 2px}
.aoq .rnav a{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1px solid #E1D6BE;border-radius:30px;padding:6px 12px;font-size:14px;font-weight:700;color:#1A1A1A!important;text-decoration:none!important}
.aoq .rnav a i{font-style:normal;font-size:11.5px;color:#fff;background:#B3261E;border-radius:20px;padding:1px 7px}
.aoq .rnav a:hover{border-color:#B3261E;color:#B3261E!important}
.aoq .eb2{display:flex;align-items:center;gap:10px;margin:42px 0 -6px!important;font:800 14px/1 -apple-system,"Helvetica Neue",Arial,sans-serif!important;letter-spacing:.28em!important;color:#B3261E!important}
.aoq .eb2 svg{width:18px;height:22px;flex:none}
.aoq .eb2:after{content:"";flex:1;height:1px;background:linear-gradient(90deg,#E1D6BE,transparent)}
.b2x .aoq h3.grp{display:block!important;margin:38px 0 14px!important;padding:0 0 12px!important;background:none!important;color:#1F4D3A!important;border:0!important;border-bottom:1px solid #EADFC8!important;border-radius:0!important;font-size:21px!important;line-height:1.35!important;font-weight:800!important;letter-spacing:.01em!important;position:relative}
.b2x .aoq h3.grp:before{display:none!important;content:none!important}
.b2x .aoq h3.grp:after{content:""!important;display:block!important;position:absolute!important;left:0;bottom:-1px;width:56px;height:2px;background:#B3261E!important;border:0!important}
.b2x .aoq h3.grp .ghm,.b2x .aoq h3.grp .ghs{display:block!important;position:static!important;height:auto!important;min-height:0!important;width:auto!important;padding:0!important;background:none!important;border:0!important;float:none!important;transform:none!important}
.b2x .aoq h3.grp .ghm{margin:0!important}
.b2x .aoq h3.grp .ghs{margin:6px 0 0!important;font-size:14.5px!important;font-weight:500!important;color:#7A6E5B!important;letter-spacing:.02em!important;line-height:1.5!important}
.b2x .aoq h3.grp+p{margin-top:0!important}
@media(max-width:480px){.b2x .aoq h3.grp{font-size:18.5px!important;margin:30px 0 12px!important;padding-bottom:10px!important}.b2x .aoq h3.grp .ghs{font-size:13.5px!important}}
.aoq .tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:12px 0 18px}
.aoq .tiles.c2{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.aoq .tiles.c2 .tl5{padding:20px 20px 18px}
@media(max-width:480px){.aoq .tiles.c2{grid-template-columns:1fr}}
.aoq .tl5{background:#fff;border:1px solid #E8DFCC;border-radius:14px;padding:16px 14px;position:relative}
.aoq .tl5 .ic{width:42px;height:42px;border-radius:50%;background:#FBF7EE;border:1px solid #EADFC8;display:flex;align-items:center;justify-content:center;margin:0 0 10px}
.aoq .tl5 .ic svg{width:24px;height:24px}
.aoq .tl5 b{display:block;font-size:16px;color:#1A1A1A;margin:0 0 4px}
.b2x .aoq .tl5 p{font-size:14px!important;line-height:1.7!important;margin:0!important;color:#5c544a!important}
.aoq .tl5.hl{background:linear-gradient(160deg,#8E1B1B,#4A0D0D);border-color:#C8A24A;color:#FBF3E4}.aoq .tl5.hl b{color:#E9C46A}.b2x .aoq .tl5.hl p{color:#F3E6C8!important}.aoq .tl5.hl a{color:#E9C46A!important}
@media(max-width:900px){.aoq .tags4{grid-template-columns:repeat(2,minmax(0,1fr))}.aoq .tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:480px){.aoq .gtag{padding:28px 10px 12px}.b2x .aoq .gtag b{font-size:16px!important;white-space:nowrap;letter-spacing:0}.b2x .aoq .gtag li{font-size:12.5px!important}.aoq .tiles{grid-template-columns:1fr}.aoq .rnav a{font-size:13px;padding:5px 10px}}
'''

def budget_tags(rows, title='按預算速查', sub='BUDGET FINDER'):
    """rows=[(價錢範圍, [item, ...]), ...]（4 行）"""
    return ('<div class="tags4">' + ''.join(f'<div class="gtag t{k+1}"><small>{sub}</small><b>{p}</b><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'
            for k, (p, items) in enumerate(rows)) + '</div>')

def rnav(items, label='快速跳到'):
    return f'<nav class="rnav"><b>{label}</b>' + ''.join(f'<a href="#{a}">{t}' + (f'<i>{n}</i>' if n else '') + '</a>' for a, t, n in items) + '</nav>'

ORN = '<svg viewBox="0 0 18 22" aria-hidden="true"><line x1="9" y1="0" x2="9" y2="5" stroke="#C8A24A" stroke-width="1.4"/><rect x="6" y="4" width="6" height="4" rx="1" fill="#C8A24A"/><circle cx="9" cy="14" r="7" fill="#B3261E"/><circle cx="7" cy="12" r="2" fill="#fff" opacity=".45"/></svg>'
def eb(text):
    return f'<p class="eb2">{ORN}{text}</p>'

ICONS = {
 'exp': '<svg viewBox="0 0 24 24" fill="none" stroke="#B3261E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9h18v11H3z"/><path d="M12 9v11M3 13h18"/><path d="M12 9c-2-4-6-4-6-1s6 1 6 1 6 2 6-1-4-3-6 1"/></svg>',
 'cup': '<svg viewBox="0 0 24 24" fill="none" stroke="#B3261E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h13v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 10h2a2 2 0 0 1 0 4h-2M8 3v2M12 3v2"/></svg>',
 'up': '<svg viewBox="0 0 24 24" fill="none" stroke="#B3261E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg>',
 'pen': '<svg viewBox="0 0 24 24" fill="none" stroke="#B3261E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/></svg>',
 'din': '<svg viewBox="0 0 24 24" fill="none" stroke="#E9C46A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 16h18M5 16a7 7 0 0 1 14 0M12 9V7M10 7h4M4 19h16"/></svg>',
 'no': '<svg viewBox="0 0 24 24" fill="none" stroke="#B3261E" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="8"/><path d="M6.5 6.5l11 11"/></svg>',
 'ok': '<svg viewBox="0 0 24 24" fill="none" stroke="#1F4D3A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l4 4 10-10"/></svg>',
}
def tiles(items):
    """items=[(icon, title, text, hl)]"""
    return f'<div class="tiles{" c2" if len(items) % 2 == 0 else ""}">' + ''.join(f'<div class="tl5{" hl" if hl else ""}"><span class="ic">{ICONS[ic]}</span><b>{t}</b><p>{x}</p></div>' for ic, t, x, hl in items) + '</div>'

# ---------- 對象分頁（tabs）----------
TABS_CSS = '''
.aoq .gtabs{margin:26px 0 10px}
.aoq .tbar{display:flex;gap:4px;overflow-x:auto;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:5px;margin:0 0 6px;background:#F6F0E4;border:1px solid #EADFC8;border-radius:14px;scroll-snap-type:x proximity}
.aoq .tbar::-webkit-scrollbar{display:none}
.aoq .tbar.fx{position:fixed!important;z-index:60;margin:0!important;border-radius:0 0 14px 14px;box-shadow:0 8px 22px rgba(40,25,10,.14)}
.aoq .tbph{height:0}
.b2x .aoq .tbar button{flex:1 0 auto;scroll-snap-align:start;display:inline-flex!important;align-items:baseline;justify-content:center;gap:6px;border:0!important;background:transparent!important;color:#6B6152!important;border-radius:10px!important;padding:11px 16px!important;margin:0!important;font:700 14.5px/1.2 -apple-system,"PingFang HK","Noto Sans TC",sans-serif!important;letter-spacing:.02em!important;text-transform:none!important;cursor:pointer;transition:background .15s,color .15s;box-shadow:none!important;min-height:0!important;height:auto!important;white-space:nowrap}
.b2x .aoq .tbar button i{font-style:normal;font-size:12px;font-weight:600;color:#A89A80;font-variant-numeric:tabular-nums}
.b2x .aoq .tbar button:hover{color:#B3261E!important;background:rgba(255,255,255,.55)!important}
.b2x .aoq .tbar button[aria-selected="true"]{background:#fff!important;color:#B3261E!important;box-shadow:0 1px 2px rgba(60,40,20,.08),0 4px 14px rgba(60,40,20,.08)!important}
.b2x .aoq .tbar button[aria-selected="true"] i{color:#C8A24A}
.aoq .gtabs.js .tp.on{animation:tpin .25s ease}
.aoq .gtabs.js .tp.off{display:none}
.aoq .gtabs.js .tp>.eb2:first-child{display:none!important}
.aoq .gtabs .tp>.eb2:first-child{margin-top:22px!important}
@keyframes tpin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.aoq .tnext{display:flex;justify-content:flex-end;margin:6px 0 0}
.aoq .tnext button{border:0;background:none;color:#B3261E;font-weight:800;font-size:14.5px;cursor:pointer;padding:6px 0;border-bottom:1.5px solid #B3261E}
.aoq .gtabs:not(.js) .tnext{display:none}
@media(max-width:480px){.b2x .aoq .tbar button{padding:9px 12px!important;font-size:13.5px!important;flex:none}}
'''
TABS_JS = r'''<script>(function(){var w=document.querySelector('.aoq .gtabs');if(!w)return;w.classList.add('js');
var bs=[].slice.call(w.querySelectorAll('.tbar button')),ps=[].slice.call(w.querySelectorAll('.tp'));var UF='onbeforematch' in document.body;
ps.forEach(function(p,k){p.addEventListener('beforematch',function(){act(k,false)})});
function act(i,scroll){bs.forEach(function(b,k){b.setAttribute('aria-selected',k===i?'true':'false');b.tabIndex=k===i?0:-1});ps.forEach(function(p,k){p.classList.toggle('on',k===i);if(k===i){p.removeAttribute('hidden');p.classList.remove('off')}else if(UF){p.setAttribute('hidden','until-found')}else{p.classList.add('off')}});
 var tb=bs[i].parentNode;if(tb&&tb.scrollWidth>tb.clientWidth){tb.scrollLeft+=(bs[i].getBoundingClientRect().left-tb.getBoundingClientRect().left)-(tb.clientWidth-bs[i].offsetWidth)/2};if(scroll){var y=w.getBoundingClientRect().top+window.pageYOffset-90;window.scrollTo({top:y,behavior:'smooth'})}}
bs.forEach(function(b,k){b.addEventListener('click',function(){act(k,false)})});
[].slice.call(w.querySelectorAll('.tnext button')).forEach(function(b){b.addEventListener('click',function(){act(+b.getAttribute('data-n'),true)})});
function go(h){if(!h||h.length<2)return false;var t=document.getElementById(h.slice(1));if(!t)return false;var p=t.closest&&t.closest('.tp');if(!p)return false;
 act(ps.indexOf(p),false);setTimeout(function(){window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-140,behavior:'smooth'})},30);return true}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a&&go(a.getAttribute('href')))e.preventDefault()});
act(0,false);if(location.hash)go(location.hash);
var bar=w.querySelector('.tbar'),ph=document.createElement('div');ph.className='tbph';bar.parentNode.insertBefore(ph,bar);
function hdr(){var v=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--hdr'))||0;return v}
function fx(){var r=w.getBoundingClientRect(),h=hdr(),bh=bar.offsetHeight;
 if(r.top<h&&r.bottom>bh+h+80){if(!bar.classList.contains('fx')){ph.style.height=bh+'px';bar.classList.add('fx')}bar.style.top=h+'px';bar.style.left=r.left+'px';bar.style.width=r.width+'px'}
 else if(bar.classList.contains('fx')){bar.classList.remove('fx');ph.style.height='0';bar.style.top=bar.style.left=bar.style.width=''}}
window.addEventListener('scroll',fx,{passive:true});window.addEventListener('resize',fx);fx();
bs.forEach(function(b,k){b.addEventListener('click',function(){if(bar.classList.contains('fx')){var y=w.getBoundingClientRect().top+window.pageYOffset-hdr()-4;window.scrollTo({top:y,behavior:'smooth'})}})});
})();</script>'''

def tabs(panels):
    """panels=[(key, 標籤, 款數, html)]"""
    bar = '<div class="tbar" role="tablist">' + ''.join(f'<button type="button" role="tab" aria-selected="{"true" if k == 0 else "false"}" aria-controls="tp-{key}">{lab}<i>{n} 款</i></button>' for k, (key, lab, n, _) in enumerate(panels)) + '</div>'
    body = ''
    for k, (key, lab, n, h) in enumerate(panels):
        nx = (f'<div class="tnext"><button type="button" data-n="{k+1}">下一頁：{panels[k+1][1]} ›</button></div>' if k + 1 < len(panels) else '')
        body += f'<section class="tp" id="tp-{key}" role="tabpanel">{h}{nx}</section>'
    return f'<div class="gtabs">{bar}{body}</div>' + TABS_JS

DESIGN_CSS = DESIGN_CSS_BASE + TABS_CSS

# ---------- 封面產品拼貼（雜誌封面風）----------
POS = [  # left, top, width(%), rotate, z
 (5, 16, 27, -3, 3), (37, 14, 27, 2, 3), (69, 17, 27, 3, 3), (5, 55, 27, 2, 3), (37, 53, 27, -2, 3), (69, 56, 27, -3, 3)]
MPOS = [(9, 20), (40, 18), (71, 20), (9, 60), (40, 58), (71, 60)]
COL_CSS = """
.gkv .ar.col{display:block;overflow:hidden}
.gkv .ar.col .ill{position:absolute;inset:0;width:100%;height:100%;margin:0}
.gkv .pc{position:absolute;left:calc(var(--l)*1%);top:calc(var(--t)*1%);width:calc(var(--w)*1%);transform:rotate(var(--r));aspect-ratio:5/6;background:#fff;border-radius:1.2cqw;box-shadow:0 1.2cqw 2.4cqw rgba(0,0,0,.32);padding:1.2cqw 1.2cqw 2.2cqw;z-index:2;display:flex;flex-direction:column}
.gkv .pc .pi{flex:1;min-height:0;display:block;font-style:normal}
.gkv .pc .pn{display:block;font:700 max(8px,1.05cqw)/1.25 -apple-system,"PingFang HK",sans-serif;color:#2B2722;text-align:center;font-style:normal;margin:.6cqw 0 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.gkv .pc img{width:100%!important;height:100%!important;max-width:100%!important;max-height:100%!important;object-fit:contain!important;margin:0!important;border-radius:0!important;box-shadow:none!important;display:block}
.gkv .pc b{position:absolute;left:50%;bottom:-1.3cqw;transform:translateX(-50%);white-space:nowrap;background:#E9C46A;color:#1A1A1A;font:800 max(9px,1.25cqw)/1 -apple-system,"Helvetica Neue",Arial,sans-serif;padding:.55cqw 1.1cqw;border-radius:30px;box-shadow:0 .3cqw .8cqw rgba(0,0,0,.25)}
.gkv .pc:after{content:"";position:absolute;top:-1.1cqw;left:50%;width:4.4cqw;height:2cqw;margin-left:-2.2cqw;background:rgba(255,255,255,.55);transform:rotate(-4deg);box-shadow:0 .2cqw .4cqw rgba(0,0,0,.08)}
@container (max-width:600px){.gkv .pc{left:calc(var(--ml)*1%);top:calc(var(--mt)*1%);width:20%;transform:rotate(calc(var(--r) * .5));border-radius:2cqw;padding:1.8cqw 1.8cqw 3.6cqw}.gkv .pc .pn{font-size:2.3cqw;margin-top:1cqw}.gkv .pc b{font-size:2.7cqw;padding:.9cqw 2.2cqw;bottom:-2.2cqw}.gkv .pc:after{width:8cqw;height:3.4cqw;margin-left:-4cqw;top:-2cqw}}
"""
def collage(products):
    out = ''
    for p, (l, t, w, r, z) in zip(products, POS):
        img, lab = p[0], p[1]; nm = p[2] if len(p) > 2 else ''
        k = len(out.split('class="pc"')) - 1
        ml, mt = MPOS[k]
        out += f'<span class="pc" style="--l:{l};--t:{t};--w:{w};--r:{r}deg;--ml:{ml};--mt:{mt};z-index:{z}"><i class="pi"><img src="{E(img)}" alt="" loading="eager" referrerpolicy="no-referrer"></i>' + (f'<em class="pn">{nm}</em>' if nm else '') + (f'<b>{lab}</b>' if lab else '') + '</span>'
    return out
KV_CSS += COL_CSS

DESIGN_CSS += '''
.b2x .aoq .xcta b{line-height:1.45!important;max-width:640px;margin:8px auto 6px!important;font-size:22px!important}
.b2x .aoq .xcta span{max-width:620px;margin:0 auto;line-height:1.7!important}
.b2x .aoq .xcta{padding:30px 26px 28px!important}
@media(max-width:480px){.b2x .aoq .xcta b{font-size:18.5px!important}.b2x .aoq .xcta{padding:26px 18px 24px!important}}
'''

DESIGN_CSS += '''
.b2x .aoq .btab{border:0!important;border-radius:16px!important;overflow:hidden;box-shadow:0 6px 22px rgba(60,30,10,.10)}
.b2x .aoq .btab table{border-collapse:separate!important;border-spacing:0 6px!important;background:transparent!important;margin:0!important}
.b2x .aoq .btab thead th{background:#1F4D3A!important;color:#F3E6C8!important;font-weight:800!important;letter-spacing:.08em;padding:14px 18px!important;border:0!important}
.b2x .aoq .btab thead th:first-child{border-radius:12px 0 0 12px}.b2x .aoq .btab thead th:last-child{border-radius:0 12px 12px 0}
.b2x .aoq .btab tbody td{border:0!important;padding:15px 18px!important;font-size:15.5px!important;color:#2B2722!important}
.b2x .aoq .btab tbody td:first-child{color:#fff!important;font-weight:800!important;white-space:nowrap;font-variant-numeric:tabular-nums;border-radius:12px 0 0 12px;width:30%}
.b2x .aoq .btab tbody td:last-child{border-radius:0 12px 12px 0}
.b2x .aoq .btab tr.r1 td:first-child{background:#B3261E!important}.b2x .aoq .btab tr.r1 td:last-child{background:#FBEDEB!important}
.b2x .aoq .btab tr.r2 td:first-child{background:#1F4D3A!important}.b2x .aoq .btab tr.r2 td:last-child{background:#E9F2EC!important}
.b2x .aoq .btab tr.r3 td:first-child{background:#B8912F!important}.b2x .aoq .btab tr.r3 td:last-child{background:#FBF4E2!important}
.b2x .aoq .btab tr.r4 td:first-child{background:#6E1414!important}.b2x .aoq .btab tr.r4 td:last-child{background:#F5E8E4!important}
.b2x .aoq .btab tbody td:first-child:before{content:"\\2744";margin-right:8px;opacity:.75;font-weight:400}
.b2x .aoq .btab{box-shadow:none!important;padding:0!important;border:0!important;overflow:visible!important;border-radius:0!important}
.b2x .aoq .btab table{min-width:0!important}
@media(max-width:480px){.b2x .aoq .btab tbody td{padding:12px 12px!important;font-size:14px!important}.b2x .aoq .btab tbody td:first-child:before{display:none}}
'''

U_IMG = lambda pid: f'https://images.unsplash.com/{pid}?fm=jpg&q=70&w=1600&auto=format&fit=crop'
BGS = {
 'A': ('松枝暖燈', 'linear-gradient(100deg,rgba(8,18,12,.86) 0,rgba(8,18,12,.55) 45%,rgba(8,18,12,.12) 100%),linear-gradient(180deg,transparent 45%,rgba(5,12,8,.55) 100%),url(' + U_IMG('photo-1609023537806-5cf023ecb0ea') + ') center/cover no-repeat,#13251B'),
 'B': ('紅底聖誕花環', 'linear-gradient(100deg,rgba(80,8,8,.55) 0,rgba(80,8,8,.25) 45%,rgba(0,0,0,.05) 100%),linear-gradient(180deg,transparent 45%,rgba(60,6,6,.55) 100%),url(' + U_IMG('photo-1511268011861-691ed210aae8') + ') 70% center/cover no-repeat,#9E1B1B'),
 'C': ('金色燈飾光暈', 'linear-gradient(100deg,rgba(38,22,4,.88) 0,rgba(38,22,4,.55) 45%,rgba(38,22,4,.15) 100%),linear-gradient(180deg,transparent 45%,rgba(30,18,4,.6) 100%),url(' + U_IMG('photo-1576741713169-ddbd38095765') + ') center/cover no-repeat,#3A2608'),
}

DESIGN_CSS += '''
.b2x .aoq ol.rk10{list-style:none!important;counter-reset:rk;margin:10px 0 8px!important;padding:6px 18px!important;background:#fff;border:1px solid #EADFC8;border-radius:14px}
.b2x .aoq ol.rk10 li{counter-increment:rk;display:flex;align-items:center;gap:12px;padding:11px 0!important;margin:0!important;border-bottom:1px dashed #EADFC8;font-size:15.5px!important}
.b2x .aoq ol.rk10 li:last-child{border-bottom:0}
.b2x .aoq ol.rk10 li{position:relative}
.b2x .aoq ol.rk10 li:before{content:counter(rk);flex:none;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#E04A3F 0,#B3261E 55%,#7E1712 100%);color:#fff;font:800 13.5px/30px -apple-system,"PingFang HK","Helvetica Neue",Arial,sans-serif;text-align:center;font-variant-numeric:tabular-nums;box-shadow:0 0 0 2px #fff,0 0 0 3.5px #C8A24A,0 3px 6px rgba(120,20,10,.25)}
.b2x .aoq ol.rk10 li:nth-child(n+4):before{background:radial-gradient(circle at 35% 30%,#3E7D5E 0,#1F4D3A 55%,#123024 100%)}
.b2x .aoq ol.rk10 li b{flex:1;font-weight:700;color:#2B2722}
.b2x .aoq ol.rk10 li span{flex:none;font-weight:800;color:#1F4D3A;font-variant-numeric:tabular-nums}
@media(max-width:480px){.b2x .aoq ol.rk10 li{font-size:14px!important;gap:10px}.b2x .aoq ol.rk10 li:before{width:26px;height:26px;font-size:12px;line-height:26px}}
'''

# ---------- 同一張產品卡內左右滑動（多款產品） ----------
def slider(cards, label='款式'):
    n = len(cards)
    dots = ''.join(f'<i{" class=on" if k == 0 else ""}></i>' for k in range(n))
    return (f'<div class="gsl"><div class="sl">' + ''.join(cards) + '</div>'
            f'<button type="button" class="sa p" aria-label="上一款">‹</button><button type="button" class="sa n" aria-label="下一款">›</button>'
            f'<div class="sd" aria-hidden="true">{dots}</div><span class="sc">左右滑動看 {n} 款{label}</span></div>' + SLIDER_JS)
SLIDER_JS = r'''<script>(function(){[].slice.call(document.querySelectorAll('.aoq .gsl')).forEach(function(w){if(w.dataset.on)return;w.dataset.on=1;var t=w.querySelector('.sl'),ds=[].slice.call(w.querySelectorAll('.sd i'));
function idx(){return Math.round(t.scrollLeft/t.clientWidth)}
function go(k){k=Math.max(0,Math.min(ds.length-1,k));t.scrollTo({left:k*t.clientWidth,behavior:'smooth'})}
w.querySelector('.sa.p').addEventListener('click',function(){go(idx()-1)});w.querySelector('.sa.n').addEventListener('click',function(){go(idx()+1)});
ds.forEach(function(d,k){d.addEventListener('click',function(){go(k)})});
t.addEventListener('scroll',function(){var k=idx();ds.forEach(function(d,j){d.className=j===k?'on':''})},{passive:true})})})();</script>'''
DESIGN_CSS += '''
.aoq .gsl{position:relative;background:#fff;border:1px solid #E8DFCC;border-radius:14px;overflow:hidden;box-shadow:0 2px 10px rgba(60,40,10,.05);display:flex;flex-direction:column}
.aoq .gsl .sl{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;flex:1}
.aoq .gsl .sl::-webkit-scrollbar{display:none}
.aoq .gsl .sl>.gf{flex:0 0 100%;scroll-snap-align:start;border:0!important;border-radius:0!important;box-shadow:none!important}
.b2x .aoq .gsl .sa{position:absolute;top:calc(50% - 60px);width:34px;height:34px;border-radius:50%!important;border:1px solid #E1D6BE!important;background:rgba(255,255,255,.92)!important;color:#B3261E!important;font:700 22px/1 Georgia,serif!important;padding:0!important;margin:0!important;cursor:pointer;z-index:3;box-shadow:0 2px 8px rgba(0,0,0,.12)!important;display:flex!important;align-items:center;justify-content:center}
.aoq .gsl .sa.p{left:8px}.aoq .gsl .sa.n{right:8px}
.aoq .gsl .sd{display:flex;justify-content:center;gap:6px;padding:0 0 8px}
.aoq .gsl .sd i{width:7px;height:7px;border-radius:50%;background:#E1D6BE;cursor:pointer}
.aoq .gsl .sd i.on{background:#B3261E;width:18px;border-radius:6px}
.aoq .gsl .sc{position:absolute;top:10px;left:50%;transform:translateX(-50%);background:#1F4D3A;color:#F3E6C8;font-size:11px;font-weight:700;padding:3px 10px;border-radius:20px;z-index:3;white-space:nowrap}
'''

DESIGN_CSS += '''
@media(min-width:1024px){.aoq .gifts{padding-left:0!important;padding-right:0!important;gap:16px}}
'''

# ---------- 聖誕派對必讀：系列導航、派對倒數清單、遊戲圖示 ----------
_S = '<svg viewBox="0 0 24 24" fill="none" stroke="#B3261E" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
ICONS.update({
 'dice': _S + '<rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="9" cy="9" r="1" fill="#B3261E"/><circle cx="15" cy="15" r="1" fill="#B3261E"/><circle cx="15" cy="9" r="1" fill="#B3261E"/><circle cx="9" cy="15" r="1" fill="#B3261E"/></svg>',
 'music': _S + '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/></svg>',
 'ticket': _S + '<path d="M3 8a2 2 0 0 0 0 4v4h18v-4a2 2 0 0 0 0-4V4H3z"/><path d="M13 4v16"/></svg>',
 'santa': _S + '<path d="M5 14c0-5 3-9 9-9 2 0 4 2 4 4"/><circle cx="19" cy="10" r="1.5"/><path d="M4 14h12v4H4z"/></svg>',
 'swap': _S + '<path d="M7 7h11l-3-3M17 17H6l3 3"/></svg>',
})
SERIES = [('b2', '聖誕小食及派對食物推介', '/blog/christmas-food-hong-kong/', 'PARTY FOOD', '由一口小食、沙律到甜品，聖誕派對食物一次看清。', 'cup', '#B3261E'),
          ('b3', '聖誕禮物推薦：60 款實用聖誕禮物', '/blog/christmas-gift-ideas-hong-kong/', 'GIFT GUIDE', '按女生、男生、父母、小朋友、同事及客戶選禮。', 'exp', '#1F4D3A'),
          ('b4', '聖誕交換禮物推薦：$100–500 實用之選', '/blog/christmas-gift-exchange-ideas/', 'GIFT EXCHANGE', 'MUJI、IKEA、LOG-ON、Donki、M&S 精選及派對玩法。', 'swap', '#B8912F'),
          ('b5', '酒店聖誕火雞及到會比較', '/blog/hotel-christmas-turkey-hong-kong/', 'HOTEL TURKEY', '10 間酒店聖誕火雞價錢、份量及訂購方法比較。', 'din', '#6E1414'),
          ('lp', 'Kitchen AO 聖誕到會套餐', '/catering/christmas/', 'XMAS CATERING', '5 至 100 人以上聖誕派對到會，熱食保溫送到。', 'santa', '#2B5E47')]
def series(cur, U, IN):
    cards = ''
    for k, t, u, e, x, ic, col in SERIES:
        if k == cur: continue
        icon = ICONS[ic].replace('#B3261E', '#FFFFFF')
        cards += (f'<a class="xsc" href="{U}{u}" {IN}><span class="xsc-t" style="background:{col}"><i>{icon}</i><small>{e}</small></span>'
                  f'<span class="xsc-b"><b>{t}</b><span>{x}</span><em>{"查看套餐" if k == "lp" else "閱讀全文"} ›</em></span></a>')
    return f'<section class="xser" aria-label="聖誕派對必讀系列"><p class="xser-h">🎄 聖誕派對必讀系列</p><div class="xser-g">{cards}</div></section>'
def countdown(U, IN):
    st = [('2 星期前', '定好日期、人數及場地'), ('10 日前', f'<a href="{U}/catering/christmas/" {IN}>預訂聖誕到會</a>，熱門日子較早滿'),
          ('1 星期前', '買好交換禮物，定好預算及玩法'), ('3 日前', '準備佈置、音樂及派對遊戲'), ('派對當日', '到會送到，專心拆禮物及玩遊戲')]
    return '<div class="xcd"><p class="xcd-h">聖誕派對倒數清單</p><ol>' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in st) + '</ol></div>'
DESIGN_CSS += '''
.b2x .aoq .xcd{background:#FFFDF7;border:1px solid #EADFC8;border-radius:16px;padding:18px 20px;margin:22px 0}
.b2x .aoq .xcd-h{font-weight:800!important;color:#B3261E!important;margin:0 0 10px!important;font-size:16.5px!important}
.b2x .aoq .xcd ol{list-style:none!important;margin:0!important;padding:0!important;counter-reset:cd}
.b2x .aoq .xcd li{display:flex;gap:12px;align-items:baseline;padding:8px 0!important;margin:0!important;border-bottom:1px dashed #EADFC8;font-size:15px!important}
.b2x .aoq .xcd li:last-child{border-bottom:0}
.b2x .aoq .xcd li b{flex:0 0 86px;color:#1F4D3A;font-weight:800}
@media(max-width:480px){.b2x .aoq .xcd li{font-size:14px!important}.b2x .aoq .xcd li b{flex-basis:70px}}
'''

KV_CSS += """
.gkv .bdg{align-self:flex-start;display:inline-flex;align-items:center;gap:.6cqw;margin:0 0 1.8cqw;padding:.7cqw 1.8cqw;border-radius:40px;background:linear-gradient(90deg,#B3261E,#D8452F);color:#fff;font:800 max(11px,1.45cqw)/1.2 -apple-system,"PingFang HK",sans-serif;letter-spacing:.12em;box-shadow:0 .4cqw 1.2cqw rgba(0,0,0,.25),inset 0 0 0 1px rgba(233,196,106,.7)}
@container (max-width:600px){.gkv .bdg{font-size:3.2cqw;padding:1.3cqw 3.2cqw;margin:0 0 3cqw;gap:1.2cqw}.gkv .tx:has(.lgs) .h{font-size:11cqw}.gkv .tx:has(.lgs){padding-bottom:6cqw}.gkv .tx:has(.lgs) .n b{font-size:10cqw}.gkv .tx:has(.lgs) .lgs{margin-top:2cqw}}
"""

DESIGN_CSS += '''
.b2x .aoq .xser{margin:34px 0 10px;padding:22px 0 0;border-top:1px solid #EADFC8}
.b2x .aoq .xser-h{font-weight:800!important;font-size:17px!important;color:#1F4D3A!important;margin:0 0 14px!important;letter-spacing:.04em}
.b2x .aoq .xser-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.b2x .aoq a.xsc{display:flex;flex-direction:column;background:#fff;border:1px solid #E8DFCC;border-radius:14px;overflow:hidden;text-decoration:none!important;color:#2B2722!important;box-shadow:0 2px 10px rgba(60,40,10,.05);transition:transform .15s,box-shadow .15s}
.b2x .aoq a.xsc:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(60,40,10,.12)}
.b2x .aoq .xsc-t{display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-end;gap:8px;height:96px;padding:14px;position:relative;background-image:radial-gradient(rgba(255,255,255,.35) 1px,transparent 1.5px)!important;background-size:18px 18px!important}
.b2x .aoq .xsc-t i{display:block;width:30px;height:30px}.b2x .aoq .xsc-t i svg{width:30px;height:30px}
.b2x .aoq .xsc-t small{font-size:10.5px!important;font-weight:800;letter-spacing:.2em;color:#F3E6C8}
.b2x .aoq .xsc-b{display:flex;flex-direction:column;gap:6px;padding:12px 14px 14px;flex:1}
.b2x .aoq .xsc-b b{font-size:15px;line-height:1.45;color:#1A1A1A}
.b2x .aoq .xsc-b span{font-size:13px;line-height:1.6;color:#6B6152}
.b2x .aoq .xsc-b em{margin-top:auto;font-style:normal;font-weight:800;font-size:13px;color:#B3261E}
@media(max-width:900px){.b2x .aoq .xser-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
'''

KV_CSS += """
.gkv .tx .eb:has(+ .ebs){margin-bottom:.8cqw}
.gkv .ebs{margin:0 0 2cqw;padding-left:4.2cqw;font:700 max(10px,1.35cqw)/1.2 -apple-system,"PingFang HK",sans-serif;letter-spacing:.3em;color:#E9C46A}
@container (max-width:600px){.gkv .tx .eb:has(+ .ebs){margin-bottom:1.4cqw}.gkv .ebs{font-size:2.6cqw;padding-left:7cqw;margin-bottom:2cqw}}
"""
