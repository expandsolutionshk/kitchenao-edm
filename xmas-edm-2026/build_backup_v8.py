# -*- coding: utf-8 -*-
"""Kitchen AO 2026 聖誕 EDM（11/30 MEGA79 最後一日）｜版型沿用雙 11 EDM（黑金 clean 風）"""
import os, re
HERE=os.path.dirname(os.path.abspath(__file__))
U='https://aoaodelivery.com/wp-content/uploads/2026/11/'
Q='utm_source=edm&utm_medium=email&utm_campaign=xmas2026_edm'
def L(url, anchor=''):
    sep='&' if '?' in url else '?'
    return url+sep+Q+(('#'+anchor) if anchor else '')
LP='https://aoaodelivery.com/catering/christmas/'
CAT='https://aoaodelivery.com/product-category/christmas-party-catering-set/'
WA='https://wa.me/85269011987?text=%E4%BD%A0%E5%A5%BD%EF%BC%8C%E6%88%91%E6%83%B3%E6%9F%A5%E8%A9%A2%E8%81%96%E8%AA%95%E5%A5%97%E9%A4%90'
TREE='https://aoaodelivery.com/product/christmas-tree-cold-cut-cheese-platter/'
A=lambda u:f'href="{u}" target="_blank" rel="noopener noreferrer"'
F="font-family:Arial,'PingFang HK','Microsoft JhengHei',sans-serif;"
SER="font-family:Baskerville,'Baskerville Old Face',Georgia,'Times New Roman',serif;font-style:italic;font-weight:400;letter-spacing:.02em;"

def head_title(eyb, t, sub='', dark=False):
    c1='#C8A24A' if dark else '#9A7B2E'; c2='#ffffff' if dark else '#1A1A1A'; c3='#CFC7B8' if dark else '#7A7268'; bg='#1A1A1A' if dark else '#ffffff'
    s=f'<p style="margin:0 0 6px;color:{c3};font-size:14.5px;line-height:22px;">{sub}</p>' if sub else ''
    return f'''<tr><td align="center" style="padding:34px 30px 4px;background:{bg};"><p style="margin:0 0 4px;color:{c1};font-size:12px;font-weight:bold;letter-spacing:3px;">{eyb}</p><p style="margin:0 0 8px;color:{c2};font-size:23px;line-height:31px;font-weight:800;letter-spacing:1px;">{t}</p><div style="width:40px;height:2px;background:#C8A24A;margin:0 auto 10px;"></div>{s}</td></tr>'''

def btn(label, url, dark=True, w=320):
    if dark:
        return f'''<table role="presentation" cellpadding="0" cellspacing="0" align="center" width="100%" style="margin:0 auto;width:100%;max-width:{w}px;"><tr><td align="center" bgcolor="#1A1A1A" style="background:#1A1A1A;border-radius:40px;"><a {A(url)} style="display:block;padding:15px 20px;color:#E4C77E;font-size:18px;font-weight:bold;letter-spacing:2px;text-decoration:none;border-radius:40px;text-align:center;">{label}</a></td></tr></table>'''
    return f'''<table role="presentation" cellpadding="0" cellspacing="0" align="center" width="100%" style="margin:10px auto 0;width:100%;max-width:{w}px;"><tr><td align="center" style="border-radius:40px;"><a {A(url)} style="display:block;padding:12px 20px;background:#ffffff;border:1.5px solid #1A1A1A;color:#1A1A1A;font-size:17px;font-weight:bold;letter-spacing:1px;text-decoration:none;border-radius:40px;text-align:center;">{label}</a></td></tr></table>'''

SETS=[('2026-XMAS-IG-11-600x750.jpg','5-40 人・全港限量 100 個','聖誕寶藏箱','煙燻慢煮美國牛翼板肉盛宴','以復古寶箱原箱送上',1928,CAT+'treasure-box-beef/','treasure-box-beef',['5-6','8-10','12-16','18-22','26-30','35-40']),
      ('2026-XMAS-IG-10-600x750.jpg','5-40 人・全港限量 100 個','聖誕金雞獻禮','燒南乳香慢煮原隻黃油雞','以專屬木箱原盒送上',1688,CAT+'golden-roast-chicken/','golden-roast-chicken',['5-6','8-10','12-16','18-22','26-30','35-40']),
      ('2026-XMAS-IG-16-600x750.jpg','48-100 人・年尾大型派對首選','聖誕開箱雙寶','原隻黃油雞 × 煙燻慢煮美國牛翼板肉','兩大主菜同場送上',12418,CAT+'twin-treasures-chicken-beef/','twin-treasures-chicken-beef',['48-54','63-68','78-85','90-100'])]
def pax_grid(slug,paxes):
    cells=[]
    for i,x in enumerate(paxes):
        url=L(f'https://aoaodelivery.com/product/{x}pax-christmas-set-{slug}/')
        st='background:#C8A24A;border:1px solid #C8A24A;color:#111111;'
        cells.append(f'<td align="center" style="padding:3px;"><a {A(url)} style="display:block;{st}padding:7px 4px;font-size:12.5px;font-weight:bold;text-decoration:none;white-space:nowrap;">{x.replace("-","–")} 人</a></td>')
    rows=[cells[i:i+3] for i in range(0,len(cells),3)]
    rows=[r+['<td style="padding:3px;"></td>']*(3-len(r)) for r in rows]
    return '<table role="presentation" cellpadding="0" cellspacing="0" align="center" width="100%" style="margin:0 auto 14px;max-width:270px;"><tr>'+'</tr><tr>'.join(''.join(r) for r in rows)+'</tr></table>'
def set_row(img,k,n,f,d,p,u,slug,paxes):
    e=round(p*.79); e2=round(p*.88)
    return f'''<tr><td style="padding:10px 26px;background:#ffffff;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #E6D3A6;"><tr>
<td class="stack" width="42%" valign="middle" style="padding:0;font-size:0;line-height:0;"><a {A(L(u))}><img src="{U}{img}" width="260" alt="{n}．{f}" style="width:100%;max-width:260px;height:auto;display:block;border:0;"></a></td>
<td class="stack" width="58%" valign="middle" align="center" style="padding:18px 16px;text-align:center;"><p style="margin:0 0 8px;color:#9A7B2E;font-size:11.5px;font-weight:bold;letter-spacing:2px;">{k}</p><p style="margin:0 0 4px;color:#1A1A1A;font-size:21px;line-height:27px;font-weight:800;">{n}</p><p style="margin:0 0 4px;color:#3d3833;font-size:14.5px;line-height:21px;">{f}</p><p style="margin:0 0 12px;color:#9A8F7E;font-size:13px;">{d}</p><p style="margin:0 0 2px;color:#1A1A1A;font-size:13px;">HK$ <span style="font-size:22px;font-weight:bold;">{p:,}</span> 起</p><p style="margin:0 0 2px;color:#9A7B2E;font-size:13px;font-weight:bold;">MEGA79：HK${e:,} 起<span style="color:#9A8F7E;font-weight:normal;">（11/30 前）</span></p><p style="margin:0 0 14px;color:#9A7B2E;font-size:13px;font-weight:bold;">EARLY88：HK${e2:,} 起<span style="color:#9A8F7E;font-weight:normal;">（12/13 前）</span></p><p style="margin:0 0 6px;color:#7A7268;font-size:12px;letter-spacing:1px;">揀人數</p>{pax_grid(slug,paxes)}<table role="presentation" cellpadding="0" cellspacing="0" align="center"><tr><td align="center" bgcolor="#1A1A1A" style="background:#1A1A1A;border-radius:40px;"><a {A(L(u))} style="display:inline-block;padding:10px 24px;color:#E4C77E;font-size:15px;font-weight:bold;letter-spacing:1px;text-decoration:none;border-radius:40px;">立即配搭菜式</a></td></tr></table></td></tr></table></td></tr>'''

DISH=[('20_26xmas-bowl-jai-600x600.jpg','雙重龍蝦三重芝士煲仔鍋飯'),('20_26xmas-korea-rice-600x600.jpg','玫瑰醬泡菜海蝦意大利飯'),
      ('20_26xmas-chestnut-pastry-600x600.jpg','芒果粟子蓉冬日酥盒'),('20_26xmas-mentaiko-crossant-600x600.jpg','明太子芝士忌廉牛角酥'),
      ('20_26xmas-prawn-salad-600x600.jpg','紅寶神石榴沙律系列'),('20_26xmas-pistachio-tart-600x600.jpg','聖誕馴鹿脆脆開心果朱古力撻')]
def dish_cell(img,n):
    return f'''<td class="col2" width="50%" valign="top" align="center" style="padding:8px;"><a {A(L(LP,'ao-dish-details'))} style="text-decoration:none;"><img src="{U}{img}" width="100%" alt="2026 聖誕新菜：{n}" style="width:100%;height:auto;display:block;border:0;"><p style="margin:6px 0 0;color:#9A7B2E;font-size:10.5px;font-weight:bold;letter-spacing:2px;text-align:center;">XMAS SPECIAL</p><p style="margin:3px 0 0;color:#1A1A1A;font-size:15px;font-weight:bold;line-height:20px;text-align:center;">{n}</p></a></td>'''
dishes=''.join('<tr>'+dish_cell(*DISH[i])+dish_cell(*DISH[i+1])+'</tr>' for i in range(0,6,2))

css=open(os.path.join(HERE,'..','1111-2026','email.html'),encoding='utf-8').read()
style=re.search(r'(<style>:root.*?</style>\s*<style>.*?</style>)',css,re.S).group(1)

html=f'''<!-- Kitchen AO 2026 聖誕 EDM｜11/30 MEGA79 最後一日｜版型沿用雙 11 EDM（黑金 clean 風）｜UTM campaign=xmas2026_edm -->
<!DOCTYPE html>
<html lang="zh-HK" xmlns="http://www.w3.org/1999/xhtml"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light only"><title>Kitchen AO 聖誕到會 2026｜聖誕套餐早鳥優惠</title>
{style}
<style>@media only screen and (max-width:600px){{.stack{{max-width:100%!important;box-sizing:border-box!important;}}.pm{{padding:28px 16px 18px!important;}}.pi{{padding:0 16px 22px!important;}}.pi img{{margin:0 auto!important;}}.peyb{{letter-spacing:2px!important;}}.pdiv{{margin:20px auto 18px!important;}}}}</style>
</head>
<body style="margin:0;padding:0;background:#FAF7F1;">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#FAF7F1;">MEGA79 聖誕套餐七九折（11月30日23:59 前）｜EARLY88 八八折（12月13日23:59 前）｜寶藏箱牛翼板肉、原隻黃油雞、八款聖誕新菜</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FAF7F1;"><tr><td align="center" style="padding:16px 6px;">
<!--[if mso]><table role="presentation" width="680" align="center" cellpadding="0" cellspacing="0"><tr><td><![endif]-->
<table role="presentation" class="container" width="100%" cellpadding="0" cellspacing="0" style="width:100%;max-width:680px;margin:0 auto;background:#ffffff;border-radius:14px;overflow:hidden;{F}">

<tr><td style="padding:14px 20px 12px;background:#ffffff;border-bottom:2px solid #C8A24A;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding-bottom:11px;"><a {A(L('https://aoaodelivery.com/'))}><img class="hlogo" src="https://expandsolutionshk.github.io/kitchenao-edm/1111-2026/img/logo-header-pill.png" width="210" alt="Kitchen AO" style="width:210px;height:auto;margin:0 auto;display:block;border:0;"></a></td></tr>
<tr><td align="center" class="nav"><table role="presentation" cellpadding="0" cellspacing="0" align="center" style="border-collapse:collapse;"><tr>
<td class="navblk" bgcolor="#1A1A1A" style="background:#1A1A1A;border-radius:6px 0 0 6px;"><a {A(L(LP))} style="display:block;padding:8px 13px;color:#ffffff;font-size:14px;font-weight:bold;text-decoration:none;white-space:nowrap;">聖誕套餐</a></td>
<td class="navblk" bgcolor="#1A1A1A" style="background:#1A1A1A;border-left:1px solid #C8A24A;"><a {A(L(LP,'ao-menu'))} style="display:block;padding:8px 13px;color:#ffffff;font-size:14px;font-weight:bold;text-decoration:none;white-space:nowrap;">聖誕餐牌</a></td>
<td class="navblk" bgcolor="#1A1A1A" style="background:#1A1A1A;border-radius:0 6px 6px 0;border-left:1px solid #C8A24A;"><a {A(WA)} style="display:block;padding:8px 13px;color:#ffffff;font-size:14px;font-weight:bold;text-decoration:none;white-space:nowrap;">WhatsApp</a></td>
</tr></table></td></tr></table></td></tr>

<tr><td style="padding:11px 24px;background:#FBF7EE;border-bottom:1px solid #EEE6D6;"><div style="font-size:14.5px;color:#1A1A1A;font-weight:bold;">{{{{contact.first_name|"朋友"}}}}，你好 🎄</div><div style="font-size:13.5px;color:#9A8f7e;margin-top:3px;">電子報・2026 年 11 月・聖誕號</div></td></tr>


<tr><td style="padding:24px 22px 26px;background:#000000;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#000000" style="background:#000000;border:1px solid #C8A24A;"><tr>
<td class="stack pm" width="56%" valign="middle" style="padding:30px 10px 30px 30px;">
<p style="margin:0 0 10px;color:#C8A24A;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:10.5px;letter-spacing:4px;" class="peyb">EARLY BIRD・PROMOTION CODE</p>
<p style="margin:0 0 22px;color:#E4C77E;{SER}font-size:19px;line-height:24px;">Open the Box! It&#8217;s Christmas!</p>
<p style="margin:0;color:#ffffff;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:30px;line-height:36px;font-weight:300;letter-spacing:6px;">MEGA79</p>
<p style="margin:4px 0 6px;color:#E4C77E;font-size:17px;font-weight:bold;letter-spacing:1px;">聖誕套餐 79 折</p>
<p style="margin:0;"><span style="display:inline-block;background:#C8A24A;color:#111111;font-size:13px;font-weight:bold;letter-spacing:1px;padding:4px 10px;">11月30日23:59 前使用</span></p>
<div class="pdiv" style="width:56px;height:1px;background:#C8A24A;margin:20px 0 18px;font-size:0;line-height:1px;">&nbsp;</div>
<p style="margin:0;color:#ffffff;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:30px;line-height:36px;font-weight:300;letter-spacing:6px;">EARLY88</p>
<p style="margin:4px 0 6px;color:#E4C77E;font-size:17px;font-weight:bold;letter-spacing:1px;">聖誕套餐 88 折</p>
<p style="margin:0;"><span style="display:inline-block;border:1px solid #C8A24A;color:#E4C77E;font-size:13px;font-weight:bold;letter-spacing:1px;padding:3px 10px;">12月13日23:59 前使用</span></p>
</td>
<td class="stack pi" width="44%" valign="middle" style="padding:20px 20px 20px 0;font-size:0;line-height:0;"><a {A(L(LP,'ao-dish-details'))}><img src="https://expandsolutionshk.github.io/kitchenao-edm/xmas-edm-2026/img/promo-set.jpg?v=4" width="260" alt="2026 聖誕新菜：聖誕馴鹿脆脆開心果朱古力撻" style="width:100%;max-width:260px;height:auto;display:block;border:0;margin-left:auto;"></a></td>
</tr></table></td></tr>

<tr><td align="center" style="padding:38px 28px 34px;background:#111111;"><p style="margin:0 0 12px;color:#C8A24A;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:4px;">CHRISTMAS CATERING 2026</p><p style="margin:0 0 10px;color:#ffffff;{SER}font-size:27px;line-height:34px;">Open the Box! It&#8217;s Christmas!</p><p style="margin:0 0 10px;color:#D8D0C2;{SER}font-size:16px;line-height:24px;">Hours to slow-cook. Minutes to smoke. One second to <span style="color:#E4C77E;">WOW</span></p><p style="margin:0 0 14px;color:#A89F90;font-size:14px;line-height:22px;letter-spacing:1px;">慢煮數小時，煙燻數分鐘，開箱驚喜只需一秒。</p><p style="margin:0 0 16px;color:#C8A24A;font-size:13px;letter-spacing:10px;">✦✦✦</p><p style="margin:0 auto 24px;max-width:470px;color:#E4C77E;font-size:15px;line-height:1.9;">今年聖誕，交給 Kitchen AO<br>寶箱牛翼板肉、原隻黃油雞<br>配八款 XMAS SPECIAL 全新菜式<br>5 至 100 人都有合適套餐</p><p style="margin:0 0 8px;color:#C8A24A;font-size:11.5px;letter-spacing:3px;">網上落單輸入優惠碼</p><table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:0 auto 24px;width:100%;max-width:360px;background:#1A1A1A;border:1px solid #C8A24A;"><tr><td align="left" style="padding:11px 14px;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:17px;font-weight:300;color:#ffffff;letter-spacing:3px;white-space:nowrap;">MEGA79</td><td align="left" style="padding:11px 6px;font-size:15px;font-weight:bold;color:#E4C77E;white-space:nowrap;">七九折</td><td align="right" style="padding:11px 14px;font-size:12.5px;color:#9A8F7E;white-space:nowrap;">11月30日23:59 前</td></tr><tr><td align="left" style="padding:11px 14px;border-top:1px solid #3a3226;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:17px;font-weight:300;color:#ffffff;letter-spacing:3px;white-space:nowrap;">EARLY88</td><td align="left" style="padding:11px 6px;border-top:1px solid #3a3226;font-size:15px;font-weight:bold;color:#E4C77E;white-space:nowrap;">八八折</td><td align="right" style="padding:11px 14px;border-top:1px solid #3a3226;font-size:12.5px;color:#9A8F7E;white-space:nowrap;">12月13日23:59 前</td></tr></table><table role="presentation" cellpadding="0" cellspacing="0" align="center" width="100%" style="margin:0 auto;width:100%;max-width:300px;"><tr><td align="center" bgcolor="#C8A24A" style="background:#C8A24A;"><a {A(L(LP))} style="display:block;padding:15px 20px;color:#111111;font-size:16px;font-weight:bold;letter-spacing:3px;text-decoration:none;text-align:center;">立即預訂聖誕套餐</a></td></tr></table></td></tr>

{head_title('THREE CHRISTMAS SERIES','三大聖誕套餐系列','每款均可配八款 XMAS SPECIAL 全新菜式')}
{''.join(set_row(*s) for s in SETS)}
<tr><td style="padding:0 0 18px;background:#ffffff;font-size:0;line-height:0;">&nbsp;</td></tr>

<tr><td style="padding:0;background:#F3E7D2;font-size:0;line-height:0;">&nbsp;</td></tr>
<tr><td align="center" style="padding:34px 30px 4px;background:#F3E7D2;"><p style="margin:0 0 4px;color:#9A7B2E;font-size:12px;font-weight:bold;letter-spacing:3px;">XMAS SPECIAL</p><p style="margin:0 0 8px;color:#1A1A1A;font-size:23px;line-height:31px;font-weight:800;letter-spacing:1px;">2026 聖誕新菜式</p><div style="width:40px;height:2px;background:#C8A24A;margin:0 auto 10px;"></div><p style="margin:0;color:#7A7268;font-size:14.5px;line-height:22px;">前菜、沙律、意粉及飯和甜品，今年全新加入</p></td></tr>
<tr><td style="padding:16px 22px 6px;background:#F3E7D2;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">{dishes}</table></td></tr>
<tr><td align="center" style="padding:10px 30px 32px;background:#F3E7D2;"><p style="margin:0;font-size:15px;font-weight:bold;"><a {A(L(LP,'ao-menu'))} style="color:#9A7B2E;text-decoration:underline;">查看完整聖誕餐牌</a></p></td></tr>

<tr><td style="padding:0;background:#111111;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td class="stack" width="42%" valign="middle" style="padding:0;font-size:0;line-height:0;background:#000000;"><a {A(L(TREE))}><img src="https://expandsolutionshk.github.io/kitchenao-edm/xmas-edm-2026/img/tree-platter.jpg?v=1" width="270" alt="聖誕樹芝士火腿拼盤：三款火腿、迷你水牛芝士及橄欖砌成立體聖誕樹" style="width:100%;max-width:270px;height:auto;display:block;border:0;margin:0 auto;"></a></td>
<td class="stack" width="58%" valign="middle" align="center" style="padding:28px 18px;text-align:center;">
<p style="margin:0 0 8px;color:#C8A24A;font-size:11.5px;font-weight:bold;letter-spacing:3px;">NEW・聖誕神秘單品</p>
<p style="margin:0 0 6px;color:#ffffff;font-size:22px;line-height:29px;font-weight:800;">聖誕樹芝士火腿拼盤</p>
<p style="margin:0 0 12px;color:#E4C77E;{SER}font-size:15px;">Coppa・Salame・Pepperoni</p>
<p style="margin:0 0 14px;color:#CFC7B8;font-size:14px;line-height:22px;">三款火腿．三種口感<br>配迷你水牛芝士、生果及橄欖<br>砌成立體聖誕樹，一上桌即成全場焦點</p>
<p style="margin:0 0 16px;"><span style="display:inline-block;background:#C8A24A;color:#111111;font-size:13px;font-weight:bold;letter-spacing:2px;padding:6px 12px;">所有聖誕套餐均可加配</span></p>
<table role="presentation" cellpadding="0" cellspacing="0" align="center"><tr><td align="center" style="border:1px solid #C8A24A;border-radius:40px;"><a {A(L(TREE))} style="display:inline-block;padding:11px 26px;color:#E4C77E;font-size:15px;font-weight:bold;letter-spacing:1px;text-decoration:none;border-radius:40px;">查看加配</a></td></tr></table>
</td></tr></table></td></tr>

<tr><td align="center" style="padding:26px 30px 6px;background:#ffffff;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FBF7EE;border:1px solid #C8A24A;border-radius:14px;"><tr><td align="left" style="padding:16px 18px;"><p style="margin:0;color:#8a5a00;font-size:15px;font-weight:700;line-height:1.9;">🏷️ MEGA79：聖誕套餐七九折，11月30日23:59 前使用<br>🏷️ EARLY88：聖誕套餐八八折，12月13日23:59 前使用<br>📅 聖誕套餐供應及送貨日期：12 月 12 日至 27 日<br>🚚 平安夜及聖誕節送貨時段有限，宜盡早預訂<br>🎄 聖誕樹芝士火腿拼盤：所有聖誕套餐均可加配</p></td></tr></table></td></tr>
<tr><td style="padding:16px 30px 0;background:#ffffff;font-size:0;line-height:0;"><a {A(L(LP))}><img src="{U}26XMAS-banner-1536x648.jpg" width="620" alt="Kitchen AO 聖誕到會 2026 聖誕套餐早鳥優惠" style="width:100%;max-width:620px;height:auto;display:block;border:0;"></a></td></tr>
<tr><td align="center" style="padding:18px 30px 30px;background:#ffffff;">{btn('立即預訂聖誕套餐', L(LP), w=300)}{btn('WhatsApp 查詢', WA, dark=False, w=300)}</td></tr>
<tr><td style="padding:0 30px 26px;background:#ffffff;"><p style="margin:0;color:#9A8F7E;font-size:12px;line-height:19px;">條款：優惠碼 MEGA79 只適用於 2026 年 11 月 30 日 23:59 前、EARLY88 只適用於 2026 年 12 月 13 日 23:59 前於網站完成付款的聖誕套餐訂單；聖誕套餐於 2026 年 12 月 12 日至 27 日供應及送貨；全港限量套餐送完即止；如有任何爭議，Kitchen AO 保留最終決定權。</p></td></tr>

<tr><td align="center" style="padding:32px 22px 30px;background:#F6F1E7;"><p style="margin:0 0 6px;color:#9A7B2E;font-size:12px;font-weight:bold;letter-spacing:3px;">KOL 實測</p><p style="margin:0 0 18px;color:#1A1A1A;font-size:20px;line-height:28px;font-weight:800;">開箱實測，睇片就知</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:540px;margin:0 auto;"><tr><td class="col2" width="50%" valign="top" align="center" style="padding:0 8px;"><a href="https://www.instagram.com/reel/DgSSCK7SsXW/" target="_blank" rel="noopener noreferrer" style="text-decoration:none;"><img src="https://expandsolutionshk.github.io/kitchenao-edm/xmas-edm-2026/img/reel-1.jpg?v=2" width="250" alt="Kitchen AO 聖誕套餐 KOL 實測 Instagram Reels" style="width:100%;max-width:250px;height:auto;display:block;border:0;margin:0 auto;border-radius:10px;"></a><p style="margin:10px 0 0;font-size:14px;line-height:20px;"><a href="https://www.instagram.com/reel/DgSSCK7SsXW/" target="_blank" rel="noopener noreferrer" style="color:#1A1A1A;font-weight:bold;text-decoration:none;">Foodie.ycy 美食實測｜真實食記</a></p><p style="margin:2px 0 0;font-size:12.5px;"><a href="https://www.instagram.com/reel/DgSSCK7SsXW/" target="_blank" rel="noopener noreferrer" style="color:#9A7B2E;text-decoration:underline;">▶ 在 Instagram 觀看</a></p></td><td class="col2" width="50%" valign="top" align="center" style="padding:0 8px;"><a href="https://www.instagram.com/reel/DgOY6jTpOlx/" target="_blank" rel="noopener noreferrer" style="text-decoration:none;"><img src="https://expandsolutionshk.github.io/kitchenao-edm/xmas-edm-2026/img/reel-2.jpg?v=2" width="250" alt="Kitchen AO 聖誕套餐 KOL 實測 Instagram Reels" style="width:100%;max-width:250px;height:auto;display:block;border:0;margin:0 auto;border-radius:10px;"></a><p style="margin:10px 0 0;font-size:14px;line-height:20px;"><a href="https://www.instagram.com/reel/DgOY6jTpOlx/" target="_blank" rel="noopener noreferrer" style="color:#1A1A1A;font-weight:bold;text-decoration:none;">@hk.eatagram 美食實測</a></p><p style="margin:2px 0 0;font-size:12.5px;"><a href="https://www.instagram.com/reel/DgOY6jTpOlx/" target="_blank" rel="noopener noreferrer" style="color:#9A7B2E;text-decoration:underline;">▶ 在 Instagram 觀看</a></p></td></tr></table></td></tr>

<tr><td align="center" style="padding:34px 40px;background:#1A1A1A;"><p style="margin:0 0 6px;color:#C8A24A;font-size:12px;font-weight:bold;letter-spacing:3px;">CORPORATE</p><p style="margin:0 0 16px;color:#ffffff;font-size:18px;line-height:26px;">公司聖誕派對、年會或 100 人以上活動</p>
<table role="presentation" cellpadding="0" cellspacing="0" align="center"><tr><td align="center" bgcolor="#ffffff" style="border-radius:40px;"><a {A(WA)} style="display:inline-block;padding:13px 30px;color:#9A7B2E;font-size:17px;font-weight:bold;letter-spacing:1px;text-decoration:none;border-radius:40px;">📱 WhatsApp 即時查詢</a></td></tr></table>
<p style="margin:14px 0 0;font-size:15px;"><a {A(L('https://aoaodelivery.com/catering-quote-enquiry/'))} style="color:#C8A24A;">或填免費報價查詢</a></p></td></tr>

<tr><td align="center" style="padding:22px 30px;background:#241A12;"><img src="https://aoaodelivery.com/wp-content/uploads/2026/07/kitchenAO_logo-white.png" width="120" alt="Kitchen AO" style="width:120px;height:auto;margin:0 auto 10px;display:block;">
<p style="margin:0 0 6px;color:#C9B18A;font-size:14px;line-height:18px;">WhatsApp +852 6901 1987 ｜ <a href="https://www.instagram.com/kitchen.ao/" target="_blank" rel="noopener noreferrer" style="color:#C9B18A;">IG @kitchen.ao</a> ｜ <a href="https://www.facebook.com/Kitchen.ao.official/" target="_blank" rel="noopener noreferrer" style="color:#C9B18A;">Facebook</a></p>
<p style="margin:0;color:#8a7a6e;font-size:13px;line-height:17px;">{{{{crm.business_name}}}}<br><a href="##crm.unsubscribe_url##" style="color:#9A8F7E;text-decoration:underline;">取消訂閱</a></p></td></tr>

</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body></html>
'''
assert '→' not in html and '——' not in html
open(os.path.join(HERE,'email.html'),'w',encoding='utf-8').write(html)
print('ok',len(html))
