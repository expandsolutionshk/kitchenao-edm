# -*- coding: utf-8 -*-
"""農曆新年（CNY）KW 分配頁（Seasonal › 新年）
資料：Semrush HK（2026-12-16）、GSC 近 3 個月（2026-09-14 至 12-14 匯出）、GKP 公司字（11-03）、core-kw-sources.json（Semrush 10-23）
未有數字的字標「待 KP」：請用 Keyword Planner 補（頁底有複製清單）。
輸出：cny-kw.html
"""
import json, html, os
from diag_embed import section as DSEC, mm, N, CSS as DCSS, NAV_CSS, NAV_JS, top_html, TOP_CSS
HERE = os.path.dirname(os.path.abspath(__file__))
P = 'https://aoaodelivery.com'
E = html.escape
MON = ['11 月', '12 月', '1 月', '2 月', '3 月', '4 月', '5 月', '6 月', '7 月', '8 月', '9 月', '10 月']   # Semrush trend 由 2025-11 至 2026-10

# 關鍵字資料：kw -> (平均月搜, KD, 高峰月 index 或 None, 來源)
SEM = {
 '團年飯': (1900, 15, None, 'Semrush（12-06 策略頁）'), '冬至': (18100, 29, 1, 'Semrush'), '冬至習俗': (480, 30, 1, 'Semrush'),
 '元宵節': (27100, 35, 4, 'Semrush'), '湯圓': (5400, 24, 1, 'Semrush'), '蘿蔔糕': (6600, 34, 3, 'Semrush'), '年糕': (5400, 36, 3, 'Semrush'),
 'turnip cake': (1600, 44, 3, 'Semrush'), '新年食品': (720, 20, 3, 'Semrush'), '新年全盒': (720, 20, 3, 'Semrush'),
 'chinese new year food': (590, 24, 3, 'Semrush'), '新年習俗': (590, 34, 3, 'Semrush'), '新年禁忌': (480, 27, 3, 'Semrush'),
 '年菜': (210, 28, 11, 'Semrush'), '新春': (480, 37, 3, 'Semrush'), '盆菜': (1600, 17, 0, 'Semrush（盆菜 2024）'),
 'poon choi': (720, 24, 3, 'Semrush'), 'poon choi hong kong': (40, 17, 3, 'Semrush'),
 '賀年禮盒': (1300, 17, 9, 'Semrush'), '新年禮盒': (590, 20, 9, 'Semrush'), '新年送禮': (480, 14, 3, 'Semrush'), '拜年': (1300, 28, 3, 'Semrush'),
 '新年祝福語': (8100, 27, 3, 'Semrush'), '新年賀詞': (720, 21, 3, 'Semrush'), '新年祝福語四字': (1300, 31, 3, 'Semrush'),
 '公司開年飯': (70, 12, None, 'Semrush 10-23'), '公司團年飯': (50, 12, None, 'Semrush 10-23'), '團年飯到會': (50, 13, None, 'Semrush 10-23'),
 '春茗遊戲': (70, 10, None, 'Semrush 10-23'), '公司春茗': (90, None, None, 'GKP 11-03（2 至 3 月 260）'), '團年飯外賣': (40, None, None, 'GKP 11-03'),
 '開年飯到會': (10, None, None, 'GKP 11-03'), 'annual dinner': (1600, 12, 3, 'Semrush'), 'spring dinner': (70, 30, 3, 'Semrush'),
 '新年快樂': (4400, 33, 3, 'Semrush'), '嚦咕嚦咕新年財': (3600, 35, 3, 'Semrush'), '新年好去處': (1600, 16, 3, 'Semrush'), '新年貼圖': (1000, 17, 9, 'Semrush'),
 'lunar new year': (9900, 72, 3, 'Semrush'), 'chinese new year 2027': (3600, 50, 11, 'Semrush'), '新年剪頭髮': (720, 21, 3, 'Semrush'), '新年假期': (390, 49, 2, 'Semrush'),
}
# GSC 近 3 個月（曝光, 排名）
GSC = {'開年飯': (103, 23.9), '開年飯到會': (73, 37.3), '新年到會2026': (66, 48.3), '新年到會': (56, 47.1), '團年飯': (36, 19.8), 'new year catering': (35, 43.9),
       '團年飯寓意': (29, 13.7), '年三十晚團年飯': (15, 19.4), '團年': (8, 9.5), '團年飯菜式': (4, 8.3), 'year end lunch': (4, 2.3), 'year end team lunch': (3, 3.3)}

PAGES = {
 'LP':    ('新年到會 Landing page（中文）', '建議新增：/catering/chinese-new-year/'),
 'PRD':   ('開年飯／新春套餐產品頁', '待套餐推出：/product/{人數}pax-cny-set-{系列}/'),
 'B1':    ('Blog 1｜團年飯及開年飯全攻略（2027 已更新）', '/blog/cny-reunion-dinner-guide/'),
 'B2':    ('Blog 2｜新年食物：賀年糕點、全盒及新春聚會食物（新文章）', '建議新增：/blog/chinese-new-year-food-hong-kong/'),
 'B3':    ('Blog 3｜賀年禮盒推薦：新年送禮及拜年禮物（新文章）', '建議新增：/blog/chinese-new-year-gift-ideas-hong-kong/'),
 'CORP':  ('公司開年飯及春茗（併入現有頁）', '/blog/company-event-catering-guide/ 及 /corporate-catering-hk/'),
 'LP-EN': ('新年到會 Landing page（英文）', '建議新增：/en/catering/chinese-new-year/'),
 'X':     ('不放', ''),
}
R = []
def add(pg, typ, kws, lang='中', use=''):
    for k in kws: R.append(dict(kw=k, pg=pg, typ=typ, lang=lang, use=use))

add('LP', '主要', ['新年到會'], use='H1／Title／首段 100 字內')
add('LP', '次要', ['開年飯到會', '團年飯到會', '新年到會2027', '農曆新年到會', '團年飯外賣', '開年飯外賣', '賀年到會'], use='H2「按場合選：家庭開年飯／公司開工飯／團年飯」／Meta')
add('LP', '長尾', ['新年到會2026', '開年飯套餐', '團年飯套餐', '新春套餐', '新年外賣', '新年派對到會', '新年聚會到會', '團年飯到會推介', '盆菜到會'], use='套餐列表、FAQ（「盆菜到會」只限有盆菜產品才用）')
add('PRD', '主要', ['開年飯到會6人', '開年飯到會10人', '開年飯到會20人'], use='跟聖誕產品頁格式：人數＋「開年飯到會」作 Focus，全部連回 LP')
add('PRD', '產品字', ['乳豬', '全隻乳豬', '豬手', '黃油雞', '鮑魚', '髮菜蠔豉', '撈起'], use='商品說明逐道菜 H3：意頭（鴻運當頭、橫財就手、金雞報喜）')
add('B1', '主要', ['團年飯', '開年飯'], use='Title 開頭／H1／首段')
add('B1', '次要', ['團年飯寓意', '團年飯菜式', '團年飯幾時食', '開年飯幾時食', '開年飯寓意', '年三十晚團年飯', '團年飯2027', '開年飯2027', '新年意頭菜'], use='H2／速覽表／FAQ（現已有，保持字眼一致）')
add('B1', '長尾', ['團年', '冬至', '冬至習俗', '尾禡', '年初二', '盆菜由來', '團年飯習俗', '團年飯 意頭菜'], use='比較表（冬至 vs 團年 vs 開年）、月曆、盆菜由來段落')
add('B2', '主要', ['新年食品'], use='Title／H1／首段（Title 以「新年食物」或「新年食品」開頭）')
add('B2', '次要', ['蘿蔔糕', '年糕', '新年全盒', '新年習俗', '新年禁忌', '年菜', '盆菜', '湯圓', '元宵節'], use='H2：賀年糕點（蘿蔔糕、年糕）／全盒放甚麼／年菜及盆菜／元宵湯圓／新年飲食禁忌')
add('B2', '長尾', ['賀年糕點', '新年小食', '新年零食', '新年糖果', '全盒擺法', '全盒意思', '蘿蔔糕做法', '年糕做法', '新年菜式', '新春聚會食物'], use='H3／FAQ／搵食清單')
add('B2', '長尾', ['chinese new year food', 'turnip cake', 'poon choi'], lang='EN', use='中文 Blog 內以括號寫英文名')
add('B3', '主要', ['賀年禮盒'], use='Title／H1／首段')
add('B3', '次要', ['新年禮盒', '新年送禮', '拜年', '拜年禮物', '新年禮物', '企業賀年禮品', '公司賀年禮物', '賀年禮籃'], use='H2：按對象（長輩、客戶、同事）、按預算、企業訂製（連去客製化紀念品頁）')
add('B3', '長尾', ['新年祝福語', '新年賀詞', '新年祝福語四字'], use='H2「禮物卡及拜年祝福語」：20 句實用祝福語（量大但資訊型，只做一節，不作 Title）')
add('CORP', '主要', ['公司開年飯', '公司春茗'], use='company-event-catering-guide：H2「公司開年飯及春茗」；公司到會頁：H3')
add('CORP', '次要', ['公司團年飯', '春茗遊戲', '春茗到會', '開工飯', 'annual dinner', 'spring dinner', '年尾飯'], use='同上；遊戲及抽獎放 Blog，訂購放公司到會頁及 LP')
add('LP-EN', '主要', ['chinese new year catering'], lang='EN', use='EN H1／Title')
add('LP-EN', '次要', ['cny catering', 'lunar new year catering hong kong', 'new year catering', 'poon choi hong kong', 'chinese new year food delivery'], lang='EN', use='EN 頁頂／FAQ')
add('X', '不放', ['新年快樂', '嚦咕嚦咕新年財', '新年好去處', '新年貼圖', 'lunar new year', 'chinese new year 2027', '新年剪頭髮', '新年假期'], use='同到會及禮盒無關，或 KD 太高（lunar new year 72）')
add('X', '不放', ['利是', '利是封', '揮春', '年宵'], use='待 KP；同到會關係弱，不做')

rows = []
for r in R:
    s = SEM.get(r['kw']); g = GSC.get(r['kw'])
    rows.append(dict(kw=r['kw'], pg=r['pg'], typ=r['typ'], lang=r['lang'], use=r['use'],
        vol=s[0] if s else None, kd=s[1] if s else None, pk=MON[s[2]] if s and s[2] is not None else '',
        gi=g[0] if g else None, gp=g[1] if g else None, src=(s[3] if s else '') + ('、GSC' if g else '') or '待 KP'))

def stats(pg):
    rs = [r for r in rows if r['pg'] == pg]
    return len(rs), sum(r['vol'] or 0 for r in rs), sum(r['gi'] or 0 for r in rs)
def kwli(pg, typs=None, lim=8):
    ORD = {'主要': 0, '次要': 1}
    rs = sorted([r for r in rows if r['pg'] == pg and (not typs or r['typ'] in typs)], key=lambda r: (ORD.get(r['typ'], 2), -(r['vol'] or 0), -(r['gi'] or 0)))[:lim]
    out = ''.join(f"<li>{'<mark>' + E(r['kw']) + '</mark>' if r['typ'] == '主要' else E(r['kw'])}<span>{'Vol ' + format(r['vol'], ',') if r['vol'] else '待 KP'}{' · KD ' + str(r['kd']) if r['kd'] else ''}{' · GSC ' + str(r['gi']) + ' #' + str(r['gp']) if r['gi'] else ''}</span></li>" for r in rs)
    return f'<ul class="kw">{out}</ul>'
def num(pg):
    c, v, g = stats(pg)
    return f'<div class="num"><div><b>{c}</b><small>關鍵字</small></div><div><b>{int(v):,}</b><small>平均月搜合計（已知）</small></div><div><b>{int(g):,}</b><small>GSC 3 個月曝光</small></div></div>'
def card(pg, status, seo, outline, notes, links):
    name, url = PAGES[pg]
    u = f'<a href="{P}{url}" target="_blank">{E(url)}</a>' if url.startswith('/') else E(url)
    s = ''.join(f'<p><small>{a}</small>{b}</p>' for a, b in seo)
    o = ''.join(f'<li>{x}</li>' for x in outline)
    nt = ''.join(f'<li>{x}</li>' for x in notes)
    ln = ''.join(f'<span class="ln">{x}</span>' for x in links)
    return f'''<div class="pc big" id="{pg}" data-pg="{pg}"><div class="ph"><b>{pg}</b><span class="st">{status}</span><a class="anc" href="#{pg}" title="複製這頁的連結">🔗</a></div>
<h3>{name}</h3><p class="u">{u}</p>{num(pg)}
<div class="two"><div><h4>建議 SEO 設定</h4><div class="seo">{s}</div><h4>主攻字</h4>{kwli(pg, ('主要', '次要'))}</div>
<div><h4>建議內容架構</h4><ol class="out">{o}</ol><h4>注意</h4><ul class="iss">{nt}</ul></div></div>
<div class="lns">{ln}</div><button class="more" data-pg="{pg}">查看全部關鍵字 ↓</button></div>'''

LP = card('LP', '交易型｜1 月 5 日前上線', [
  ('H1', '新年到會 2027｜開年飯及團年飯到會套餐・家庭新春聚會及公司開工飯'),
  ('SEO Title', '新年到會 2027｜開年飯・團年飯到會套餐全港送貨｜Kitchen AO'),
  ('Meta Description', 'Kitchen AO 2027 新年到會套餐：年初二開年飯、除夕團年飯及公司開工飯，乳豬、黃油雞、豬手等意頭菜按人數配搭，熱食保溫全港送貨，新春假期送貨時段有限，宜提早預訂。'),
  ('Focus Keyword', '<mark>新年到會</mark>（副：開年飯到會、團年飯到會）'),
  ('網址', '<code>/catering/chinese-new-year/</code>（不帶年份，每年沿用；跟 <code>/catering/christmas/</code> 同一格式）')], [
  '頁頂 150 至 300 字：2027 新年到會、適合人數、供應日子（團年 2 月 5 日、開年 2 月 7 日、開工後至元宵 2 月 20 日）及截單日（「新年到會」放首段 100 字內）',
  '按場合選：家庭團年飯／年初二開年飯／公司開工飯（開年飯）／春茗（連去公司到會）',
  '開年飯套餐列表（產品分類本身）＋按人數對照表，連去產品頁',
  '意頭菜加配：乳豬（鴻運當頭）、豬手（橫財就手）、黃油雞（金雞報喜）、鮑魚酥（包你發財）',
  '新春假期送貨安排：年廿九至年初四送貨時段及休息日，連去送貨需知',
  '常見問題（FAQPage）：要提早多久訂、年初一二有冇送貨、可否加素食（初一食齋，連去初一十五食齋 Blog）、團年飯同開年飯點揀菜',
  'KOL／傳媒推介條＋「新春派對必讀」系列導航（B1、B2、B3）'], [
  'GSC 已有需求：「開年飯到會」73 曝光 #37、「新年到會」56 #47、「新年到會2026」66 #48，現時冇專頁承接，Blog 1 排唔上交易字。',
  '對手（Kama、Bear）用「新年到會」專頁排「團年飯到會」第 1 名，所以要專頁而唔係只靠 Blog。',
  '聖誕 LP 經驗：11-19 上線，到 12 月中仍只排 #20（619 曝光）；新年 LP 最遲 1 月 5 日上線，比高峰（1 月中至 2 月初）早 3 至 4 星期。',
  '套餐未推出前：可先上「預先登記＋WhatsApp 查詢」版本，避免錯過收錄時間；推出後換成套餐列表。',
  '節後（元宵後 2 月 21 日起）：保留頁面，頁頂改為「2027 新年到會已完結」，連去現行活動，唔好 301。'],
  ['← 首頁 Hero／優惠訊息條', '← B1、B2、B3 CTA', '→ 開年飯套餐產品頁', '→ 公司到會', '→ 送貨需知', '→ 初一十五食齋 Blog'])

PRD = card('PRD', '交易型｜套餐推出後', [
  ('Focus Keyword', '<mark>開年飯到會＋人數</mark>（例如 開年飯到會10人）'),
  ('SEO Title', '{人數}人開年飯到會｜{主菜}｜Kitchen AO'),
  ('產品名（H1）', 'AO {人數}pax ＋ 系列名．主菜全名｜新春套餐（名稱不帶年份）')], [
  '跟聖誕 16 個產品頁同一格式：簡短說明首句寫人數及場合，再列主打菜',
  'H3 逐道菜：寫意頭（乳豬鴻運當頭、豬手橫財就手、雞金雞報喜）',
  '資料表：適合人數、場合（家庭開年、公司開工飯）、溫馨提示、WhatsApp 查詢',
  '延伸閱讀：LP、公司到會（12 人以上）、送貨需知'], [
  '產品名、網址唔好帶年份，明年沿用排名；節後設缺貨及目錄隱藏，唔好轉址。',
  '套餐內容未定：請提供套餐名、人數、主菜及價錢，我再寫 16 頁格式嘅 SEO 欄位。'],
  ['← LP 按人數連入', '→ LP', '→ 公司到會'])

B1 = card('B1', '資訊型｜已上線（12-08 更新 2027）｜要微調', [
  ('現時 Title', '【農曆新年冷知識】2027 團年飯及開年飯：日子、寓意及意頭菜｜Kitchen AO'),
  ('建議 Title', '團年飯 2027｜團年飯及開年飯幾時食？日子、寓意及 8 款意頭菜｜Kitchen AO（Focus 放最前；「冷知識」可留喺 H1）'),
  ('Focus Keyword', '<mark>團年飯</mark>（副：開年飯、團年飯寓意、開年飯幾時食）'),
  ('分類', '節日攻略（現時「香港到會資訊」，同聖誕 Blog 一致改）')], [
  '保留現有 8 節架構（分別、日子、寓意、開年、公司開年飯、盆菜、FAQ、到會）',
  '「2027 開年飯套餐即將推出」框：LP 上線後改連 LP，連結文字用「新年到會」及「開年飯到會」',
  '加「新春派對必讀」系列導航：B1 ↔ B2 新年食物 ↔ B3 賀年禮盒 ↔ LP',
  '「照顧飲食需要」一點加連結去初一十五食齋 Blog（年初一食齋）',
  'FAQ 加一條「團年飯／開年飯到會要提早幾耐訂？」連去 LP'], [
  'GSC：頁面 474 曝光 #16.8、3 click；「開年飯」103 曝光 #23.9（Blog 排緊但未入第一頁）、「團年飯寓意」29 #13.7、「團年飯」36 #19.8。12-06 策略頁：「團年飯」月搜 1,900、KD 15，係新年最大可攻字。',
  'Title 前面嘅「【農曆新年冷知識】」佔咗 9 個字，Focus「團年飯」被推到後面，搜尋結果手機版可能截斷；建議 Title 以「團年飯 2027」開頭，H1 可保留冷知識。',
  '冬至（月搜 18,100，12 月高峰）文中已有比較表及 FAQ，冬至前（12-22）唔使另寫文章。',
  '英文網址 /en/blog/cny-reunion-dinner-guide/ 仍有 41 曝光：Blog 應只留中文版，請確認有 301。',
  '交易字（新年到會、開年飯到會）唔好再加入呢篇 Title／H1，交畀 LP，避免互搶。'],
  ['→ LP（新年到會）', '→ 公司活動到會指南', '→ 公司到會', '→ 初一十五食齋', '↔ B2、B3'])

B2 = card('B2', '資訊型｜新文章｜1 月 12 日前上線', [
  ('H1', '新年食物 2027：賀年糕點、全盒、年菜及新春聚會食物推介'),
  ('SEO Title', '新年食物 2027｜蘿蔔糕、年糕、全盒及賀年食品推介｜Kitchen AO'),
  ('Meta Description', '2027 新年食品一覽：蘿蔔糕、年糕等賀年糕點、全盒擺法、年菜及盆菜，附新年飲食禁忌及新春聚會食物配搭，家庭團年及開年飯都適用。'),
  ('Focus Keyword', '<mark>新年食品</mark>（副：蘿蔔糕、年糕、新年全盒）')], [
  '30 秒速覽：新年吃甚麼？一表看清（賀年糕點／全盒／年菜／元宵）',
  '賀年糕點：蘿蔔糕、年糕、芋頭糕、馬蹄糕（寓意＋簡易做法或煎法）',
  '新年全盒：放甚麼、擺法及意思',
  '年菜及盆菜：家庭團年常見菜式（連去 B1 意頭菜表）',
  '新春聚會食物：開年飯及公司開工飯的派對食物配搭（連去 LP 及單點小食）',
  '元宵節及湯圓（2 月 20 日）',
  '新年飲食禁忌及習俗',
  'FAQ（FAQPage）'], [
  '聖誕 B2（聖誕小食）係今季表現最好嘅 Blog：3,574 曝光 #6.8、91 click；新年用同一打法：大量資訊字＋清單，再連去 LP。',
  '蘿蔔糕（6,600）、年糕（5,400）主要係食譜搜尋，KD 34 至 36，做 H2 即可，唔好放 Title 開頭。',
  'Kitchen AO 冇賣賀年糕點：寫類別同做法，唔好寫對手品牌（酒樓、餅店）；派對食物部分連去自家單點。',
  '元宵節（27,100）及湯圓（5,400）高峰喺 2 至 3 月，放一節即可，2 月中再更新。'],
  ['→ LP', '→ 單點小食', '↔ B1 意頭菜', '↔ B3 禮盒'])

B3 = card('B3', '資訊型（送禮）｜新文章｜1 月 5 日前上線', [
  ('H1', '賀年禮盒推薦 2027：新年送禮及拜年禮物，按對象及預算選（長輩、客戶、同事）'),
  ('SEO Title', '賀年禮盒推薦 2027｜新年送禮・拜年禮物及企業賀年禮品｜Kitchen AO'),
  ('Focus Keyword', '<mark>賀年禮盒</mark>（副：新年禮盒、新年送禮、拜年禮物）'),
  ('分類', '節日攻略')], [
  '預算速查表：$200／$500／$1,000 以上',
  '按對象：長輩及父母、親戚拜年、客戶及合作伙伴、同事',
  '企業賀年禮品：大量訂製、印 logo（連去客製化紀念品訂製服務）',
  '拜年禮物禁忌（送鐘、送梨等）',
  '禮物卡及拜年祝福語：20 句（承接「新年祝福語」8,100）',
  'CTA：新春聚會美食交畀 Kitchen AO（連去 LP）'], [
  '「賀年禮盒」1,300、KD 17，聖誕禮物 Blog 打法可以沿用；Semrush 顯示禮盒字由 8 月起已升，愈早上線愈好。',
  '企業送禮連去「客製化紀念品訂製服務」（GSC 546 曝光 #37.9），幫該頁加內鏈。',
  '「新年祝福語」量大但同生意無關：只做一節，唔好放 Title。',
  '跟聖誕 B3 規則：唔寫冇根據嘅排行、唔用「酒店級」；價錢寫參考價及整理日期。'],
  ['→ 客製化紀念品', '→ LP', '↔ B2'])

CORP = card('CORP', '併入現有頁｜1 月 10 日前更新', [
  ('Focus（Blog）', 'company-event-catering-guide 已有「春茗」：加 H2「公司開年飯（開工飯）及春茗安排」'),
  ('Focus（公司到會頁）', '公司到會頁「年會、春茗及團年飯」分頁：加「公司開年飯」「公司團年飯」')], [
  '開年飯／春茗日子：開工後至元宵（2027 年 2 月 20 日）；尾禡 1 月 23 日',
  '預算及人數：每位參考、30 人以上報價',
  '春茗遊戲及抽獎（春茗遊戲 70、KD 10）',
  'CTA：LP（新年到會）、報價查詢'], [
  '公司字量細（公司開年飯 70、公司團年飯 50、公司春茗 90，2 至 3 月 260），但客單價高；唔另開新文，避免同公司活動指南互搶。',
  '「annual dinner」1,600 已由 NB1 Annual Dinner 籌備全攻略負責。',
  'company-event-catering-guide GSC：196 曝光 #19.6、0 click；更新 2027 日子同加內鏈可改善。'],
  ['→ 公司到會', '→ LP', '→ 報價查詢'])

LPEN = card('LP-EN', '交易型｜英文版｜同中文 LP 一齊上', [
  ('H1', 'Chinese New Year Catering Hong Kong 2027: Party Sets for Families and Offices'),
  ('SEO Title', 'Chinese New Year Catering Hong Kong 2027 | CNY Party Sets | Kitchen AO'),
  ('Focus Keyword', '<mark>chinese new year catering</mark>')], [
  '英文頁頂介紹（Reunion dinner 2 月 5 日、Hoi Nin dinner 2 月 7 日）', '套餐列表', 'Office CNY lunch：連去 /en/corporate-catering-hk/', 'Delivery during CNY holidays：連去 /en/delivery/', 'FAQ'], [
  'GSC：「new year catering」35 曝光 #43.9；英文字量細，但聖誕英文 LP 已排 #11（388 曝光），值得同步做。',
  'Blog 只有中文版，英文新年字全部交畀呢頁。'],
  ['→ /en/corporate-catering-hk/', '→ /en/delivery/'])

XC = f'''<div class="pc" id="X" data-pg="X"><div class="ph"><b>X</b><span class="st">不放</span><a class="anc" href="#X" title="複製這頁的連結">🔗</a></div>
<h3>不放：同到會及禮盒無關、或難度太高</h3>{num('X')}<ul class="iss"><li>新年快樂、新年好去處、新年貼圖等量大，但同到會冇關係，寫咗都唔會帶訂單。</li><li>「lunar new year」KD 72、「chinese new year 2027」KD 50，排名難。</li></ul>{kwli('X', None, 8)}<button class="more" data-pg="X">查看全部 ↓</button></div>'''

# ---------- 架構圖 ----------
nodes = [N('H', '首頁', '/', 'ok', '首頁'), N('LP', 'LP｜新年到會 Landing page（建議新增）', '', 'new', '場景 Landing 頁'),
 N('EN', 'LP-EN｜Chinese New Year Catering（建議新增）', '', 'new', '頁面'), N('PP', '開年飯／新春套餐產品頁（待推出）', '', 'new', '產品頁'),
 N('B1', 'B1｜團年飯及開年飯全攻略（已上線，要微調）', '/blog/cny-reunion-dinner-guide/', 'old', 'Blog 文章'),
 N('B2', 'B2｜新年食物：賀年糕點、全盒（新文章）', '', 'new', '計劃中'), N('B3', 'B3｜賀年禮盒推薦（新文章）', '', 'new', '計劃中'),
 N('CG', '公司活動到會指南（加公司開年飯及春茗）', '/blog/company-event-catering-guide/', 'old', 'Blog 文章'),
 N('V1', '公司到會', '/corporate-catering-hk/', 'ok', '服務頁'), N('GF', '客製化紀念品訂製服務', '/客製化紀念品訂製服務/', 'ok', '服務頁'),
 N('VG', '初一十五食齋懶人包', '/blog/chu-yat-sap-ng-vegetarian-guide/', 'ok', 'Blog 文章'), N('DL', '送貨需知（新春假期送貨）', '/delivery/', 'ok', '支援頁'),
 N('Q', '報價查詢', '/catering-quote-enquiry/', 'ok', '支援頁'), N('S1', '單點小食', '/product-category/a-la-carte/snacks/', 'ok', '產品分類頁')]
edges = ['H -- 首頁 banner／訊息條 --> LP', 'LP --> PP', 'PP -. "CTA：查看全部新年套餐" .-> LP', 'B1 -. "開年飯到會" .-> LP', 'B2 -. "新春聚會食物" .-> LP', 'B3 -. "新春聚會美食" .-> LP',
 'B1 <-. 系列導航 .-> B2', 'B2 <-. 系列導航 .-> B3', 'B1 -. "公司開年飯" .-> CG', 'CG -. "訂購" .-> V1', 'LP -. "公司開工飯" .-> V1', 'B3 -. "企業賀年禮品" .-> GF',
 'B1 -. "年初一食齋" .-> VG', 'LP -. "FAQ：素食" .-> VG', 'LP -. "新春假期送貨" .-> DL', 'LP -. "大型活動報價" .-> Q', 'B2 -. "派對小食" .-> S1', 'LP <-. 中英版本 .-> EN']
DIAG = mm('LR', nodes, edges)

TL = '''<h2 id="time">時間表（2027 農曆新年：2 月 6 日）</h2><div class="card"><div class="tw"><table class="pmap"><tr><th>日子</th><th>工作</th><th>原因</th></tr>
<tr><td>12 月內</td><td>B1 微調 Title、分類、系列導航</td><td>「團年飯」「開年飯」1 月開始升，現在改，1 月前重新收錄</td></tr>
<tr><td>12 月底</td><td>確定開年飯套餐（名稱、人數、主菜、價錢、截單日）</td><td>LP 及產品頁需要真實資料</td></tr>
<tr class=gap><td>1 月 5 日前</td><td>LP（中＋英）上線；B3 賀年禮盒上線；首頁 Hero／訊息條換新年</td><td>交易字高峰 1 月中至 2 月初；禮盒字更早</td></tr>
<tr><td>1 月 10 日前</td><td>公司活動到會指南加公司開年飯及春茗；公司到會頁加字</td><td>公司開工飯多數 1 月中前落實</td></tr>
<tr><td>1 月 12 日前</td><td>B2 新年食物上線</td><td>蘿蔔糕、年糕、全盒 1 月尾至 2 月初高峰</td></tr>
<tr><td>1 月 23 日</td><td>尾禡：社交帖連去 CORP／LP</td><td>公司年尾飯日子</td></tr>
<tr><td>2 月 21 日起</td><td>節後設定：LP 保留改「已完結」、產品缺貨及隱藏、首頁連結移除</td><td>跟聖誕節後同一做法，唔好 301</td></tr>
</table></div></div>'''

GKPLIST = [r['kw'] for r in rows if r['vol'] is None]
GKPBOX = f'''<h2 id="gkp">待 KP：請用 Keyword Planner 補數字（{len(GKPLIST)} 個）</h2><div class="card"><p style="margin:0 0 8px;font-size:14px;color:#6b6252">Semrush 香港中文字數據唔齊（好多新年字冇數字）。請喺 Google Keyword Planner「取得搜尋量和預測」貼入以下清單，地區揀香港，時間揀最近 12 個月，匯出後畀我，我會補返入表。</p><textarea readonly style="width:100%;height:120px;font-size:13px">{E(chr(10).join(GKPLIST))}</textarea></div>'''

CSS = open(os.path.join(HERE, 'core-kw.css'), encoding='utf-8').read() + DCSS + NAV_CSS + TOP_CSS + '''
.pc{scroll-margin-top:16px}.pc .anc{margin-left:auto;text-decoration:none;font-size:15px;opacity:.55}.pc .anc:hover{opacity:1}.pc.hit{outline:3px solid #C8A24A;outline-offset:2px}
.copied{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#1A1A1A;color:#F7CE46;padding:8px 16px;border-radius:20px;font-size:14px;z-index:9}
.pmap tr.gap td{background:#FFF8E6}'''
JS = r'''const sel=document.getElementById('pg'),typ=document.getElementById('typ');
Object.entries(D.pages).forEach(([k,v])=>{const o=document.createElement('option');o.value=k;o.textContent=k+' '+v;sel.appendChild(o)});
[...new Set(D.rows.map(r=>r.typ))].forEach(t=>{const o=document.createElement('option');o.value=t;o.textContent=t;typ.appendChild(o)});
const f=x=>x==null||x===''?'':Number(x).toLocaleString();
const C=[['kw','關鍵字'],['pg','頁面'],['typ','角色'],['lang','語言'],['vol','平均月搜'],['kd','KD'],['pk','高峰月'],['gi','GSC 曝光'],['gp','GSC 排名'],['src','來源'],['use','用法']];
const NUM=['vol','kd','gi','gp'];let sk='vol',sd=-1,cur=[];
function draw(){const pg=sel.value,tp=typ.value,q=document.getElementById('q').value.trim().toLowerCase();
let rs=D.rows.filter(r=>(!pg||r.pg===pg)&&(!tp||r.typ===tp)&&(!q||r.kw.toLowerCase().includes(q)));
rs.sort((a,b)=>{let x=a[sk],y=b[sk];if(NUM.includes(sk)){if(x==null&&y==null)return 0;if(x==null)return 1;if(y==null)return -1;return (x-y)*sd}return String(x||'').localeCompare(String(y||''),'zh-HK')*sd});cur=rs;
document.getElementById('tb').innerHTML='<tr>'+C.map(([k,t])=>`<th class="s${sk===k?' on':''}" data-k="${k}">${t} <i>${sk===k?(sd>0?'▲':'▼'):'⇅'}</i></th>`).join('')+'</tr>'+
rs.map(r=>'<tr>'+C.map(([k])=>NUM.includes(k)?`<td class=n>${f(r[k])}</td>`:k==='kw'&&r.typ==='主要'?`<td><mark>${r.kw}</mark></td>`:`<td>${r[k]??''}</td>`).join('')+'</tr>').join('');
document.querySelectorAll('#tb th.s').forEach(t=>t.onclick=()=>{const k=t.dataset.k;if(sk===k)sd=-sd;else{sk=k;sd=NUM.includes(k)?-1:1}draw()});
document.getElementById('cnt').textContent=rs.length+' 項';}
['pg','typ'].forEach(i=>document.getElementById(i).onchange=draw);document.getElementById('q').oninput=draw;
document.getElementById('dl').onclick=()=>{const esc=v=>{v=v==null?'':String(v);return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};const L=[C.map(c=>c[1]).map(esc).join(',')].concat(cur.map(r=>C.map(([k])=>r[k]).map(esc).join(',')));const b=new Blob(['﻿'+L.join('\n')],{type:'text/csv'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='cny-kw.csv';a.click();};
document.querySelectorAll('.more').forEach(b=>b.onclick=()=>{sel.value=b.dataset.pg;draw();document.getElementById('all').scrollIntoView({behavior:'smooth'})});
function goHash(){const id=decodeURIComponent(location.hash.slice(1));if(!id)return;const c=document.getElementById(id);if(c&&c.classList.contains('pc')){document.querySelectorAll('.pc.hit').forEach(x=>x.classList.remove('hit'));c.classList.add('hit');c.scrollIntoView({behavior:'smooth'});}if([...sel.options].some(o=>o.value===id)){sel.value=id;draw();}}
document.querySelectorAll('.pc .anc').forEach(a=>a.onclick=e=>{e.preventDefault();history.replaceState(null,'',a.getAttribute('href'));goHash();(navigator.clipboard?navigator.clipboard.writeText(location.href):Promise.reject()).then(()=>{const d=document.createElement('div');d.className='copied';d.textContent='已複製連結';document.body.appendChild(d);setTimeout(()=>d.remove(),1500);}).catch(()=>{});});
window.addEventListener('hashchange',goHash);draw();setTimeout(goHash,200);'''

DATA = json.dumps(dict(rows=rows, pages={k: v[0] for k, v in PAGES.items()}), ensure_ascii=False)
page = f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>新年 CNY KW 分配｜Kitchen AO</title><style>{CSS}</style></head><body>
{top_html('新年')}
<header><h1>🧧 農曆新年（CNY）：架構圖＋KW 分配</h1>
<p>資料：Semrush HK（2026-12-16）、GSC 近 3 個月（2026-09-14 至 12-14）、GKP 公司字（11-03）｜2026-12-16 初版：檢視現有團年飯 Blog，建議新增新年到會 LP、新年食物及賀年禮盒兩篇 Blog，公司開年飯及春茗併入現有頁｜2027 年團年飯 2 月 5 日、年初一 2 月 6 日、開年飯 2 月 7 日、元宵 2 月 20 日</p></header>
<div class="wrap">
{DSEC(DIAG, "架構圖（新年）", "12-16 初版：綠＝建議新增；黃＝已有要整理；藍＝已有。LP 及產品頁要等開年飯套餐資料。")}
<div class="rule"><b>分工：</b><b>新年到會 LP</b> 負責所有訂購字（新年到會、開年飯到會、團年飯到會、團年飯外賣），1 月 5 日前上線；<b>B1 團年飯 Blog</b>（已有）負責「團年飯」「開年飯」資訊字，唔好再加交易字；<b>B2 新年食物</b>負責賀年糕點、全盒、年菜等大量資訊字；<b>B3 賀年禮盒</b>負責送禮字並連去客製化紀念品；公司開年飯及春茗併入<b>公司活動到會指南</b>及<b>公司到會頁</b>，唔另開新文。四篇用「新春派對必讀」系列導航互連，全部 CTA 去 LP。英文字全部交畀英文 LP。<br><b>同聖誕嘅分別：</b>新年對手（Kama、Bear）已有「新年到會」專頁排第 1，所以 LP 要早上線；Semrush 中文新年字數據唔齊，最後請用 GKP 補數（見頁底）。</div>
<h2>頁面分配</h2><div class="grid1">{LP}{B1}{B2}{B3}{CORP}{PRD}{LPEN}</div>
<div class="grid">{XC}</div>
{TL}
{GKPBOX}
<h2 id="all">全部關鍵字</h2><div class="card">
<div class="tools"><select id="pg"><option value="">全部頁面</option></select><select id="typ"><option value="">全部角色</option></select><input id="q" placeholder="搜尋關鍵字"><span id="cnt"></span><button class="dl" id="dl">⬇ 下載 CSV</button></div>
<div class="tw"><table id="tb"></table></div>
<p class="foot">平均月搜及 KD＝Semrush HK（12-16；公司字用 10-23 Semrush 或 11-03 GKP）；高峰月按 Semrush 近 12 個月趨勢（2025-11 至 2026-10）；GSC＝近 3 個月曝光／平均排名；「待 KP」＝未有數字，請用 Keyword Planner 補。</p></div>
</div>
<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script>try{{mermaid.initialize({{startOnLoad:true,securityLevel:'loose',flowchart:{{htmlLabels:true,curve:'basis'}}}});}}catch(e){{}}const D={DATA};{JS}</script>{NAV_JS}</body></html>'''
open(os.path.join(HERE, 'cny-kw.html'), 'w', encoding='utf-8').write(page)
print('rows', len(rows))
for pg in PAGES: print(pg, stats(pg))
