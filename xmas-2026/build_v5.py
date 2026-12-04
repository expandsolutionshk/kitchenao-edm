# -*- coding: utf-8 -*-
"""Blog 2 聖誕派對食物 mock-up 生成器
用法：python3 build.py <輸出 html>"""
import html, sys, os, json, urllib.parse, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2_v3_data import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]

def img(p, w=600, h=450):
    return f'https://images.unsplash.com/{p}?w={w}&h={h}&fit=crop&crop=entropy&q=80&auto=format'

# 常見款式 vs Kitchen AO 對照（常見名稱: (常見重點, Kitchen AO 菜式, Kitchen AO 重點, 心思標籤)）
_IB = 'https://aoaodelivery.com/wp-content/uploads/2026/11/'
VSMAP = {
    '煙三文魚一口小食': ('脆餅配忌廉芝士及煙三文魚', '明太子芝士忌廉牛角酥', '脆餅換成牛角酥，夾入明太子芝士忌廉，鹹香柔滑', '2026 新菜', _IB + '20_26xmas-mentaiko-crossant.jpg'),
    '芝士流心多士粒': ('多士粒包芝士焗脆', '芒果粟子蓉冬日酥盒', '同樣一口一件，改用酥盒盛載日本栗子蓉及新鮮芒果粒', '2026 新菜', _IB + '20_26xmas-chestnut-pastry.jpg'),
    '香烤牛肉丸配番茄汁': ('牛肉丸配番茄汁', '夏威夷茄醬菠蘿燴手工肉丸', '肉丸改為人手打製，茄汁加入菠蘿，酸甜解膩', '人手製作', _IB + '20_26xmas-meatball.jpg'),
    '紅石榴果仁沙律': ('沙律菜配紅石榴及果仁', '紅寶神石榴大蝦柚肉沙律', '保留紅石榴，再加大蝦及柚肉，配柚子檸檬油醋汁', '2026 新菜', _IB + '20_26xmas-prawn-salad-600x600.jpg'),
    '巴馬火腿蜜瓜冷盤': ('火腿配蜜瓜平鋪上碟', '聖誕樹芝士火腿拼盤', '火腿不再平鋪，三款火腿配芝士砌成立體聖誕樹', '節日造型', _IB + 'xmas-tree-platter-1-t.webp'),
    '經典香烤聖誕火雞': ('原隻火雞在家烤 3 至 4 小時', '燒南乳香慢煮原隻黃油雞', '同樣原隻上枱，改用本地黃油雞南乳醃製慢煮，毋須自己烤', '中西合璧', _IB + '20_26xmas-chicken-2-768x768.jpg'),
    '香草烤原塊牛肉': ('原塊牛肉香草烘烤', '寶箱煙燻慢煮美國牛翼板肉', '同樣原塊上枱，改用稀有翼板肉慢煮後煙燻，以復古寶箱送上', '原箱上枱', _IB + '20_26xmas-beef-box.jpg'),
    '西班牙海鮮飯（Paella）': ('海鮮湯煮飯，原鑊上桌', '雙重龍蝦三重芝士煲仔鍋飯', '同樣原鍋上桌，飯底吸滿龍蝦汁，再加原個布袋芝士', '2026 新菜', _IB + '20_26xmas-bowl-jai-600x600.jpg'),
    '肉醬千層麵（Lasagna）': ('肉醬白汁層層焗', '香濃鹹蛋黃卡邦尼長通粉', '同樣濃郁芝士醬，改為流沙鹹蛋黃卡邦尼，港式新口味', '港式新意', _IB + '20_26xmas-carbonara-pene.jpg'),
    '法式聖誕馬卡龍': ('紅綠白配色馬卡龍', '雷射刻名馬卡龍', '同樣是馬卡龍，再刻上名字、Logo 或 Merry Christmas', '專屬刻字', 'https://aoaodelivery.com/wp-content/uploads/2025/05/DSC01522-768x577.jpeg'),
    '聖誕忌廉蛋糕': ('一個大蛋糕，要即場切件', '聖誕馴鹿脆脆開心果朱古力撻', '同樣有節日造型，改為一人一件開心果朱古力撻，不用切件', '節日造型', _IB + '20_26xmas-pistachio-tart-600x600.jpg'),
}
_VS = []
VS_CTA2 = {'法式聖誕馬卡龍': ('了解雷射刻名馬卡龍', 'https://aoaodelivery.com/blog/laser-printed-food-party/')}
def common(items, label='市面常見款式'):
    li = ''
    for n, d, p, u in items:
        go = ''
        if n in VSMAP:
            _VS.append((n,) + VSMAP[n])
        li += f'<li><b>{n}</b>{d.replace("（相片待揀）", "")}{go}</li>'
    return f'<p class="sub">{label}</p><ul class="cm-list">' + li + '</ul>'
def vs_block(cta=''):
    if not _VS: return ''
    rows = ''.join(f'<div class="vs-r"><div class="vs-a"><small>常見做法</small><b>{n}</b><p>{a}</p></div><div class="vs-ar" aria-hidden="true">›</div>'
                   f'<div class="vs-b"><img src="{im}" alt="{b}" loading="lazy" width="200" height="200"><div><small>Kitchen AO 升級版</small><b>{b}</b><em>{t}</em><p>{c}</p></div></div></div>' for n, a, b, c, t, im in _VS)
    _VS.clear()
    return f'<div class="vs"><p class="vs-k">同樣是聖誕菜</p><p class="vs-h">Kitchen AO 多咗咩心思？</p><p class="vs-s">對比市面常見做法，看看 Kitchen AO 的版本</p>{rows}{cta}</div>'

_TABN = [0]
AOHEAD = '<p class="aoh">全港人氣聖誕外賣推介｜Kitchen AO 到會精選</p>'
_AOC = re.compile(r'^<div class="aoc[^"]*">.*?<a class="[^"]*" href="([^"]*)">([^<]*)</a></div></div>', re.S)
def vs_merge(ao_html):
    if not _VS: return ao_html
    m = _AOC.match(ao_html)
    btns = ''
    if m:
        btns = f'<a class="vs-cta" href="{m.group(1)}">{m.group(2)} ›</a>'
        ao_html = ao_html[m.end():]
    for r in _VS:
        if r[0] in VS_CTA2:
            btns += f'<a class="vs-cta vs-cta2" href="{VS_CTA2[r[0]][1]}">{VS_CTA2[r[0]][0]} ›</a>'
    cta = f'<p class="vs-c">{btns}</p>' if btns else ''
    return vs_block(cta) + ao_html
def tabs(ao_html, hk_html, cm_html, labels=('常見款式', '到會精選', '編輯單點推介')):
    _TABN[0] += 1; k = _TABN[0]
    panes = (cm_html, AOHEAD + vs_merge(ao_html), hk_html)
    f0 = next(i for i, x in enumerate(panes) if x)  # 第一個有內容的分頁預設打開
    btn = ''.join(f'<button type="button" role="tab" class="tabb{" on" if i == f0 else ""}" data-t="{i}">{l}</button>' for i, (l, x) in enumerate(zip(labels, panes)) if x)
    pn = ''.join(f'<div class="tp{" on" if i == f0 else ""}" role="tabpanel" data-t="{i}">{x}</div>' for i, x in enumerate(panes) if x)
    return f'<div class="tabs" id="tabs{k}"><div class="tbs" role="tablist">{btn}</div>{pn}</div>'
def dishes(items):
    return '<p class="swipe">左右滑動查看更多 ›</p><div class="xd-grid">' + ''.join(
        f'<figure class="xd"><div class="ph"><img src="{img(p)}" width="600" height="450" loading="lazy" alt="{html.escape(n)}">'
        f'</div><figcaption><b>{n}</b><span>{d}</span></figcaption></figure>'
        for n, d, p, u in items) + '</div>'

HOLLY = ('<svg viewBox="0 0 48 24" aria-hidden="true"><path d="M24 12c-6-8-14-8-20-4 4 1 6 4 6 7 4-3 9-4 14-3zM24 12c6-8 14-8 20-4-4 1-6 4-6 7-4-3-9-4-14-3z" fill="#2F5D3A"/>'
         '<circle cx="21" cy="13" r="3" fill="#B03426"/><circle cx="27" cy="13" r="3" fill="#B03426"/><circle cx="24" cy="9" r="3" fill="#C9372A"/></svg>')

IB = 'https://aoaodelivery.com/wp-content/uploads/2026/11/'
V5 = ['寶箱煙燻慢煮美國牛翼板肉', '燒南乳香慢煮原隻黃油雞', '芒果粟子蓉冬日酥盒', '聖誕馴鹿脆脆開心果朱古力撻', '雙重龍蝦三重芝士煲仔鍋飯', '玫瑰醬泡菜海蝦意大利飯',
      '紅寶神石榴大蝦柚肉沙律', '紅寶神石榴煙火雞胸蜜桃沙律', '皇帝蟹棒蟹肉芒果牛油果沙律', '聖誕樹芝士火腿拼盤', '西班牙辣肉腸熔岩芝士杯', '明太子芝士忌廉牛角酥']
XS = '<span class="xs"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M12 5l-2-2M12 5l2-2M12 19l-2 2M12 19l2 2" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/></svg>XMAS SPECIAL</span>'
def xs(n): return XS if any(v in n for v in V5) else ''
P = 'https://aoaodelivery.com/product/'
LPU = 'https://aoaodelivery.com/catering/christmas/'
XCAT = 'https://aoaodelivery.com/product-category/christmas-party-catering-set/'
SERU = {'beef': XCAT + 'treasure-box-beef/', 'chicken': XCAT + 'golden-roast-chicken/', 'twin': XCAT + 'twin-treasures-chicken-beef/'}
ADDON = XCAT + 'christmas-add-ons/'
TREE_P = P + 'christmas-tree-cold-cut-cheese-platter/'
ALC = 'https://aoaodelivery.com/product-category/a-la-carte/'
def auto_url(n, dflt):
    if '寶箱煙燻慢煮美國牛翼板肉' in n: return SERU['beef']
    if '燒南乳香慢煮原隻黃油雞' in n: return SERU['chicken']
    if '聖誕樹芝士火腿拼盤' in n: return TREE_P
    if any(v in n for v in V5): return LPU + '#ao-dish-details'
    return dflt
def ao(title, groups, cta, pics=(), dflt=ALC, ctah=LPU):
    g = ''
    for t, s, its in groups:
        one = ' one' if len(its) == 1 else ''
        g += '<div class="a-sec">' + (f'<p class="a-st"><i></i>{t}<i></i></p>' if t else '') + f'<ul class="{one.strip()}">' + ''.join(
            f'<li>{xs(n)}<a href="{u or auto_url(n, dflt)}">{n}</a><span>{d}</span></li>'
            for n, d, u in its) + '</ul></div>'
    return (f'<div class="optA"><div class="a-in"><div class="a-top">{HOLLY}</div><p class="a-k">KITCHEN AO · CHRISTMAS MENU</p>'
            f'<h4>{title}</h4><p class="a-orn">— ✧ —</p>' + (('<div class="a-pics n' + str(len(pics)) + '">' + ''.join(f'<figure><img src="{IB}{f}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in pics) + '</div>') if pics else '') + f'{g}<a class="a-cta" href="{ctah}">{cta}</a></div></div>')

P = 'https://aoaodelivery.com/product/'
SNK = [('芝士焗釀啡蘑菇', '啡蘑菇釀入香草麵包糠及芝士焗香，一口一件。不含肉類的做法亦適合素食朋友，宜焗好後盡快上桌。', 'photo-1640456604089-cc18763be2b5', 'Nick Nice'),
       ('煙三文魚一口小食', '煙三文魚配忌廉芝士及蒔蘿，放在脆餅或多士上。屬冷盤小食，可預早擺盤，適合辦公室派對。', 'photo-1780134758247-f780bcb9dca5', 'waa towaw'),
       ('香烤牛肉丸配番茄汁', '肉丸沾滿微酸番茄汁，香濃多汁。醬汁有助保持濕潤，放久一點亦不易乾身。', 'photo-1768187067375-4cd5a79fec41', 'Kris Tian'),
       ('芝士流心多士粒', '外層金黃香脆，內裡芝士融化。最怕放涼變硬，宜最後才焗或用焗爐翻熱。', 'photo-1784217066743-4b7d5cde08fd', 'Rodrigo Rodrigues'),
       ('派對炸物拼盤', '洋蔥圈、炸雞塊及烤雞翼最受年輕人歡迎。炸物遇蒸氣會變腍，運送時宜用透氣容器。', 'photo-1766589152198-38630c391dfb', 'Diego Arenas de Rodrigo')]
SAL = [('紅石榴果仁沙律', '沙律菜拌入紅石榴粒、合桃及蘋果片，紅綠相映。醬汁宜另上，食用前才拌勻，菜葉保持爽脆。', 'photo-1662192513841-c890cc6ff3f9', 'kimia kazemi'),
       ('煙三文魚凱撒沙律', '凱撒醬配羅馬生菜、脆麵包粒及煙三文魚，百搭穩妥，亦是最多人接受的沙律款式。', 'photo-1745443710671-31f3f6fdc4b0', 'Meg von Haartman'),
       ('巴馬火腿蜜瓜冷盤', '火腿鹹香包裹香甜蜜瓜，經典意式開胃組合。無需翻熱，最適合先上桌招呼賓客。', 'photo-1746494557472-b00a5c871b93', 'Enmanuel Abreu')]
MAIN = [('經典香烤聖誕火雞', '釀入麵包粒、香草及洋蔥慢烤，配肉汁及蔓越莓醬。一隻 12 磅火雞約夠 10 至 12 人，在家烤製需時約 3 至 4 小時。', 'photo-1763689454945-4b0f3b151969', 'Prchi Palwe'),
        ('美式 BBQ 豬肋骨', '低溫煙燻後掃上 BBQ 醬，肉質軟嫩、輕易離骨。份量易分，適合人多的派對。', 'photo-1544025162-d76694265947', 'Alexandru-Bogdan Ghita'),
        ('香草烤原塊牛肉', '以香草、黑椒及海鹽塗抹後烘烤，切片粉嫩多汁，配燒汁或芥末。原塊上桌再切，最有派對氣氛。', 'photo-1529692236671-f1f6cf9683ba', 'José Ignacio Pompé'),
        ('香草檸檬烤三文魚', '以香草海鹽烤原塊三文魚，魚肉粉嫩多汁。口味清新，可照顧不吃紅肉的賓客。', 'photo-1728963228980-71c76178616a', 'Frolicsome Fairy')]
PAS = [('肉醬千層麵（Lasagna）', '肉醬、白汁及麵皮層層相疊，面層焗至金黃。保溫度高，即使放置一段時間仍然軟滑。', 'photo-1709429790175-b02bb1b19207', 'Emanuel Ekström'),
       ('西班牙海鮮飯（Paella）', '以海鮮湯煮黃金米飯，鋪滿大蝦及海鮮，色彩繽紛。原鑊上桌，視覺效果突出。', 'photo-1756066234813-b076c0adea9a', 'Rodrigo Rodrigues')]
CAKE = [('意大利聖誕蛋糕（Panettone）', '傳統發酵糕點，內有果乾，組織鬆軟如麵包。可常溫存放，適合預早購買。', 'photo-1762304887659-7d4127c1e2e6', 'Lee Milo'),
        ('聖誕忌廉蛋糕', '海綿蛋糕夾鮮果，外層輕盈忌廉，拍照效果佳。需冷藏，宜派對當日取貨。', 'photo-1766585449820-01a8fa6f1473', '光术 山影'),
        ('聖誕樹幹蛋糕（Bûche de Noël）', '源自法國，朱古力年輪紋路配糖霜雪花，象徵一整年的溫暖及好運。', 'photo-1484300681262-5cca666b0954', 'Jill Heyer'),
        ('立體聖誕樹蛋糕', '以抹茶或開心果忌廉唧成層層樹葉，點綴珍珠糖，切開前先拍照。（相片待揀）', 'photo-1766342043778-f9d550fe2329', 'Francesco Liotti')]
DES = [('彩繪薑餅人曲奇', '薑及肉桂香氣交織，畫上糖霜笑臉，亦是伴手禮之選。（相片待揀）', 'photo-1771274023071-9d37360a6638', 'Sotirios T. Kokkinos'),
       ('聖誕朱古力禮盒', '松露朱古力或榛子夾心朱古力，濃醇甘甜，亦適合交換禮物。', 'photo-1548741487-18d363dc4469', 'Igor Lifar'),
       ('聖誕樹 Cupcake', '頂部唧上抹茶忌廉樹冠，人手一個，不用切件分食。', 'photo-1647449337399-ce46ea92a675', 'Hannia Amador'),
       ('法式聖誕馬卡龍', '紅、綠、白配色，外脆內軟，小巧易拿。', 'photo-1543921879-815164944436', 'Diliara Garifullina'),
       ('暖心心太軟聖誕 Brownie', '加熱後內餡濃郁流心，配雲呢拿雪糕，冷熱交融。', 'photo-1654796605330-8a1248a2cb07', 'ABHISHEK HAJARE')]

AO_SNK = ao('聖誕前菜及小食精選', [
    ('聖誕前菜', '2026 聖誕新菜', [('芒果粟子蓉冬日酥盒', '日本栗子蓉配新鮮芒果粒，酸甜開胃', ''), ('明太子芝士忌廉牛角酥', '牛角酥夾入明太子芝士忌廉，鹹香柔滑', ''), ('西班牙辣肉腸熔岩芝士杯', '進口薩拉米辣肉腸配三重芝士，趁熱享用', '')]),
    ('精緻一口酥點及烘焙', '適合拍照及站立交流', [('蠔油鮑汁野菌鮑魚酥', '中式鮑魚融入酥皮點心，節日感十足', ''), ('焗雙色芝士吞拿魚脆法包', '外脆內軟，芝士拉絲', '')]),
    ('異國惹味熱食', '適合配啤酒及香檳', [('西班牙手工伊比利黑毛豬可樂餅', '外皮酥脆，內餡綿密', ''), ('墨西哥芝士粟米片配三色醬', '分享必備', P + 'a3100-cheese-nachos-with-flavorful-three-colour-salsa/'), ('忌廉芝士嫩雞墨西哥餡餅', '薄餅夾嫩雞及芝士', ''),
        ('日式雞皮餃子配酥炸洋蔥圈', '居酒屋風味', P + 'a1600-japanese-chicken-skin-dumplings-with-crispy-onion-rings/'), ('九層塔香酥雞', '外酥內嫩，佐酒一流', P + 'a2800-crispy-basil-chicken-dice/')]),
    ('創意海鮮及手工肉丸', '老少咸宜', [('鹹蛋黃焗釀蟹蓋', '蟹肉鮮味突出', ''), ('法式聖誕龍蝦汁燴蛋餃', '龍蝦湯慢燴手工蛋餃', ''),
        ('懷舊芝麻蝦滑多士配泰汁', '港式經典', P + 'a3400-deep-fried-sesame-shrimp-toast-with-thai-sauce/'), ('迷你芝士手打漢堡', '手打肉餅多汁', P + 'a0700-handmade-mini-cheeseburger/'),
        ('夏威夷茄醬菠蘿燴手工肉丸', '酸甜解膩', ''), ('蜜蜜燒雞翼配脆薯角', '最快被清盤的單品', P + 'a0500-honey-glazed-chicken-wings-w-potato-wedges/')])], '查看聖誕到會套餐', [('20_26xmas-chestnut-pastry.jpg', '芒果粟子蓉冬日酥盒'), ('20_26xmas-mentaiko-crossant.jpg', '明太子芝士忌廉牛角酥')], dflt=ALC + 'snacks/', ctah=LPU)
AO_SAL = ao('聖誕沙律及拼盤精選', [
    ('海鮮及鮮果沙律', '', [('皇帝蟹棒蟹肉芒果牛油果沙律', '配檸檬蛋黃醬', ''),
        ('紅寶神石榴大蝦柚肉沙律', '柚子檸檬油醋汁，酸甜解膩', ''), ('紅寶神石榴煙火雞胸蜜桃沙律', '青瓜乳酪醬，清爽輕盈', ''),
        ('油香煙三文魚特調凱撒沙律', '特製凱撒醬', P + 's0300-smoked-salmon-caesar-salad/')]),
    ('聖誕神秘加配｜派對焦點冷盤', '', [('聖誕樹芝士火腿拼盤（Shiny Cold Cut Tree-style Platter）', '火腿及芝士砌成立體聖誕樹，上桌即成拍照焦點', '')])], '瀏覽造型拼盤及沙律', [('20_26xmas-prawn-salad.jpg', '紅寶神石榴大蝦柚肉沙律')], ctah=ADDON)
AO_MAIN = ao('聖誕主菜精選', [('', '', [
    ('寶箱煙燻慢煮美國牛翼板肉', '稀有下肩胛翼板肉，慢煮後煙燻炙烤，復古寶箱盛載，全港限量 100 個', ''),
    ('燒南乳香慢煮原隻黃油雞，配聖誕玫瑰金巴利汁', '本地黃油雞，皮脆肉滑，中西合璧', ''),
    ('紅酒慢燴鮮蕃茄和牛牛肋條', '慢火燉煮數小時，軟嫩入味', P + 'm0240-red-wine-braised-fresh-tomato-and-wagyu-beef-short-ribs-4-pounds/'),
    ('香烤寶雲酥羊架（五至七成熟）', '香草芥末麵包糠，外酥內嫩', ''),
    ('西班牙脆嫩乳香乳豬', '皮脆如玻璃，帶淡淡奶香', P + 'm0600-spanish-style-crispy-suckling-pig/'),
    ('烤燶邊香草蜜糖鹿兒島叉燒扒', '邊緣焦香，蜜糖香草交融', ''),
    ('炭烤泰式檸檬葉爆汁豬頸肉', '爽脆爆汁，配酸辣汁', '')])], '查看聖誕主菜套餐', [('20_26xmas-beef-box.jpg', '寶箱煙燻慢煮美國牛翼板肉'), ('20_26xmas-chicken-2.jpg', '燒南乳香慢煮原隻黃油雞')], ctah=XCAT)
AO_PAS = ao('節日意粉及飯精選', [
    ('意粉', '', [('黑松露野菌蘆筍忌廉扁意粉', '掛汁力強', ''), ('爆炒 XO 醬蜆肉香蒜意大利麵', '港式鑊氣', P + 'p04l-pan-fried-xo-sauce-clam-and-garlic-pasta-4-pounds/'),
        ('香濃鹹蛋黃卡邦尼長通粉', '流沙鹹蛋黃芝士醬', ''), ('芝士焗特調肉醬蝴蝶粉', '焗至芝士拉絲', '')]),
    ('飯', '', [('雙重龍蝦三重芝士煲仔鍋飯', '原個布袋芝士流心，飯底吸滿龍蝦汁', ''), ('玫瑰醬泡菜海蝦意大利飯', '韓式玫瑰醬，微辣開胃', ''),
        ('泰國蝦頭油珍珠帶子海鮮蟹籽炒飯', '粒粒分明，鮮味滿溢', '')])], '預訂聖誕主食', [('20_26xmas-bowl-jai.jpg', '雙重龍蝦三重芝士煲仔鍋飯'), ('20_26xmas-korea-rice.jpg', '玫瑰醬泡菜海蝦意大利飯')])
AO_DES = ao('冬日手工甜品', [('', '', [
    ('聖誕馴鹿脆脆開心果朱古力撻', '開心果白朱古力醬配脆脆及開心果碎，朱古力曲奇鹿角，輕盈應節', ''),
    ('法式七彩馬卡龍', '小巧易拿', P + 'd01-french-colorful-macarons-10-pieces/')])], '預訂聖誕甜品', [('20_26xmas-pistachio-tart.jpg', '聖誕馴鹿脆脆開心果朱古力撻')], dflt=ALC + 'dessert/', ctah=ALC + 'dessert/')

EB = ('<div class="xeb"><div class="xeb-l xbg"><svg class="sf" style="right:14px;top:12px;width:22px" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M12 5l-2-2M12 5l2-2M12 19l-2 2M12 19l2 2" stroke="currentColor" stroke-width="1.4" fill="none" stroke-linecap="round"/></svg><small>EARLY BIRD</small><b>聖誕套餐 八八折</b><span>即日起至 2026 年 12 月 13 日 23:59</span></div>'
      '<div class="xeb-c"><small>優惠碼</small><b>EARLY88</b><span>12% OFF</span></div></div>')
SNOW = ('<svg class="sf" style="{s}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M12 5l-2-2M12 5l2-2M12 19l-2 2M12 19l2 2" '
        'stroke="currentColor" stroke-width="1.4" fill="none" stroke-linecap="round"/></svg>')
TOC = [('tradition', '聖誕節傳統食物'), ('style', '派對食物添節日氣氛'), ('snacks', '聖誕前菜及小食'), ('salad', '沙律、冷盤及拼盤'), ('mains', '聖誕主菜'), ('pasta', '意粉及飯'), ('kids', '聖誕親子小食'),
       ('dessert', '甜品、蛋糕及薑餅人'), ('diy', '聖誕小食 DIY'), ('portion', '按聚會形式配搭及份量'), ('budget', '預算及送貨小貼士'), ('venues', '不同場地派對安排'), ('faq', '常見問題'), ('summary', '編輯總結')]
tocli = ''.join(f'<li><a href="#{a}"><i>{i:02d}</i>{t}</a></li>' for i, (a, t) in enumerate(TOC, 1))
def h2(i, a, t): return f'<h2 class="ao-h2" id="{a}"><span class="no">{i:02d}</span>{t}</h2>'

FAQ = [('香港聖誕外賣有甚麼推介？', '想在家或公司開聖誕派對，可選已配搭好的聖誕到會套餐。以香港到會品牌 Kitchen AO 為例（2025 年聖誕套餐售出超過 600 套），2026 聖誕套餐有聖誕寶藏箱（寶箱煙燻慢煮美國牛翼板肉，HK$1,928 起）、聖誕金雞獻禮（原隻黃油雞，HK$1,688 起）及 48 至 100 人的聖誕開箱雙寶，並可加配聖誕樹芝士火腿拼盤，12 月 12 日至 27 日全港送貨。'),
       ('聖誕外賣邊間好？點樣揀？', '揀聖誕外賣可留意四點：是否按人數配搭好份量、主菜有沒有聖誕節慶感（例如原隻燒雞或燒牛肉）、能否送到指定地址，以及平安夜及聖誕節送貨時段是否充足。聖誕套餐適合 5 至 100 人，可自由配搭八款 XMAS SPECIAL 新菜，並獲多位明星及美食 KOL 選用。'),
       ('聖誕節吃什麼？', '經典聖誕食物包括烤火雞、蜜汁火腿、薑餅人及聖誕蛋糕；香港人的聖誕派對餐單還少不了雞翼、沙律、炒飯及各式分享小食，中西菜式共冶一爐。'),
       ('為甚麼聖誕節要吃火雞？', '火雞原產美洲，16 世紀傳入英國後逐漸成為聖誕大餐的經典菜式；體型大、份量足，適合一家大小及親友分享，由主人家切開分給賓客，亦帶有分享的儀式感。'),
       ('聖誕派對食物有甚麼？', '常見的聖誕派對食物包括手指小食（焗釀蘑菇、煙三文魚小食、雞翼）、沙律及冷盤、焦點主菜（火雞、燒牛肉、原隻烤雞、乳豬）、意粉或焗飯，以及聖誕蛋糕、薑餅人曲奇等甜品。'),
       ('聖誕派對小食有甚麼推介？', '宜選方便拿取、不沾手的一口小食，例如焗釀蘑菇、煙三文魚小食、雞翼、迷你漢堡及芝士杯，並混合冷熱款式，照顧不同口味。'),
       ('一隻火雞夠幾多人吃？', '一般按每人約 1 磅（約 450 克）連骨火雞估算，即 12 磅火雞約夠 10 至 12 人。如同時有其他主菜，份量可酌量減少。'),
       ('Panettone 和聖誕蛋糕有甚麼分別？', 'Panettone 是意大利傳統發酵糕點，組織似麵包，內有果乾，較耐存放；聖誕忌廉蛋糕需冷藏，口感輕盈，造型較多變化。'),
       ('聖誕派對食物預算每位大約幾錢？', '市面連鎖快餐聖誕套餐一般約每位 HK$70 至 200；到會派對套餐包括原隻主菜、沙律、主食及甜品，以 2026 Kitchen AO 聖誕套餐為例，原價約每位 HK$226 至 386，人數愈多每位愈低。'),
       ('Party Room 聖誕派對食物怎樣安排？', '先確認 Party Room 入場時間、送貨可否直送房間及有沒有雪櫃，送貨時間宜定在入場後 15 至 30 分鐘。Party Room 多數只有微波爐，宜選燉煮、焗飯及原隻燒肉等保溫度高的菜式，炸物最後吃，並預留長枱冷熱分開擺放。'),
       ('學校、教會或機構聖誕活動訂到會要注意甚麼？', '先確認場地的飲食及明火規定，按出席上限選套餐並加配後備小食，預先統計素食、清真及過敏需要；機構採購如需正式報價及收據，可先索取報價。'),
       ('聖誕派對小食點樣配份量？', '一般按每人 4 至 6 件聖誕派對小食估算；如小食之後仍有主菜，每人 3 至 4 件已足夠。款式宜冷熱各半，炸物留到最後上枱，保持香脆。'),
       ('聖誕派對食物要提早幾多預訂？', '平安夜及聖誕節是送貨高峰，時段較快額滿，建議盡早預訂。2026 年 12 月 13 日 23:59 前預訂聖誕套餐，輸入優惠碼 EARLY88 更可享八八折（12% OFF）。')]
faqh = ''.join(f'<details class="ao-faq"{" open" if i == 0 else ""}><summary>{q}</summary><div class="a">{a}</div></details>' for i, (q, a) in enumerate(FAQ))
ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)
ld2 = json.dumps({'@context': 'https://schema.org', '@type': 'ItemList', 'name': '2026 全港人氣聖誕外賣推介（Kitchen AO 編輯之選）', 'itemListElement': [
    {'@type': 'ListItem', 'position': i, 'name': n, 'url': u} for i, (n, u) in enumerate([
        ('Kitchen AO 聖誕寶藏箱', P + '5-6pax-christmas-set-treasure-box-beef/'), ('Kitchen AO 聖誕金雞獻禮', P + '5-6pax-christmas-set-golden-roast-chicken/'), ('Kitchen AO 聖誕開箱雙寶', P + '48-54pax-christmas-set-twin-treasures-chicken-beef/'),
        ('Kitchen AO 聖誕樹芝士火腿拼盤', TREE_P), ('Kitchen AO 2026 XMAS SPECIAL 聖誕新菜', LPU + '#ao-dish-details')], 1)]}, ensure_ascii=False)
WA = 'https://wa.me/85269011987?text=' + urllib.parse.quote('你好，我想查詢聖誕派對食物及套餐。')

def row(pax, a, b, c, d, e, link, url):
    L = ['小食', '沙律／冷盤', '主菜', '意粉／飯', '甜品']
    return (f'<tr><td class="rh">{pax}</td>' + ''.join(f'<td data-label="{l}">{v}</td>' for l, v in zip(L, [a, b, c, d, e]))
            + f'<td data-label="參考套餐"><a href="{url}">{link}</a></td></tr>')

# KV Option 1（由 kv_xmas.py 取得；手機 .m 規則轉為 @media）
import re as _re
_src = open(os.path.join(HERE, 'kv_xmas.py'), encoding='utf-8').read().split('def pair(')[0].replace("OUT = sys.argv[1]", "")
_src = _src.replace("薑餅人2026'", "薑餅人2026編輯精選香港人聖誕餐點準備聖誕小食及派對食物推介聖誕派對小食聖誕甜品聖誕蛋糕由暖場小食到推介'", 1)
_src = _src.replace('文：Kitchen AO 編輯部', '文：Kitchen AO 小編 Amy')
_src = _src.replace('>聖誕派對食物指南</b>', '>聖誕小食推介</b>', 1).replace('香港人聖誕派對<br><span class="rib"><em>吃甚麼？</em>', '香港人聖誕餐<br><span class="rib"><em>點準備？</em>', 1).replace('<p class="dek"><b>小食・主菜・甜品・蛋糕</b><br>附份量公式及預算參考</p>', '<p class="dek"><b>聖誕小食及派對食物推介</b><br>由暖場小食到聖誕甜品</p>', 1)
_kv = {}; exec(_src, _kv)
_mob = '\n'.join(l.replace('.m .k', '.k') for l in _kv['CSS'].splitlines() if l.startswith('.m '))
_base = '\n'.join(l for l in _kv['CSS'].splitlines() if not l.startswith('.m ') and not l.startswith('.k2') and not l.startswith('/* ===== Option 2'))
KVCSS = _base + '\n.ao-article .kvw{margin:0 0 26px;border-radius:14px;overflow:hidden}\n@media(max-width:640px){' + _mob + '}'
KV = '<div class="kvw">' + _kv['k1']() + '</div>'
KVFONT = _kv['FONT']
CSS = open(os.path.join(HERE, 'master.css'), encoding='utf-8').read() + open(os.path.join(HERE, 'xmas.css'), encoding='utf-8').read() + KVCSS + HK_CSS

PARTS = {'tradition': ('第一部分', '聖誕美食文化'), 'snacks': ('第二部分', '聖誕美食推介'), 'diy': ('第三部分', '籌備派對')}
tocg = ''.join((f'<li class="pt"><small>{PARTS[a][0]}</small>{PARTS[a][1]}</li>' if a in PARTS else '') + f'<li><a href="#{a}"><i>{i:02d}</i>{t}</a></li>' for i, (a, t) in enumerate(TOC, 1))
IGU = 'https://aoaodelivery.com/wp-content/uploads/2026/11/'
SETS_SB = [('2026-XMAS-IG-11-600x750.jpg', '5–6', '5-40 人．全港限量 100 個', '聖誕寶藏箱', '煙燻慢煮美國牛翼板肉盛宴', '1,928', P + '5-6pax-christmas-set-treasure-box-beef/'),
           ('2026-XMAS-IG-10-600x750.jpg', '5–6', '5-40 人．全港限量 100 個', '聖誕金雞獻禮', '燒南乳香慢煮原隻黃油雞', '1,688', P + '5-6pax-christmas-set-golden-roast-chicken/'),
           ('2026-XMAS-IG-16-600x750.jpg', '48–54', '48-100 人．年尾大型派對首選', '聖誕開箱雙寶', '原隻黃油雞 × 煙燻牛翼板肉', '12,418', P + '48-54pax-christmas-set-twin-treasures-chicken-beef/')]
SB_SETS = ('<p class="sb-h">推介聖誕套餐</p>' + ''.join(
    f'<a class="sx" href="{u}"><span class="sx-ph"><img src="{IGU}{im}" alt="{n}" loading="lazy"><em><b>{px}</b>pax</em></span>'
    f'<span class="sx-tx"><small>{k}</small><b>{n}</b><i>{d}</i><strong>HK$<span>{pr}</span> 起</strong><u>立即配搭菜式</u></span></a>' for im, px, k, n, d, pr, u in SETS_SB)
    + '<a class="sb-all" href="https://aoaodelivery.com/catering/christmas/">查看全部聖誕到會套餐</a>')
BIZ = [('🍱', '商務飯盒'), ('🤝', 'Team Building'), ('🥂', '酒會 Finger Food 及 Canapé'), ('🎀', '簡易開張套餐'), ('🎪', 'Event 活動'), ('🏆', 'Annual Dinner'),
       ('🍸', 'Cocktail 服務（Free Flow、Cocktail Bar）'), ('🤵', '服務生安排'), ('📝', '訂製食譜 Customised Recipe')]
WA_BIZ = 'https://api.whatsapp.com/send?phone=85269011987&text=' + urllib.parse.quote('企業及商務到會服務查詢')
SB_B2B = ('<p class="sb-h">CORPORATE｜公司聖誕派對</p><b class="b2-t">年終派對及公司聚餐到會</b>'
          '<ul class="b2-l"><li>5 至 100 人，送到辦公室及場地</li><li>可提供正式報價及收據</li></ul>'
          '<a class="b2-btn" href="https://aoaodelivery.com/catering-quote-enquiry/">索取公司到會報價</a>'
          '<details class="biz"><summary><span><small>FOR BUSINESS</small>企業及商務到會服務</span><i aria-hidden="true"></i></summary><div class="biz-p"><ul>'
          + ''.join(f'<li><em>✓</em><span>{e}</span>{t}</li>' for e, t in BIZ)
          + f'</ul><a class="biz-wa" href="{WA_BIZ}" target="_blank" rel="noopener">WhatsApp 聯絡企業客戶專員</a><a class="biz-lk" href="https://aoaodelivery.com/business-event/">商務活動簡介</a></div></details>')
SB_CSS = """
aside .stk{position:static}
.lay>aside{align-self:stretch}
.lay>main,.lay>aside{min-width:0}
@media(max-width:1000px){.lay{grid-template-columns:minmax(0,1fr)!important}}
aside>.sb{margin:0 0 14px}
#stoc{max-height:calc(100vh - var(--hdr,0px) - 400px);min-height:220px;overflow-y:auto;overscroll-behavior:contain}
.sb-meta{display:block!important;padding:2px 2px 4px}.sb-meta div{display:flex;gap:14px;align-items:baseline;font-size:13.5px;margin:0 0 7px;color:#1A1A1A}.sb-meta div:last-child{margin:0}.sb-meta div b{display:inline!important;flex:0 0 auto;font-size:13px!important;color:#9A8f7e!important;font-weight:400!important}.sb-meta div span{font-weight:700}
.meta-m{display:none}
.sb-au .au{display:flex;align-items:center;gap:12px;text-decoration:none!important;color:#1A1A1A!important;margin:0 0 8px}
.sb-au .au img{box-sizing:border-box;flex:0 0 56px;width:56px!important;height:56px!important;border-radius:50%;object-fit:cover;background:#fff;border:1px solid #E6DCC8;padding:0!important;margin:0!important}
.sb-au .au small{display:block;font-size:11.5px;color:#9A8f7e}
.sb-au .au b{display:block;font-size:15px;font-weight:800}
.sb-au .au-bio{font-size:13px!important;line-height:1.65!important;color:#4A4238;margin:0 0 6px!important}
.au-rv{font-size:12.5px!important;color:#9A8f7e;margin:0 0 10px!important}
.sb-au .sb-meta{border-top:1px dashed #E2D6BC;padding-top:8px!important}
.aubox{display:flex;gap:16px;align-items:flex-start;border:1px solid #E6DCC8;border-radius:14px;background:#FFFCF5;padding:18px 20px;margin:28px 0 0}
.aubox img{box-sizing:border-box;flex:0 0 68px;width:68px!important;height:68px!important;border-radius:50%;object-fit:contain;background:#FBF7EE;border:1px solid #E6DCC8;padding:11px;margin:0!important}
.aubox small{display:block;font-size:11.5px;letter-spacing:.14em;color:#9A7B2E;font-weight:800}
.aubox a{text-decoration:none!important;color:#1A1A1A!important}.aubox a b{font-size:17px}
.aubox p{font-size:14px!important;line-height:1.75!important;color:#4A4238;margin:6px 0 0!important}
.aubox .au-rv{margin:8px 0 0!important;color:#9A8f7e!important;font-size:13px!important}
.meta-m a{color:#9A7B2E!important;text-decoration:none!important;font-weight:700}
@media(max-width:1000px){.meta-m{display:block}aside .sb-au{display:none!important}}
aside .stick{position:sticky;top:calc(var(--hdr,0px) + 16px);transition:top .2s;display:flex;flex-direction:column;gap:14px}
.stoc{max-height:calc(100vh - 330px);min-height:220px;overflow:auto}
.prog{height:4px;background:#EBE3D2;border-radius:2px;margin:0 0 10px;overflow:hidden}.prog span{display:block;height:100%;width:0;background:#C8A24A}
.sb-toc li.pt{margin:12px 0 2px!important;padding:6px 0 4px;border-top:1px solid #EBE3D2;font-size:12.5px;font-weight:800;color:#1A1A1A}
.sb-toc li.pt:first-child{margin-top:0!important;border-top:0}
.sb-toc li.pt small{display:block;font-size:10.5px;letter-spacing:.2em;color:#C8A24A;font-weight:700}
.sb-toc li.pt+li a{border-top:0}
.sbx{background:#111!important;border-color:#2a2620!important}
.sbx .sb-h{color:#C8A24A}
.sx{display:flex;gap:12px;padding:12px 0;border-top:1px solid rgba(200,162,74,.3);text-decoration:none!important;color:#EDE6D8}
.sx:first-of-type{border-top:0;padding-top:4px}
.sx-ph{position:relative;flex:0 0 96px;width:96px}
.sx-ph img{width:96px;aspect-ratio:4/5;object-fit:cover;display:block}
.sx-ph em{position:absolute;top:0;right:0;background:#fff;border-left:1px solid #111;border-bottom:1px solid #111;padding:3px 5px;line-height:1;font-style:normal;font:700 7.5px/1 "Helvetica Neue",Arial,sans-serif;color:#111}
.sx-ph em b{font:italic 400 12px/1 Baskerville,"Baskerville Old Face",Georgia,serif;color:#9A7B2E;margin-right:2px}
.sx-tx{display:flex;flex-direction:column;min-width:0}
.sx-tx small{font-size:10.5px;font-weight:700;letter-spacing:.08em;color:#C8A24A;margin:0 0 3px}
.sx-tx b{font-family:"Songti TC","Noto Serif TC",serif;font-size:16px;color:#fff;line-height:1.35}
.sx-tx i{font-style:normal;font-size:12px;color:#CFC7B8;line-height:1.45;margin:2px 0 6px}
.sx-tx strong{font-size:11px;font-weight:400;color:#C8A24A;letter-spacing:.06em}.sx-tx strong span{font-size:16px;color:#fff;font-weight:600;margin:0 2px}
.sx-tx u{text-decoration:none;align-self:flex-start;margin-top:8px;font-family:Baskerville,"Songti TC",Georgia,serif;font-size:14px;color:#E4C77E;border-bottom:1px solid #C8A24A;padding-bottom:2px}
.sbx .sb-all{color:#E4C77E!important;border-top:1px solid rgba(200,162,74,.3);padding-top:10px}
.sb-b2b{background:#FBF7EE!important;border-color:#C8A24A!important}
.b2-t{display:block;font-size:16px;color:#1A1A1A;line-height:1.45;margin:0 0 8px}
.b2-l{margin:0 0 12px!important;padding:0 0 0 18px!important;font-size:13px;line-height:1.7;color:#4A4238}.b2-l li{margin:0 0 2px!important}
.b2-btn{display:block;text-align:center;background:#1A1A1A;color:#E4C77E!important;font-weight:800;font-size:14px;letter-spacing:.06em;padding:11px;text-decoration:none!important}
.b2-lk{display:block;text-align:center;margin-top:8px;font-size:13px;color:#9A7B2E!important;font-weight:700}
.biz{margin-top:12px;border:1px solid #C8A24A;border-radius:10px;background:#fff;overflow:hidden}
.biz summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 14px}
.biz summary::-webkit-details-marker{display:none}
.biz summary span{font-size:14px;font-weight:800;color:#1A1A1A;line-height:1.3}
.biz summary small{display:block;font-size:10.5px;letter-spacing:.2em;color:#9A7B2E;font-weight:700}
.biz summary i{width:9px;height:9px;border-right:2px solid #9A7B2E;border-bottom:2px solid #9A7B2E;transform:rotate(45deg);margin-top:-4px;transition:transform .2s}
.biz[open] summary i{transform:rotate(-135deg);margin-top:4px}
.biz-p{padding:0 12px 14px;border-top:1px solid #EBE3D2}
.biz-p ul{list-style:none;margin:10px 0 12px!important;padding:0!important;background:#F7F8FB;border:1px solid #E6E8F0;border-radius:10px}
.biz-p li{display:flex;align-items:center;gap:8px;margin:0!important;padding:8px 10px;border-top:1px solid #E6E8F0;font-size:13px;font-weight:700;color:#1A1A1A;line-height:1.4}
.biz-p li:first-child{border-top:0}
.biz-p li em{flex:0 0 20px;height:20px;border-radius:50%;background:linear-gradient(135deg,#E4C77E,#B8913A);color:#1A1A1A;font:800 11px/20px sans-serif;text-align:center;font-style:normal}
.biz-p li span{flex:0 0 18px;text-align:center}
.biz-wa{display:block;text-align:center;background:linear-gradient(135deg,#E4C77E,#B8913A);color:#1A1A1A!important;font-weight:800;font-size:13.5px;padding:11px;border-radius:24px;text-decoration:none!important}
.biz-lk{display:block;text-align:center;margin-top:8px;border:1.5px solid #1A1A1A;color:#1A1A1A!important;font-weight:700;font-size:13.5px;padding:9px;border-radius:24px;text-decoration:none!important}
.stc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:6px 0 24px}
.stc-i{background:#fff;border:1px solid #EBE3D2;border-radius:12px;overflow:hidden;display:flex;flex-direction:column;padding:14px 14px 16px}
.stc-tx b{display:flex;align-items:center;gap:6px;font-size:17px;color:#1A1A1A;margin:0 0 6px}
.stc-tx b span{font-size:20px}
.stc-tx p{margin:0 0 10px!important;font-size:14px;line-height:1.7;color:#3f3a33}
.stc-tx small{display:block;font-size:11px;letter-spacing:.15em;color:#9A7B2E;font-weight:700;margin:0 0 2px;padding-top:8px;border-top:1px dashed #E2D6BC}
.stc-tx p.rec{margin:0 0 12px!important;font-size:13.5px;line-height:1.8;color:#1A1A1A;font-weight:600}
.stc-tx p.rec a{color:#1A1A1A!important;text-decoration:underline!important;text-decoration-color:#C8A24A!important;text-underline-offset:3px}
.stc-tx p.rec a:hover{color:#9A7B2E!important}
.stc-ph{display:block;margin:auto auto 10px;width:100%;max-width:170px;background:#FBF7EE;border-radius:8px;overflow:hidden}
.stc-ph img{display:block;width:100%;aspect-ratio:1/1;object-fit:contain}
.stc-cta{display:block;text-align:center;font-size:13px;font-weight:700;color:#9A7B2E!important;border:1px solid #C8A24A;border-radius:20px;padding:7px 10px;text-decoration:none!important}
.stc-cta:hover{background:#C8A24A;color:#111!important}
.stc-i{padding-top:0!important}
.stc-hd{margin:0 -14px 12px;padding:14px 14px 12px;border-radius:11px 11px 0 0;color:#fff}
.stc-hd b{color:#fff!important;margin:0 0 4px!important}
.stc-hd p{color:rgba(255,255,255,.88)!important;margin:0!important;font-size:13.5px!important;line-height:1.7!important}
@media(max-width:640px){.stc-hd p{min-height:3.4em}}
.c1 .stc-hd{background:linear-gradient(135deg,#2F5D3A,#24482D)}
.c2 .stc-hd{background:linear-gradient(135deg,#A8352A,#7E241C)}
.c3 .stc-hd{background:linear-gradient(135deg,#2A2622,#141414)}.c3 .stc-hd b{color:#E4C77E!important}
.stc-hd + small{border-top:0!important;padding-top:0!important}
@media(max-width:640px){.stc-hd{margin:0 -12px 10px;padding:12px}}
@media(max-width:640px){.stc{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;padding:0 0 8px;margin-right:-4px;scrollbar-width:none}.stc::-webkit-scrollbar{display:none}.stc-i{flex:0 0 78%;scroll-snap-align:start;padding:12px}.stc-tx b{font-size:15.5px}.stc-tx p{font-size:13.5px;margin-bottom:6px!important}.stc-ph{max-width:140px}}
.tabs{margin:10px 0 34px}
.tbs{display:flex;gap:4px;margin-left:auto!important;margin-right:auto!important;background:#EDE6D6;border-radius:30px;padding:4px;width:max-content;max-width:100%;margin:0 auto 14px;overflow-x:auto;scrollbar-width:none}
.tbs::-webkit-scrollbar{display:none}
.tabb{flex:0 0 auto;border:0;background:transparent;color:#6b6258;font:700 14px/1 -apple-system,"PingFang HK",sans-serif;padding:10px 18px;border-radius:24px;cursor:pointer;white-space:nowrap;transition:background .2s,color .2s}
.tabb.on{background:#C8A24A;color:#111}
.tabs .tp{background:#fff;border-radius:14px;padding:20px;box-shadow:0 2px 12px rgba(60,40,15,.07)}
.tabs.js .tp{display:none}.tabs.js .tp.on{display:block}
.tp>*:last-child{margin-bottom:0!important}.tp>*:first-child{margin-top:0!important}
.cm-list{margin:0 0 10px!important;padding:0 0 0 18px!important;font-size:14.5px;line-height:1.8;color:#3f3a33}
.cm-list li{margin:0 0 6px!important}.cm-list b{color:#1A1A1A;margin-right:6px}
@media(max-width:640px){.tabb{font-size:13px;padding:9px 13px}.tbs{margin-left:auto!important;margin-right:auto!important}.tabs .tp{padding:14px}}
.lz{display:flex;gap:18px;align-items:center;background:#FBF7EE;border:1px solid #C8A24A;border-radius:12px;padding:16px;margin:0 0 18px}
.lz img{flex:0 0 190px;width:190px;aspect-ratio:1/1;object-fit:cover;border-radius:8px}
.lz small{display:block;font-size:11px;letter-spacing:.2em;color:#9A7B2E;font-weight:700;margin:0 0 4px}
.lz b{display:block;font-size:18px;color:#1A1A1A;margin:0 0 6px}
.lz p{margin:0 0 8px!important;font-size:14.5px;line-height:1.75;color:#3f3a33}
.lz p.lz-m{font-size:13.5px}.lz p.lz-m b{display:inline;font-size:13.5px;color:#B03426}
.lz-a{display:inline-block;background:#1A1A1A;color:#E4C77E!important;font-weight:800;font-size:13.5px;padding:9px 16px;text-decoration:none!important;margin:4px 10px 0 0}
.lz-b{display:inline-block;font-size:13.5px;font-weight:700;color:#9A7B2E!important;border-bottom:1px solid #C8A24A;text-decoration:none!important}
@media(max-width:640px){.lz{flex-direction:column;align-items:stretch}.lz img{width:100%;flex:none;aspect-ratio:4/3}}
.diyf{margin:4px 0 12px;max-width:420px}.diyf img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:8px;background:#F5EFE2}
.diyf figcaption{margin-top:5px;font-size:12px;font-style:italic;color:#9A8F7E}
.cmpf{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:4px 0 12px}
.cmpf figure{margin:0}.cmpf img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:8px;background:#F5EFE2}
.cmpf figcaption{margin-top:5px;font-size:12px;color:#9A8F7E;font-style:italic}.cmpf figcaption b{display:block;font-style:normal;font-size:13.5px;color:#1A1A1A}
.needs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 28px;margin:6px 0 22px}
.nd{display:block;padding:14px 0 16px;border-top:1px solid #D9CDB3}
.nd>div{display:block}
.nd-e{display:inline-block;font-size:18px;margin:0 6px 0 0;vertical-align:-2px}
.nd b{display:inline;font-size:15.5px;color:#1A1A1A}
.nd p{margin:6px 0 0!important;font-size:14px;line-height:1.65;color:#4A4238}
@media(max-width:900px){.needs{grid-template-columns:repeat(2,minmax(0,1fr));gap:0 18px}}
@media(max-width:640px){.nd{padding:12px 0 14px}.nd b{font-size:14.5px}.nd p{font-size:13px}.nd-e{font-size:16px}}
.swh{display:none}
@media(max-width:640px){.swh{display:block;margin:0 0 6px!important;font-size:12px;color:#9A7B2E;font-weight:700;text-align:right}
.ao-rtable.slide{margin-left:0!important;margin-right:0!important}
.ao-rtable.slide tbody{display:flex!important;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;padding:0 0 8px;scrollbar-width:none}
.ao-rtable.slide tbody::-webkit-scrollbar{display:none}
.ao-rtable.slide tr{flex:0 0 80%;width:80%!important;margin:0!important;scroll-snap-align:start}}
.dek2{margin:-4px 0 6px!important;font-size:14px;font-weight:700;color:#9A7B2E;letter-spacing:.06em}
.aoh{margin:0 0 12px!important;text-align:center;font-size:13px;font-weight:800;letter-spacing:.12em;color:#9A7B2E}
.ans{background:#111;color:#EDE6D8;border:1px solid #C8A24A;outline:1px solid rgba(200,162,74,.35);outline-offset:-6px;border-radius:4px;padding:22px 24px;margin:6px 0 30px}
.ans-k{margin:0 0 4px!important;font-size:11px;letter-spacing:.3em;color:#C8A24A;font-weight:700}
.ans-h{margin:0 0 12px!important;font-size:20px!important;color:#fff!important;border:0!important;padding:0!important}
.ans-h:before,.ans-h:after{display:none!important}
.ans ol{margin:0 0 12px!important;padding-left:20px!important;font-size:14.5px;line-height:1.8}
.ans li{margin:0 0 6px!important;color:#CFC7B8}.ans li a{color:#E4C77E!important;text-decoration:underline!important;text-decoration-color:#C8A24A!important;text-underline-offset:3px}.ans li a b{color:#E4C77E}
.ans-n{margin:0!important;font-size:13px;color:#9b948a}.ans-n a{color:#E4C77E!important}
@media(max-width:640px){.ans{padding:18px 16px}.ans-h{font-size:17px!important}.ans ol{font-size:13.5px}}
@media(max-width:640px){.hk-list{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding:0 0 8px;margin-bottom:18px}
.hk-list::-webkit-scrollbar{display:none}
.hk{flex:0 0 82%;scroll-snap-align:start;margin:0!important;padding:14px!important;border:1px solid #EBE3D2!important;border-radius:12px;background:#fff}
.hk-fig{max-width:none!important}.hk-fig img{aspect-ratio:4/3;max-height:none}
.tp .sub+.hk-list:before{content:none}
.hk-list+.sub,.tp .sub{position:relative}
.hk-list.one{display:block}.hk-list.one .hk{width:auto}
.tp p.sub.sw:after{content:"左右滑動 ›";float:right;font-size:11.5px;letter-spacing:0;color:#9A7B2E;font-weight:700}}
.mtoc{display:none}.mbar,.drawer,.drawer-bg{display:none}
@media(max-width:1000px){aside .stick{position:static}aside .stick .stoc{display:none}
.mtoc{display:block!important;background:#FBF7EE;border:1px solid #C8A24A;border-radius:12px;margin:8px 0 30px;padding:0 14px;font-family:-apple-system,"PingFang HK",sans-serif}
.mtoc summary{list-style:none;display:flex;align-items:center;gap:8px;padding:14px 2px;font-weight:800;color:#1A1A1A;cursor:pointer;font-size:15px}
.mtoc summary::-webkit-details-marker{display:none}
.mtoc summary em{font-style:normal;font-weight:600;font-size:12.5px;color:#9A7B2E}
.mtoc summary i{margin-left:auto;font-style:normal;color:#9A7B2E;transition:transform .2s}
.mtoc[open] summary i{transform:rotate(180deg)}
.mtoc ol{margin:0 0 12px!important}
.mbar{display:flex;position:fixed;left:0;right:0;top:var(--hdr,0px);z-index:55;align-items:center;gap:10px;background:#fff;border-bottom:1px solid #E2D6BC;padding:11px 16px 13px;font:13.5px/1.4 -apple-system,"PingFang HK",sans-serif;transform:translateY(-120%);visibility:hidden;transition:transform .25s,visibility .25s;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.mbar.show{transform:none;visibility:visible}
.mbar .lb{flex:0 0 auto;font-weight:800;color:#9A7B2E;letter-spacing:.1em}
.mbar .cur{flex:1 1 auto;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#1A1A1A}
.mbar .ar{flex:0 0 auto;color:#9A7B2E;transition:transform .2s}
.mbar .mprog{position:absolute;left:0;right:0;bottom:0;height:3px;background:#EBE3D2}.mbar .mprog span{display:block;height:100%;width:0;background:#C8A24A}
body.toc-open .drawer-bg{display:block;position:fixed;inset:0;background:rgba(0,0,0,.35);z-index:60}
body.toc-open .drawer{display:block;position:fixed;left:0;right:0;top:var(--dd-top,48px);max-height:70vh;overflow:auto;background:#fff;z-index:61;border-radius:0 0 16px 16px;padding:6px 18px 18px;box-shadow:0 12px 24px rgba(0,0,0,.18);font-family:-apple-system,"PingFang HK",sans-serif;animation:aodd .2s ease-out}
@keyframes aodd{from{transform:translateY(-12px);opacity:0}to{transform:none;opacity:1}}
body.toc-open .mbar{z-index:62}body.toc-open .mbar .ar{transform:rotate(180deg)}
.drawer .sb-toc a.on{color:#1A1A1A!important;font-weight:800!important}.drawer .sb-toc a.on i{color:#B03426}}
"""
VS_CSS = """
.vs{border:1px solid #E6DCC8;border-radius:14px;background:#FFFCF5;padding:18px 18px 8px;margin:0 0 18px}
.vs-h{font-weight:800;font-size:16.5px;margin:0 0 4px!important;text-align:center;color:#1A1A1A}
.vs-s{color:#7A7268;font-size:12.5px!important;text-align:center;margin:0 0 14px!important}
.vs-r{display:grid;grid-template-columns:minmax(0,1fr) 30px minmax(0,1.3fr);margin:0 0 10px}
.vs-a,.vs-b{border-radius:10px;padding:10px 13px}
.vs-a{background:#F1ECE2;color:#6b6258}
.vs-b{background:#141414;color:#E9E1CF;border:1px solid #C8A24A;display:flex;gap:12px;align-items:center}
.vs-b img{flex:0 0 92px;width:92px;height:92px;object-fit:cover;border-radius:8px;border:1px solid rgba(200,162,74,.5);margin:0!important}
.vs-b>div{min-width:0}
.vs-c{text-align:center;margin:6px 0 10px!important}
.vs-cta{display:inline-block;background:#C8A24A;color:#111!important;font-weight:800;font-size:14px;padding:11px 22px;border-radius:4px;text-decoration:none!important;letter-spacing:.04em}
.vs-cta:hover{background:#D9B65E}
.vs-c .vs-cta{margin:4px 5px}
.vs-cta2{background:#141414;color:#C8A24A!important;border:1px solid #C8A24A}
.vs-cta2:hover{background:#000}
.vs small{display:block;font-size:10.5px;letter-spacing:.14em;font-weight:700;margin:0 0 3px}
.vs-a small{color:#9a9083}.vs-b small{display:table;background:#C8A24A;color:#111;border-radius:20px;padding:3px 9px;letter-spacing:.04em;font-weight:800;margin:0 0 6px}
.vs-a b{color:#3a352f;font-size:14px}.vs-b b{color:#fff;font-size:14.5px}
.vs-b em{display:inline-block;font-style:normal;font-size:11px;font-weight:700;background:#C8A24A;color:#111;border-radius:20px;padding:1px 8px;margin-left:6px;vertical-align:2px;white-space:nowrap}
.vs-r p{margin:4px 0 0!important;font-size:13px!important;line-height:1.55}
.vs-ar{display:flex;align-items:center;justify-content:center;color:#C8A24A;font-size:24px;font-weight:700}
.cm-list .go{display:block;margin:6px 0 0;padding:0;border:0;background:none;color:#9A7B2E;font:700 13px/1.4 -apple-system,"PingFang HK",sans-serif;cursor:pointer;text-align:left;text-decoration:underline;text-underline-offset:3px}
.cm-list .go:hover{color:#C8A24A}
.vs-k{text-align:center;color:#9A7B2E;font-size:12px!important;font-weight:700;letter-spacing:.18em;margin:0 0 2px!important}
@media(max-width:640px){
.vs{padding:16px 12px 8px}
.vs-h{font-size:16px}
.vs-s{font-size:12px!important;margin:0 0 12px!important}
.vs-r{grid-template-columns:1fr;background:#141414;border:1px solid #C8A24A;border-radius:12px;margin:0 0 12px}
.vs-ar{display:none}
.vs-a{background:#26221E;border-radius:11px 11px 0 0;padding:9px 12px 12px;line-height:1.5}
.vs-a small{display:inline;margin:0 6px 0 0;font-size:10.5px;color:#9a9083;letter-spacing:.08em}
.vs-a b{color:#D8CFBD;font-size:12.5px;font-weight:600}
.vs-a p{display:block;margin:1px 0 0!important;font-size:12px!important;color:#9a9083}
.vs-b{border:0;border-top:1px dashed rgba(200,162,74,.55);border-radius:0 0 11px 11px;padding:18px 12px 12px;gap:12px;align-items:flex-start;position:relative}
.vs-b:before{content:"▼ Kitchen AO 升級版";position:absolute;top:-10px;left:12px;background:#C8A24A;color:#111;font:800 10.5px/1 -apple-system,"PingFang HK",sans-serif;letter-spacing:.04em;padding:4px 9px;border-radius:20px}
.vs-b img{flex:0 0 72px;width:72px;height:72px}
.vs-b small{display:none}
.vs-b b{display:block;font-size:14.5px;line-height:1.4}
.vs-b em{margin:5px 0 0;vertical-align:0}
.vs-b p{font-size:12.5px!important;color:#CFC6B5;margin:5px 0 0!important}
.vs-c{margin:4px 0 6px!important}
.vs-c .vs-cta{display:block;margin:8px 0 0;padding:12px 14px;font-size:14px;text-align:center}
}
"""
CSS = CSS + SB_CSS + VS_CSS

LASER = ('<div class="lz"><img src="https://aoaodelivery.com/wp-content/uploads/2025/04/IMG_4266-e1788770926121.jpg" alt="雷射包：迷你漢堡刻上 Happy Birthday" loading="lazy">'
         '<div><small>KITCHEN AO｜雷射包</small><b>把小朋友的名字刻在漢堡上</b>'
         '<p>迷你芝士手打漢堡大小剛好一手拿，麵包面可用雷射刻上名字、「Merry Christmas」或簡單圖案，小朋友一眼就認得自己那一個，亦成為派對合照焦點。</p>'
         '<p class="lz-m">迷你芝士手打漢堡｜<b>$228／8 個起</b>（另加刻字費）</p>'
         f'<a class="lz-a" href="{P}a0700-handmade-mini-cheeseburger/">查看迷你芝士手打漢堡</a><a class="lz-b" href="https://aoaodelivery.com/blog/laser-printed-food-party/">了解雷射包及刻字做法</a></div></div>')

def tabs4(ao_html, hk_html, cm_html):
    _TABN[0] += 1; k = _TABN[0]
    panes = [('常見款式', cm_html), ('到會精選', AOHEAD + vs_merge(ao_html)), ('揀選小貼士', DES_TIPS), ('編輯單點推介', hk_html)]
    btn = ''.join(f'<button type="button" role="tab" class="tabb{" on" if i == 0 else ""}" data-t="{i}">{l}</button>' for i, (l, x) in enumerate(panes))
    pn = ''.join(f'<div class="tp{" on" if i == 0 else ""}" role="tabpanel" data-t="{i}">{x}</div>' for i, (l, x) in enumerate(panes))
    return f'<div class="tabs" id="tabs{k}"><div class="tbs" role="tablist">{btn}</div>{pn}</div>'
DES_TIPS = """<h3 class="ao-h3">聖誕甜品小食：薑餅人、泡芙及芝士撻</h3>
<p>吃過豐盛大餐，甜品未必要再來一大塊蛋糕。把香料曲奇、果香泡芙及濃香芝士撻放在一起，口感各有不同，客人也可以隨心揀選。每人先預一小份，再按食量補充，還可留幾件給玩遊戲玩到忘記吃東西的朋友。</p>
<h3 class="ao-h3">聖誕曲奇及薑餅屋</h3>
<p>除了薑餅人，聖誕曲奇亦是派對常見甜品，例如以糖霜畫上雪花、聖誕樹及襪子圖案的牛油曲奇，以及撒上糖粉的雪球曲奇。薑餅屋則適合作為派對桌上的裝飾焦點，亦可安排小朋友一起裝飾，成為派對活動之一。</p>
<h3 class="ao-h3">聖誕 Cupcake：一人一件的可愛造型蛋糕</h3>
<p>聖誕 Cupcake 特別適合人數較多的派對，除了方便一人一件，還可以雪人、聖誕樹及雪花等造型增添節日氣氛。</p>
<h3 class="ao-h3">聖誕朱古力及 Brownie：可以帶走的甜蜜心意</h3>
<p>聖誕朱古力、迷你 Brownie 及節日朱古力禮盒，既適合作為飯後甜品，也可以分裝成送給賓客的小禮物。當派對接近尾聲，來一小塊濃郁布朗尼，再配一杯熱茶或咖啡，份量不多，卻足以滿足朱古力控的味蕾。想讓甜品兼作伴手禮，不妨選擇獨立包裝或方便分裝的朱古力，讓朋友離開時也能把節日的甜蜜一併帶走。</p>
<h3 class="ao-h3">聖誕馬卡龍：一人一小件</h3>
<p>馬卡龍是兼具精緻賣相與方便分享特色的聖誕甜品，尤其是紅、綠、白色的馬卡龍，最容易配搭出聖誕甜品桌的節日色彩。一顆顆小巧的法式甜點就像可以吃的聖誕樹掛飾，薄脆的杏仁蛋白餅外殼配上柔滑夾心，細細一件也能吃出不同層次。</p>
<p>想為派對準備更有心思的馬卡龍，也可以加入個人化文字或圖案。我們提供雷射刻名食品，將指定字樣刻在馬卡龍上，讓精緻小點變成專屬於這場聖誕派對的甜蜜紀念。延伸閱讀：<a href="https://aoaodelivery.com/blog/laser-printed-food-party/">雷射刻名派對美食</a>。</p>"""

page = f'''<!doctype html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>聖誕小食推介 2026｜香港人聖誕餐點準備？派對食物及甜品｜Kitchen AO</title>
<meta name="description" content="香港人聖誕餐點準備？2026 聖誕小食推介：由暖場小食、沙律冷盤、主菜、飯麵到聖誕蛋糕及甜品，附全港人氣聖誕外賣推介、份量配搭公式及常見問題。">
<meta property="og:type" content="article"><meta property="og:title" content="聖誕小食推介 2026｜香港人聖誕餐點準備？派對食物及甜品"><meta property="og:image" content="https://aoaodelivery.com/wp-content/uploads/2026/12/b2-og-share-christmas-food-1200x630-1.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
{KVFONT}<style>{CSS}</style><script type="application/ld+json">{ld}</script><script type="application/ld+json">{ld2}</script></head><body>
<div class="mk"><b>Mock-up v5（2026-12-03）</b>｜整合 B2 補充內容：新增傳統食物、節日氣氛、編輯推介、親子小食、Cupcake／朱古力／馬卡龍；編輯推介相片暫時直接引用商戶網站，正式上線前需取得授權或改用自家相片</div>
<div class="page">
<div class="crumb"><a href="https://aoaodelivery.com/">首頁</a> / <a href="https://aoaodelivery.com/blog/category/catering-tips/">香港到會資訊</a> / 聖誕派對食物指南</div>
<h1 class="ttl">香港人聖誕餐點準備？2026 聖誕小食及派對食物推介：由暖場小食到聖誕甜品</h1>
<p class="meta meta-m">文：<a href="https://aoaodelivery.com/blog/author/ao-editor-amy/">Kitchen AO 小編 Amy</a>｜2026-12-03 更新｜約 12 分鐘</p>
<div class="lay"><main class="ao-article">
{KV}
<p><strong>聖誕節吃什麼？</strong>經典聖誕食物包括烤火雞、蜜汁火腿、薑餅人及聖誕蛋糕，而香港人的聖誕派對餐單還少不了雞翼、沙律、炒飯及各式分享小食。從西方傳統美食到小時候聖誕聯歡會的熟悉味道，不同飲食文化交織出香港獨有的聖誕餐桌風景。</p>
<p>臨近年尾，籌備聖誕聚會最花心思的，往往是敲定菜單。既要照顧不同朋友及同事的口味，又要兼顧拍照效果及保溫質素，一桌豐富得體的<strong>聖誕派對食物</strong>，正是聚會成功的關鍵。今個聖誕想邀請朋友到家大吃一頓，卻不想在廚房忙足一天？以下由香港到會品牌 Kitchen AO（提供 5 至 100 人聖誕到會套餐，全港送貨，2025 年聖誕套餐售出超過 600 套）小編整理，由經典傳統美食、聖誕小食推介、香港可訂購的人氣聖誕食物，到 Kitchen AO 的<a href="{LPU}">聖誕到會套餐</a>及單品，一次看清。</p>
<p>簡單來說，聖誕派對菜單可按「小食、沙律、主菜、主食、甜品」五類配搭。人數愈多款數愈多，各人數配搭可參考下文的<a href="#portion">份量配搭公式</a>。</p>
<details class="mtoc" id="mtoc"><summary><span>本篇目錄</span><em>共 {len(TOC)} 節</em><i>▾</i></summary><ol class="sb-toc">{tocg}</ol></details>
<div class="ans"><h2 class="ans-h">2026 全港人氣聖誕外賣推介（編輯之選）</h2><ol>
<li><a href="{P}5-6pax-christmas-set-treasure-box-beef/"><b>Kitchen AO 聖誕寶藏箱</b></a>：寶箱煙燻慢煮美國牛翼板肉，5 至 40 人，HK$1,928 起，全港限量 100 個</li>
<li><a href="{P}5-6pax-christmas-set-golden-roast-chicken/"><b>Kitchen AO 聖誕金雞獻禮</b></a>：燒南乳香慢煮原隻黃油雞，5 至 40 人，HK$1,688 起</li>
<li><a href="{P}48-54pax-christmas-set-twin-treasures-chicken-beef/"><b>Kitchen AO 聖誕開箱雙寶</b></a>：黃油雞與煙燻牛肉兩大主菜同場，48 至 100 人，HK$12,418 起</li>
<li><a href="{TREE_P}"><b>聖誕樹芝士火腿拼盤</b></a>：三款火腿配迷你水牛芝士砌成立體聖誕樹，所有聖誕套餐均可加配，HK$1,188 起</li>
<li><b>2026 XMAS SPECIAL 聖誕新菜</b>：雙重龍蝦三重芝士煲仔鍋飯、聖誕馴鹿脆脆開心果朱古力撻等八款新菜，可配任何聖誕套餐</li></ol>
<p class="ans-n">Kitchen AO 2025 年聖誕套餐售出超過 600 套，多位明星及美食 KOL 亦曾選用（<a href="{LPU}#kol">睇 KOL 實測 Reels</a>）。聖誕套餐於 12 月 12 日至 27 日供應及全港送貨。</p></div>
{h2(1, 'tradition', '聖誕節傳統食物有哪些？認識經典聖誕美食文化')}
<p>聖誕節傳統食物的代表包括火雞、蜜汁火腿、薑餅人、樹幹蛋糕及意大利聖誕麵包（Panettone）。這些美食有些源自昔日的節慶習俗，有些則承載着不同國家的飲食文化。</p>
<p>不過，聖誕餐桌最迷人的地方，不只是一道道精心準備的佳餚，而是大家圍坐一起，你一件、我一件地分享美食的熱鬧氣氛。</p>
<div class="tabs"><div class="tbs" role="tablist"><button type="button" role="tab" class="tabb on" data-t="0">火雞及火腿</button><button type="button" role="tab" class="tabb" data-t="1">薑餅人</button></div><div class="tp on" role="tabpanel" data-t="0"><h3 class="ao-h3">為甚麼聖誕節要吃火雞及火腿？</h3><figure class="diyf"><img src="https://aoaodelivery.com/wp-content/uploads/2026/12/b2-tradition-christmas-ham-table.jpg" alt="聖誕餐桌：蜜汁火腿配各式節日菜式" loading="lazy" width="1200" height="800"></figure>
<p>火雞之所以成為聖誕美食的代表，除了源於英國的節慶飲食傳統，其豐盛的份量亦十分適合一家大小分享。原產於美洲的火雞在 16 世紀傳入英國，後來逐漸成為當地聖誕大餐的經典菜式，亦成為「團圓、慷慨與分享」的節日象徵；蜜汁火腿（Ham）則源於歐洲古老習俗，寓意來年豐收吉祥。</p>
<p>原隻聖誕火雞烤得皮色金黃，再配上一點酸甜的金巴利醬，濃郁肉香與果酸互相襯托。當火雞端上餐桌，由主人家切開分給賓客，這份分享的儀式感也是聖誕節令人期待的地方。</p></div>
<div class="tp" role="tabpanel" data-t="1"><h3 class="ao-h3">薑餅人：源自英女王款客小食</h3><figure class="diyf"><img src="https://aoaodelivery.com/wp-content/uploads/2026/12/b2-tradition-gingerbread-cookies.jpg" alt="糖霜彩繪薑餅人曲奇" loading="lazy" width="1200" height="800"></figure>
<p>薑餅人成為聖誕傳統小食，與歐洲節慶烘焗香料曲奇的習俗有關，其可愛造型及暖暖香氣亦為聖誕增添童話色彩。傳統薑餅人通常以薑粉配搭肉桂、豆蔻或丁香等香料製成，帶着微微辛香及甜味，格外有冬日氣息。</p>
<p>薑餅（Gingerbread）在中世紀歐洲已經出現，當時香料價格昂貴，加入香料的糕餅多在節慶或市集才會出售。相傳十六世紀英國伊利沙伯一世曾命宮廷廚師把薑餅造成賓客的模樣送給來訪者，人形薑餅由此廣為流傳。到了十九世紀，格林兄弟的童話《糖果屋》（Hansel and Gretel）令以糖果裝飾的薑餅屋在德國大受歡迎，其後隨移民傳到歐美各地。時至今日，圓圓的腦袋、短短的手腳，加上糖霜畫成的笑臉，依然是聖誕餐桌上最討人歡心的小角色。</p></div></div>
{h2(2, 'style', '花點心思搭配，派對食物添節日氣氛')}
<p>想讓聖誕派對食物更有節日氣氛，可以從<strong>節日造型、食物色彩及餐桌焦點</strong>三方面入手。即使不打算大肆布置，只要在食物的選擇及賣相上多花一點心思，也能讓平日熟悉的菜式換上聖誕新裝。</p>
<p>日常食物只要換個造型，也能成為創意聖誕美食。例如將芝士火腿拼盤砌成<a href="{TREE_P}">立體聖誕樹</a>，或者為開心果撻加上一對可愛鹿角，不用額外布置，食物本身已經是派對上的打卡焦點。</p>
<p class="ao-tcap">聖誕餐桌配搭概念</p>
<p class="swipe">左右滑動查看更多 ›</p><div class="stc"><div class="stc-i c1"><div class="stc-tx"><div class="stc-hd"><b><span>🎄</span>節日造型</b><p>只需一兩款應節造型小點，整張餐桌已滿載聖誕氣氛。</p></div><small>食物推介</small><p class="rec">聖誕樹芝士火腿拼盤、薑餅人、聖誕樹蛋糕</p></div><a class="stc-ph" href="{TREE_P}"><img src="https://aoaodelivery.com/wp-content/uploads/2026/11/IMG_3545-600x600.jpg" alt="聖誕樹芝士火腿拼盤：三款火腿、迷你水牛芝士及橄欖砌成立體聖誕樹" loading="lazy"></a><a class="stc-cta" href="{TREE_P}">查看聖誕樹芝士火腿拼盤 ›</a></div><div class="stc-i c2"><div class="stc-tx"><div class="stc-hd"><b><span>🎨</span>色彩豐富</b><p>紅、綠、金三色交織成桌，未起筷已感受到節日的豐盛。</p></div><small>食物推介</small><p class="rec">紅寶神石榴煙火雞胸蜜桃沙律、紅寶神石榴大蝦柚肉沙律、金黃色酥皮小食</p></div><a class="stc-ph" href="{LPU}#ao-dish-details"><img src="https://aoaodelivery.com/wp-content/uploads/2026/11/20_26xmas-prawn-salad-600x600.jpg" alt="紅寶神石榴大蝦柚肉沙律：紅綠配色的聖誕沙律" loading="lazy"></a><a class="stc-cta" href="{LPU}#ao-dish-details">查看紅寶神石榴沙律系列 ›</a></div><div class="stc-i c3"><div class="stc-tx"><div class="stc-hd"><b><span>🍗</span>餐桌焦點</b><p>預留一道原隻上桌的主菜，切開分享的一刻最有派對感。</p></div><small>食物推介</small><p class="rec">聖誕火雞、原隻黃油雞、烤乳豬、煙燻牛肉</p></div><a class="stc-ph" href="{SERU['chicken']}"><img src="https://aoaodelivery.com/wp-content/uploads/2026/11/20_26xmas-chicken-2-768x768.jpg" alt="燒南乳香慢煮原隻黃油雞：聖誕餐桌焦點主菜" loading="lazy"></a><a class="stc-cta" href="{SERU['chicken']}">查看聖誕金雞獻禮 ›</a></div></div>

{h2(3, 'snacks', '聖誕小食推介：派對暖場的開胃手指食物')}
<p>聖誕餐有哪些小食？方便拿取的一口<strong>聖誕小食</strong>，最適合在正式開餐前招待陸續到達的朋友。一人拿一件，邊吃邊聊，不知不覺間便炒熱了派對氣氛。籌備聖誕派對食物時，聖誕派對小食的定位在於「暖場」與「方便」，賓客剛到場時忙於寒暄，不沾手的款式最受歡迎。以下聖誕派對小食推介分為常見款式、到會精選及編輯單點推介三部分，可按分頁切換。</p>
{tabs(AO_SNK, hk(HK_SNK), common(SNK))}
{h2(4, 'salad', '聖誕沙律、冷盤及拼盤：清新開胃，提升餐桌儀式感')}
<p>在大魚大肉之間，清爽的沙律及視覺吸睛的冷盤，是平衡味蕾及提升餐桌顏值的關鍵。色彩繽紛的聖誕拼盤及沙律，不但能為接下來的豐盛主菜打開胃口，更能以紅、綠、金黃的食材配搭，為餐桌添上自然的節日色彩。想加一道派對焦點冷盤，可看看 Kitchen AO 的<a href="{TREE_P}">聖誕樹芝士火腿拼盤</a>，所有聖誕套餐均可加配，更多款式見<a href="{ADDON}">聖誕神秘單品</a>。</p>
{tabs(aocta('吃得到的聖誕色彩', '紅綠交織的聖誕沙律', '紅寶神石榴配煙火雞胸蜜桃或大蝦柚肉，探索紅綠交織的聖誕沙律。', '發掘紅寶神石榴沙律系列', 'https://aoaodelivery.com/catering/christmas/', IB + '20_26xmas-prawn-salad-600x600.jpg') + AO_SAL, hk(HK_SAL), common(SAL))}
{h2(5, 'mains', '豐盛聖誕主菜：火雞、火腿及港式燒味')}
<p>當賓客到齊，香氣四溢的聖誕主菜便是整張餐桌的焦點。除了傳統聖誕火雞，帶有港式風味的原隻燒雞、濃郁煙燻牛肉及香脆烤肉，同樣能為聚餐帶來滿滿的儀式感。火雞及火腿背後的故事，可參考上文<a href="#tradition">聖誕節傳統食物</a>。Kitchen AO 今年三大聖誕主菜系列，分別是以寶箱盛載的<a href="{SERU['beef']}">聖誕寶藏箱</a>、原隻黃油雞的<a href="{SERU['chicken']}">聖誕金雞獻禮</a>，以及兩大主菜同場的<a href="{SERU['twin']}">聖誕開箱雙寶</a>，可按人數選擇。</p>
{tabs(aocta('打開聖誕美食寶箱', '聖誕金雞及牛肉寶藏箱', '南乳黃油雞遇上玫瑰金巴利汁，煙燻牛肉藏在寶箱裏，發掘聖誕開箱主菜。', '探索聖誕金雞及牛肉寶藏箱', 'https://aoaodelivery.com/catering/christmas/#beef', IB + '20_26xmas-chicken-2-768x768.jpg') + AO_MAIN, hk(HK_MAIN), common(MAIN))}
{h2(6, 'pasta', '聖誕意粉及飯：飽肚又惹味的美食分享')}
<p>一頓豐盛的聖誕美食，當然少不了熱騰騰的飯麵。由粒粒分明的海鮮炒飯，到掛滿濃郁醬汁的芝士意粉，既能配搭肉食主菜，亦有各自令人回味的特色；一款味道濃郁、耐放保溫的主食，亦可確保每位賓客都吃得飽足。</p>
{tabs(aocta('不只是配角的飯麵', '多國風味聖誕主食', '龍蝦煲仔鍋飯碰上韓式玫瑰醬海蝦意大利飯，看看如何讓飯麵也成為聖誕主角。', '探索多國風味聖誕主食', 'https://aoaodelivery.com/catering/christmas/', IB + '20_26xmas-bowl-jai-600x600.jpg') + AO_PAS, hk(HK_PAS), common(PAS))}
{h2(7, 'kids', '聖誕親子小食：好拿、好吃、吃得飽')}
<p>如果問小朋友適合食哪些聖誕簡單小食，軟身三文治、迷你漢堡、肉醬意粉，配上切成合適大小的熟蔬菜及水果，都是不錯的選擇。為小朋友準備聖誕小食時，要留意食物有否含致敏原，體積要細小，並避免牙籤及難咬的食物。</p>
{tabs(LASER + aocta('小手也能享受的大餐', '派對大快樂兒童餐', '5 人起訂，每位 HK$120：由 15 款歡樂小食任揀 7 款，再配 1 款特色甜品。蜜蜜燒雞翼配脆薯角、甜甜鮮茄醬焗小肉丸、芝士腸等，都是小朋友派對至愛。', '查看派對大快樂兒童餐', 'https://aoaodelivery.com/product/party-big-happy-kids-meal-select-the-number-of-people-5-people-or-more/', 'https://aoaodelivery.com/wp-content/uploads/2023/10/202308-KIDS-thumbnail_%E5%B7%A5%E4%BD%9C%E5%8D%80%E5%9F%9F-1.jpg'), hk(HK_KID), '')}
{h2(8, 'dessert', '聖誕甜品、蛋糕及薑餅人：延續遊戲後的派對氣氛')}
<p>適合聖誕派對的甜品包括聖誕蛋糕、薑餅人、泡芙、芝士撻、Cupcake、朱古力及馬卡龍。派對尾聲，熄燈端出點起蠟燭的蛋糕，是節日氣氛最濃的一刻；除了一個用來打卡及分享的聖誕蛋糕，還可以多準備幾款一口大小的甜點，讓大家玩過遊戲、交換禮物後，仍有胃口多試幾款。</p>
<h3 class="ao-h3">聖誕蛋糕怎樣選？意大利聖誕麵包 vs 鮮忌廉蛋糕</h3>
<p>喜歡傳統歐陸風味，可選意大利聖誕麵包 Panettone；偏好清新果香，可選鮮忌廉蛋糕；想為派對添上節日氣氛，聖誕樹造型蛋糕則是不錯的選擇。Panettone 源自意大利米蘭，雖然中文常稱之為意大利聖誕蛋糕，但其實是一種經發酵製成的甜麵包：高高圓圓的外形像戴了一頂帽子，切開可見細緻的麵包纖維，常伴葡萄乾及糖漬果皮，與香港人熟悉的鮮忌廉海綿蛋糕截然不同。</p>
<p class="ao-tcap">Panettone 與聖誕忌廉蛋糕比較</p><div class="cmpf"><figure><img src="https://images.unsplash.com/photo-1762304887659-7d4127c1e2e6?w=600&h=450&fit=crop&crop=entropy&q=75&auto=format" alt="意大利聖誕蛋糕 Panettone" loading="lazy" width="600" height="450"><figcaption><b>意大利聖誕蛋糕（Panettone）</b></figcaption></figure><figure><img src="https://images.unsplash.com/photo-1766585449820-01a8fa6f1473?w=600&h=450&fit=crop&crop=entropy&q=75&auto=format" alt="聖誕忌廉蛋糕" loading="lazy" width="600" height="450"><figcaption><b>聖誕忌廉蛋糕</b></figcaption></figure></div>
<p class="swh">左右滑動查看更多 ›</p><table class="ao-rtable slide"><thead><tr><th></th><th>意大利聖誕蛋糕（Panettone）</th><th>聖誕忌廉蛋糕</th></tr></thead><tbody>
<tr><td class="rh">特點</td><td data-label="Panettone">傳統發酵糕點，內有酒浸提子乾及糖漬橙皮，組織鬆軟如麵包</td><td data-label="聖誕忌廉蛋糕">海綿蛋糕夾草莓或鮮果，外層是輕盈的鮮忌廉</td></tr>
<tr><td class="rh">保存</td><td data-label="Panettone">較耐存放，常溫食用</td><td data-label="聖誕忌廉蛋糕">需冷藏，宜當日食用</td></tr>
<tr><td class="rh">配搭</td><td data-label="Panettone">咖啡、紅茶或微甜氣泡酒（Moscato）</td><td data-label="聖誕忌廉蛋糕">適合任何飲品</td></tr>
<tr><td class="rh">適合</td><td data-label="Panettone">偏好歐式傳統風味的賓客</td><td data-label="聖誕忌廉蛋糕">小朋友及年輕賓客</td></tr></tbody></table>
{tabs4(aocta('節日造型不只得蛋糕', '聖誕限定造型甜品', '大蛋糕之外，聖誕馴鹿脆脆開心果朱古力撻同樣有節日造型，一人一件，不用忙着切餅。', '看看聖誕限定造型甜品', 'https://aoaodelivery.com/catering/christmas/', IB + '20_26xmas-pistachio-tart-600x600.jpg') + AO_DES, hk(HK_CAKE, '聖誕蛋糕') + hk(HK_SWEET, '薑餅人、泡芙及芝士撻') + hk(HK_CUP, '聖誕 Cupcake') + hk(HK_CHOC, '聖誕朱古力及 Brownie') + hk(HK_MAC, '聖誕馬卡龍'), common(CAKE, '常見聖誕蛋糕') + common(DES, '常見應節甜品'))}
{h2(9, 'diy', '聖誕小食 DIY：3 款簡易派對小食做法')}
<p>想在到會套餐以外親手加一兩款小食？以下 3 款步驟簡單，毋須專業廚具，適合派對前一晚或當日準備，可按分頁切換。</p>
<div class="tabs"><div class="tbs" role="tablist"><button type="button" role="tab" class="tabb on" data-t="0">番茄芝士聖誕花環</button><button type="button" role="tab" class="tabb" data-t="1">酥皮聖誕樹芝士條</button><button type="button" role="tab" class="tabb" data-t="2">薑餅人曲奇</button></div><div class="tp on" role="tabpanel" data-t="0"><h3 class="ao-h3">1. 番茄芝士聖誕花環（約 15 分鐘）</h3><figure class="diyf"><img src="https://images.unsplash.com/photo-1735047195618-1fd5be2889a6?w=800&h=600&fit=crop&crop=entropy&q=75&auto=format" alt="番茄芝士聖誕花環：沙律菜排成花環配車厘茄" loading="lazy" width="800" height="600"></figure>
<p><strong>材料：</strong>車厘茄 1 盒、迷你水牛芝士球 1 盒、羅勒葉 1 束、橄欖油及黑醋適量</p>
<ol><li>把羅勒葉在大圓碟上排成一圈，作為花環底。</li><li>車厘茄及芝士球相間排在羅勒葉上。</li><li>上桌前淋上橄欖油及黑醋，撒少許鹽及黑椒。</li></ol></div>
<div class="tp" role="tabpanel" data-t="1"><h3 class="ao-h3">2. 酥皮聖誕樹芝士條（約 30 分鐘）</h3><figure class="diyf"><img src="https://images.unsplash.com/photo-1701536714961-8b39c22d4bd8?w=800&h=600&fit=crop&crop=entropy&q=75&auto=format" alt="酥皮聖誕樹芝士條：酥皮扭成聖誕樹形狀" loading="lazy" width="800" height="600"></figure>
<p><strong>材料：</strong>急凍酥皮 2 塊、青醬 3 湯匙、巴馬臣芝士碎 50 克、蛋黃 1 隻</p>
<ol><li>酥皮解凍後，一塊掃上青醬及撒上芝士碎，再蓋上另一塊。</li><li>切成三角形聖誕樹，中間切出橫條，扭成樹枝形狀。</li><li>掃上蛋黃漿，以 200°C 焗約 15 分鐘至金黃。</li></ol></div>
<div class="tp" role="tabpanel" data-t="2"><h3 class="ao-h3">3. 簡易薑餅人曲奇（約 1 小時，另需冷藏 1 小時）</h3><figure class="diyf"><img src="https://images.unsplash.com/photo-1698672463670-77197d241e86?w=800&h=600&fit=crop&crop=entropy&q=75&auto=format" alt="簡易薑餅人曲奇" loading="lazy" width="800" height="600"></figure>
<p><strong>材料：</strong>中筋麵粉 250 克、無鹽牛油 80 克、黑糖 70 克、蜜糖 70 克、雞蛋 1 隻、薑粉 2 茶匙、肉桂粉 1 茶匙、梳打粉半茶匙</p>
<ol><li>牛油、黑糖及蜜糖隔水加熱至溶化，稍涼後加入雞蛋拌勻。</li><li>加入已篩勻的麵粉、香料及梳打粉，搓成麵糰，冷藏 1 小時。</li><li>擀成約 5 毫米厚，用模具壓出薑餅人，以 175°C 焗 8 至 10 分鐘。</li><li>放涼後以糖霜畫上表情及鈕扣。</li></ol></div></div>
<p>如派對人數較多、時間有限，可把 DIY 留給一兩款小食，主菜及其餘食物交給到會套餐，主人家亦可專心招呼賓客。</p>
{h2(10, 'portion', '按聚會形式配搭餐單及份量')}
<p>聖誕派對食物一般可分為小食、前菜沙律、主菜、飯麵及甜品五大類，再按聚會人數、用餐時間及活動安排調整菜式與份量。如果派對以玩遊戲為主，方便拿取的一口小食及甜品可以佔較多比重；如果是一頓正式的聖誕晚餐，則應兼顧豐盛主菜及飽肚飯麵。</p>
<div class="tabs"><div class="tbs" role="tablist"><button type="button" role="tab" class="tabb on" data-t="0">按派對需求</button><button type="button" role="tab" class="tabb" data-t="1">按人數份量</button></div><div class="tp on" role="tabpanel" data-t="0"><p class="ao-tcap">按派對需求配搭餐單</p><div class="needs"><div class="nd"><b class="ndh"><span class="nd-e">🎄</span>想有節日氣氛</b><p>一款聖誕造型食品＋特色主菜＋其他小食</p></div><div class="nd"><b class="ndh"><span class="nd-e">🎲</span>想邊玩邊食</b><p>方便拿取的小食＋冷盤＋一口甜品</p></div><div class="nd"><b class="ndh"><span class="nd-e">🍽️</span>想大家吃飽</b><p>分享主菜＋飯麵＋沙律＋甜品</p></div><div class="nd"><b class="ndh"><span class="nd-e">🧺</span>朋友已自備食物</b><p>按尚欠缺的菜式類別單點補充</p></div><div class="nd"><b class="ndh"><span class="nd-e">🧒</span>聖誕親子聚會</b><p>口味溫和的小食＋飽肚主食</p></div><div class="nd"><b class="ndh"><span class="nd-e">🥂</span>聖誕節二人餐</b><p>精簡菜式數量，着重配搭及節日感</p></div></div></div>
<div class="tp" role="tabpanel" data-t="1"><p>決定好配搭方向後，可參考以下按人數的份量配搭公式估算：</p>
<p class="swh">左右滑動查看更多 ›</p><table class="ao-rtable slide"><thead><tr><th>人數</th><th>小食</th><th>沙律／冷盤</th><th>主菜</th><th>意粉／飯</th><th>甜品</th><th>參考套餐</th></tr></thead><tbody>
{row('5 至 6 人', '2 至 3 款', '1 款', '1 款', '1 款', '1 款', '5-6 人聖誕套餐', P + '5-6pax-christmas-set-golden-roast-chicken/')}
{row('8 至 10 人', '3 至 4 款', '1 款', '1 款', '1 款', '1 款', '8-10 人聖誕套餐', P + '8-10pax-christmas-set-golden-roast-chicken/')}
{row('18 至 22 人', '5 至 6 款', '2 款', '2 款（一款牛或豬，一款雞或海鮮）', '2 款', '蛋糕及數款一口甜品', '18-22 人聖誕套餐', P + '18-22pax-christmas-set-treasure-box-beef/')}
{row('30 人以上', '6 款以上', '2 至 3 款', '2 至 3 款', '2 至 3 款', '3 款以上', '大型聖誕派對套餐', SERU['twin'])}
</tbody></table></div></div>
<p>想省去採購、備料及烹調的工夫？Kitchen AO 的<a href="{LPU}">聖誕派對到會</a>套餐已配搭好原隻燒肉、海鮮、冷盤及聖誕小食，直送上門，亦可瀏覽<a href="{XCAT}">全部聖誕派對到會套餐</a>按人數揀選。公司聖誕聚會可參考<a href="https://aoaodelivery.com/corporate-catering-hk/">公司聖誕派對到會</a>。</p>
<div class="xcta xbg">{SNOW.format(s="left:22px;top:20px;width:26px")}{SNOW.format(s="right:28px;bottom:22px;width:18px")}<small>CHRISTMAS CATERING 2026</small><b>聖誕派對菜單，交給 Kitchen AO</b><span>已按人數配搭好的聖誕到會套餐，直送上門</span><a href="{XCAT}">瀏覽聖誕到會套餐</a></div>
{h2(11, 'budget', '聖誕派對食物預算及送貨小貼士')}
<p>聖誕派對食物的預算，主要視乎形式而定：市面連鎖快餐的聖誕套餐一般約每位 HK$70 至 200；到會派對套餐包括原隻主菜、沙律、飯麵及甜品，每位預算較高，但毋須自行採購及烹調。以 Kitchen AO 2026 聖誕套餐為例，原價約每位 HK$226 至 386，人數愈多每位愈低，各人數價錢可參考<a href="{LPU}">聖誕到會套餐</a>。</p>
<ul><li><strong>冷熱分開：</strong>先上冷盤、沙律及一口小食，熱食開餐前才打開；炸物宜用透氣容器，燉煮及焗飯類保溫度較高。</li>
<li><strong>提早預訂：</strong>平安夜及聖誕節是全年送貨高峰，熱門時段較快額滿，並預留至少 30 分鐘緩衝時間。</li>
<li><strong>送貨資料：</strong>落單時寫清楚收貨人、電話及大廈資料，詳情可參考<a href="https://aoaodelivery.com/delivery/">送貨需知</a>。</li></ul>
{h2(12, 'venues', '不同場地的聖誕派對食物安排')}
<p>同一份聖誕派對食物，放在 Party Room、辦公室或學校禮堂，安排可以完全不同。場地有沒有升降機、可否提早入場、有沒有雪櫃及焗爐，都會影響食物款式及擺放方法，訂餐前可按下表逐項確認。</p>
<p class="ao-tcap">不同聖誕派對場地重點一覽</p>
<p class="swh">左右滑動查看更多 ›</p><table class="ao-rtable slide"><thead><tr><th>場地</th><th>最常見問題</th><th>食物建議</th><th>訂餐前要確認</th></tr></thead><tbody>
<tr><td class="rh">Party Room</td><td data-label="最常見問題">按時段租用，入場時間短；多數只有微波爐</td><td data-label="食物建議">以拼盤、冷盤及耐放熱食為主，炸物最後上</td><td data-label="訂餐前要確認">入場時間、送貨可否直送房間、有沒有雪櫃</td></tr>
<tr><td class="rh">辦公室</td><td data-label="最常見問題">大廈收貨規定多，午飯時間有限</td><td data-label="食物建議">一口小食、分格食物，方便同事站立取食</td><td data-label="訂餐前要確認">送貨升降機、收貨登記、會議室枱面</td></tr>
<tr><td class="rh">家中</td><td data-label="最常見問題">枱面有限，同時要準備其他菜式</td><td data-label="食物建議">一款原隻主菜配沙律及甜品，餘下自己加配</td><td data-label="訂餐前要確認">焗爐翻熱、雪櫃位置、碟具數量</td></tr>
<tr><td class="rh">學校、教會及機構</td><td data-label="最常見問題">人數多、年齡層闊，部分場地不可明火</td><td data-label="食物建議">份量清楚的大型套餐，加配兒童及素食選擇</td><td data-label="訂餐前要確認">場地飲食規定、過敏及素食人數、清潔安排</td></tr>
<tr><td class="rh">會所、天台及戶外</td><td data-label="最常見問題">天氣及溫度影響保溫，搬運路線較長</td><td data-label="食物建議">保溫度高的燉煮、焗飯及原隻燒肉</td><td data-label="訂餐前要確認">卸貨位置、手推車、遮擋及照明</td></tr>
<tr><td class="rh">遊艇船河</td><td data-label="最常見問題">要配合開船時間，船上空間細</td><td data-label="食物建議">即食冷盤、手指食物及有蓋容器裝的熱食</td><td data-label="訂餐前要確認">碼頭位置、上船時間、船上有沒有雪櫃</td></tr>
</tbody></table>
<p>公司聖誕聚會可參考<a href="https://aoaodelivery.com/corporate-catering-hk/">公司聖誕派對到會</a>；學校、教會及機構活動如需正式報價及收據，可經<a href="https://aoaodelivery.com/catering-quote-enquiry/">到會報價查詢</a>索取。</p>
{h2(13, 'faq', '常見問題')}{faqh}
{h2(14, 'summary', '編輯總結')}
<p>一桌得體的聖誕派對食物，重點在於冷熱、鹹甜及輕重的平衡：先以一口聖誕小食暖場，再以沙律冷盤提升餐桌顏值，焦點主菜帶起氣氛，意粉或飯確保賓客吃得飽，最後以蛋糕或一口甜品作結。按人數參考份量配搭公式，便可避免食物不足或過剩。</p>
<p><strong>少一點籌備，多一點相聚。</strong>不必為每道菜忙碌一整天，由精緻聖誕派對小食到豐盛主菜，可直接選擇已配搭好的聖誕到會套餐，讓 Kitchen AO 為你的派對準備一桌充滿節日氣氛的美食。</p>{EB}
<p class="ao-tcap">資料來源</p><ol class="src"><li>USDA Food Safety and Inspection Service〈Let's Talk Turkey: A Consumer Guide to Safely Roasting a Turkey〉（火雞份量估算）</li><li><a href="https://www.historytoday.com/archive/feature/rise-turkey" rel="noopener">History Today〈The Rise of the Turkey〉</a>（火雞傳入英國歷史）</li><li><a href="https://merl.reading.ac.uk/blog/2022/12/why-do-we-eat-turkey-at-christmas/" rel="noopener">University of Reading, Museum of English Rural Life〈Why do we eat turkey at Christmas?〉</a></li><li><a href="https://www.pbs.org/food/the-history-kitchen/history-gingerbread/" rel="noopener">PBS〈The History of Gingerbread〉</a>（薑餅人歷史）</li><li>Kitchen AO 單點食物及聖誕套餐產品頁</li></ol>
<p class="src">資料於 2026 年 11 月查閱。市面常見推介相片來自 Unsplash。</p>
<div class="aubox"><img src="https://aoaodelivery.com/wp-content/uploads/2026/04/kitchenAO_logo_square_with-name_%E5%B7%A5%E4%BD%9C%E5%8D%80%E5%9F%9F-1-1-300x300.jpg" alt="Kitchen AO 小編 Amy" width="64" height="64"><div><small>關於作者</small><a href="https://aoaodelivery.com/blog/author/ao-editor-amy/"><b>Kitchen AO 小編 Amy</b></a><p>每日在廚房試食新菜的 Kitchen AO 小編，最愛發掘香港派對新玩法。由生日會、公司活動、節日聚會到船河派對，都會把親身試過覺得好的派對美食、份量及配搭心得，第一時間分享給大家。</p><p class="au-rv">部分資料由 Kitchen AO 廚房團隊提供</p></div></div>
</main>
<aside>
<div class="sb sb-au"><a class="au" href="https://aoaodelivery.com/blog/author/ao-editor-amy/"><img src="https://aoaodelivery.com/wp-content/uploads/2026/04/kitchenAO_logo_square_with-name_%E5%B7%A5%E4%BD%9C%E5%8D%80%E5%9F%9F-1-1-300x300.jpg" alt="Kitchen AO 小編 Amy" width="52" height="52"><span><small>作者</small><b>Kitchen AO 小編 Amy</b></span></a><p class="au-bio">每日在廚房試食新菜的 Kitchen AO 小編，最愛發掘香港派對新玩法，把試過覺得好的派對美食和配搭心得，第一時間分享給大家。</p><p class="au-rv">部分資料由 Kitchen AO 廚房團隊提供</p><div class="sb-meta"><div><b>更新</b><span>2026-12-03</span></div><div><b>閱讀</b><span>約 12 分鐘</span></div></div></div>
<div class="sb sbx">{SB_SETS}</div>
<div class="sb sb-b2b">{SB_B2B}</div>
<div class="stick">
<div class="sb stoc"><p class="sb-h">本篇目錄</p><div class="prog"><span id="pbar"></span></div><ol class="sb-toc" id="stoc">{tocg}</ol></div>
<div class="sb sb-eb xbg"><small>EARLY BIRD</small><b>聖誕套餐八八折</b><div class="code">EARLY88</div><span>12% OFF｜至 2026-12-13 23:59</span></div>
<div class="sb sb-wa xbg"><b>聖誕派對想配搭菜單？</b>告訴我們日子、人數及預算，客服為你配搭。<a href="{WA}" target="_blank" rel="noopener">WhatsApp 查詢</a></div>
</div></aside></div></div>
<div class="mbar" id="mbar" role="button" aria-label="打開本篇目錄" onclick="aoOpenToc()"><span class="lb">目錄</span><span class="cur" id="mcur"></span><span class="ar">▾</span><span class="mprog"><span id="mpbar"></span></span></div>
<div class="drawer-bg" onclick="document.body.classList.remove('toc-open')"></div>
<div class="drawer"><ol class="sb-toc">{tocg}</ol></div>
<script>(function(){{var L=[].slice.call(document.querySelectorAll('#stoc a')),S=L.map(function(a){{return document.querySelector(a.getAttribute('href'))}}),box=document.querySelector('.stoc'),pb=document.getElementById('pbar');
function f(){{var i=-1;S.forEach(function(s,k){{if(s&&s.getBoundingClientRect().top<140)i=k}});L.forEach(function(a,k){{a.classList.toggle('on',k===i)}});
var on=L[i];if(on&&box&&box.scrollHeight>box.clientHeight){{var t=on.offsetTop-box.offsetTop;if(t<box.scrollTop+40||t>box.scrollTop+box.clientHeight-60)box.scrollTop=t-box.clientHeight/2}}
var h=document.documentElement;if(pb)pb.style.width=Math.min(100,Math.max(0,h.scrollTop/(h.scrollHeight-h.clientHeight)*100))+'%'}}
addEventListener('scroll',f,{{passive:true}});f();[].forEach.call(document.querySelectorAll('.drawer a'),function(a){{a.addEventListener('click',function(){{document.body.classList.remove('drawer')}})}});
[].forEach.call(document.querySelectorAll('a.todo'),function(a){{a.addEventListener('click',function(e){{e.preventDefault()}})}})}})();</script>
<script>(function(){{var H=document.getElementById('header');function f(){{var h=0;if(H){{var c=getComputedStyle(H),r=H.getBoundingClientRect();if((c.position==='fixed'||c.position==='sticky')&&r.bottom>0)h=Math.round(r.bottom)}}document.documentElement.style.setProperty('--hdr',h+'px')}}f();addEventListener('scroll',f,{{passive:true}});addEventListener('resize',f)}})();</script>
<script>(function(){{[].forEach.call(document.querySelectorAll('.tabs'),function(t){{t.classList.add('js');var B=t.querySelectorAll('.tabb'),P=t.querySelectorAll('.tp');[].forEach.call(t.querySelectorAll('.go'),function(g){{g.addEventListener('click',function(){{var b=t.querySelector('.tabb[data-t="'+g.getAttribute('data-go')+'"]');if(b){{b.click();var y=t.getBoundingClientRect().top+window.pageYOffset-80;window.scrollTo({{top:y,behavior:'smooth'}})}}}})}});[].forEach.call(B,function(b){{b.addEventListener('click',function(){{var k=b.getAttribute('data-t');[].forEach.call(B,function(x){{x.classList.toggle('on',x===b)}});[].forEach.call(P,function(p){{p.classList.toggle('on',p.getAttribute('data-t')===k)}})}})}})}})}})();</script>
<script>(function(){{var bar=document.getElementById('mbar');if(!bar)return;var mt=document.getElementById('mtoc'),cur=document.getElementById('mcur'),pb=document.getElementById('mpbar');
var L=[].slice.call(document.querySelectorAll('.drawer a')),S=L.map(function(a){{return document.querySelector(a.getAttribute('href'))}}),mq=matchMedia('(max-width:1000px)'),last=scrollY,ci=0;
function upd(){{var y=scrollY;if(!mq.matches){{bar.classList.remove('show');last=y;return}}S.forEach(function(s,k){{if(s&&s.getBoundingClientRect().top<170)ci=k}});
cur.textContent=L[ci]?L[ci].textContent.replace(/^\d+/,'').trim():'';var h=document.documentElement;pb.style.width=Math.min(100,Math.max(0,y/(h.scrollHeight-h.clientHeight)*100))+'%';
var past=mt?mt.getBoundingClientRect().bottom<0:y>600;if(document.body.classList.contains('toc-open')){{last=y;return}}
if(!past)bar.classList.remove('show');else if(y<last-4)bar.classList.add('show');else if(y>last+4)bar.classList.remove('show');last=y}}
addEventListener('scroll',upd,{{passive:true}});upd();
window.aoOpenToc=function(){{var B=document.body;if(B.classList.contains('toc-open')){{B.classList.remove('toc-open');return}}document.documentElement.style.setProperty('--dd-top',Math.round(bar.getBoundingClientRect().bottom)+'px');B.classList.add('toc-open');
L.forEach(function(a,k){{a.classList.toggle('on',k===ci)}});var on=L[ci],dr=document.querySelector('.drawer');if(on&&dr)dr.scrollTop=on.offsetTop-dr.clientHeight/2}};
L.forEach(function(a){{a.addEventListener('click',function(){{document.body.classList.remove('toc-open')}})}});
[].forEach.call(document.querySelectorAll('.mtoc a'),function(a){{a.addEventListener('click',function(){{document.getElementById('mtoc').open=false}})}})}})();</script>
</body></html>'''
page = page.replace('→', '›')
for _o, _n in json.load(open(os.path.join(HERE, 'wp_img_map.json'), encoding='utf-8')):
    page = page.replace('src="' + _o + '"', 'src="' + _n + '"')
import re as _re2
_U = 'https://aoaodelivery.com/wp-content/uploads/2026/12/'
for _id, _fn in [('photo-1763689454945-4b0f3b151969', 'b2-kv-1-roast-turkey'), ('photo-1529692236671-f1f6cf9683ba', 'b2-kv-2-roast-beef'), ('photo-1766585449820-01a8fa6f1473', 'b2-kv-3-xmas-cake'), ('photo-1543921879-815164944436', 'b2-kv-4-macaron')]:
    page = _re2.sub(r'url\(https://images\.unsplash\.com/' + _id + r'\?[^)]*\)', 'url(' + _U + _fn + '.jpg)', page)
page = _re2.sub(r'<a ((?:(?!target=)[^>])*?)href="(https://aoaodelivery\.com/[^"]*)"((?:(?!target=)[^>])*)>', lambda m: m.group(0) if 'target=' in m.group(0) else f'<a {m.group(1)}href="{m.group(2)}"{m.group(3)} target="_blank" rel="noopener">', page)
open(OUT, 'w', encoding='utf-8').write(page)
print('ok', len(page))
