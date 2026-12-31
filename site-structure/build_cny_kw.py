# -*- coding: utf-8 -*-
"""農曆新年（CNY）KW 分配頁（Seasonal › 新年）
資料：gkp/cny-kw-data-2026-12-30.json（KP 12-30＋Semrush 12-30）、Semrush HK（2026-12-16）、GSC 近 3 個月（2026-09-14 至 12-14 匯出）、GKP 公司字（11-03）、core-kw-sources.json（Semrush 10-23）
未有數字的字標「待 KP」：請用 Keyword Planner 補（頁底有複製清單）。
輸出：cny-kw.html
"""
import json, html, os, re
from diag_embed import section as DSEC, mm, N, CSS as DCSS, NAV_CSS, NAV_JS, top_html, TOP_CSS
HERE = os.path.dirname(os.path.abspath(__file__))
P = 'https://aoaodelivery.com'
E = html.escape
KEY = lambda k: re.sub(r'(?<=[\u4e00-\u9fff0-9]) (?=[\u4e00-\u9fff0-9])', '', k).lower()
GK = {KEY(r['kw']): r for r in json.load(open(os.path.join(HERE, 'gkp', 'cny-kw-data-2026-12-30.json'), encoding='utf-8'))['rows']}
# GSC 近 3 個月（曝光, 排名）
GSC = {'開年飯': (103, 23.9), '開年飯到會': (73, 37.3), '新年到會2026': (66, 48.3), '新年到會': (56, 47.1), '團年飯': (36, 19.8), 'new year catering': (35, 43.9),
       '團年飯寓意': (29, 13.7), '年三十晚團年飯': (15, 19.4), '團年': (8, 9.5), '團年飯菜式': (4, 8.3), 'year end lunch': (4, 2.3), 'year end team lunch': (3, 3.3)}

PAGES = {
 'LP':    ('新年到會 Landing page（中文）', '建議新增：/catering/chinese-new-year/'),
 'B1':    ('Blog 1｜團年飯及開年飯 2027 指南（已上線，要更新）', '/blog/cny-reunion-dinner-guide/'),
 'B2':    ('Blog 2｜賀年食品及新年食物推介（新文章）', '建議新增：/blog/chinese-new-year-food-hong-kong/'),
 'B3':    ('Blog 3｜新年送禮及拜年禮物（新文章）', '建議新增：/blog/chinese-new-year-gift-ideas-hong-kong/'),
 'B4':    ('Blog 4｜新年習俗及新年禁忌（新文章）', '建議新增：/blog/chinese-new-year-customs-taboos-hong-kong/'),
 'B5':    ('Blog 5｜撈起（新文章）', '建議新增：/blog/lo-hei-guide-hong-kong/'),
 'B6':    ('Blog 6｜公司春茗攻略（新文章）', '建議新增：/blog/spring-dinner-guide-hong-kong/'),
 'CORP':  ('公司開年飯及團拜到會（併入現有頁）', '/corporate-catering-hk/'),
 'PRD':   ('新年套餐及乳豬產品頁', '套餐頁（未上線）：/product/{人數}pax-chinese-new-year-catering-set/；乳豬：/product/m0600-whole-spanish-style-crispy-suckling-pig-sliced-or-unsliced/'),
 'LP-EN': ('新年到會 Landing page（英文）', '建議新增：/en/catering/chinese-new-year/'),
 'CORE':  ('到會通用字（由核心頁面負責）', ''),
 'X':     ('不放', ''),
}
R = []
def add(pg, typ, kws, lang='中', use=''):
    for k in kws: R.append(dict(kw=k, pg=pg, typ=typ, lang=lang, use=use))

add('LP', '主要', ['新年到會'], use='H1／Title／首段 100 字內')
add('LP', '次要', ['農曆新年到會', '新春到會', '團年飯到會', '開年飯到會', '新年到會2026', '團年飯外賣', '新年外賣', '新年套餐', '團年飯套餐', '過年到會', '新年到會推介', '新年到會2027', '開年飯外賣'], use='H2「按場合選：團年飯／開年飯／公司開工飯」、套餐列表、Meta')
add('LP', '主題字', ['丁未年', '丁未羊年'], use='年份主題：LP 及各篇新年 Blog 的 Title／H1／Meta 可加「丁未羊年」，不作 Focus')
add('LP', '長尾', ['開年飯套餐', '新年飯', '新年餐', '年菜外賣', '新年 party', '新年 party food', '新年派對到會', '春節到會', '拜年到會', '在家團年飯', '新年家庭聚會', '新年聚會到會', '團年飯到會推介'], use='套餐列表說明、FAQ')
add('PRD', '主要', ['乳豬外賣', '乳豬到會'], use='M0600 乳豬產品頁 Focus；LP「鎮桌加配」連入')
add('PRD', '次要', ['賀年到會', '賀年套餐', '新春套餐'], use='賀年到會套餐分類頁 Focus（/product-category/chinese-new-year-catering-set/）')
add('PRD', '次要', ['全隻乳豬', '燒乳豬訂購'], use='產品名／商品說明 H3')
add('PRD', '長尾', ['開年飯到會6人', '開年飯到會10人', '開年飯到會20人', '乳豬', '豬手', '鮑魚'], use='套餐頁：人數＋「新年到會／開年飯到會」作 Focus，全部連回 LP')
add('B1', '主要', ['團年飯', '開年飯'], use='Title 開頭／H1／首段')
add('B1', '次要', ['團年飯幾時食', '團年飯寓意', '團年飯推介', '團年飯菜式', '團年飯2027', '年三十晚團年飯', '新年意頭菜', '開年飯幾時食', '年初二開年', '開年飯推介', '年初二開年飯', '開年飯菜式', '開年飯2027', '開年飯寓意'], use='H2／速覽表／FAQ')
add('B1', '長尾', ['髮菜蠔豉', '團年', '冬至', '冬至習俗', '尾禡', '盆菜由來', '團年飯習俗', '團年飯 意頭菜'], use='比較表（冬至 vs 團年 vs 開年）、月曆、盆菜由來段落（現已有）')
add('B2', '主要', ['賀年食品'], use='Title 開頭／H1／首段（KP 2 月 8,100，高於「新年食品」3,600）')
add('B2', '次要', ['新年食品', '新年全盒', '新年菜式', '賀年糕點', '新年糕點', '農曆新年食物', '新年菜', '年菜', '賀年菜', '新年小食', '新年糖果', '新年零食'], use='H2：新年糕點／全盒／新年菜式及年菜／新年小食')
add('B2', '長尾', ['蘿蔔糕', '年糕', '蘿蔔糕做法', '年糕做法', '湯圓', '元宵節', '全盒擺法', '全盒意思', '年初一食咩', '拜年食物', '新春聚會食物'], use='H3／FAQ／食物清單')
add('B2', '長尾', ['chinese new year food', 'turnip cake'], lang='EN', use='中文 Blog 內以括號寫英文名')
add('B3', '主要', ['新年送禮'], use='Title／H1／首段')
add('B3', '次要', ['新年禮物', '拜年禮物', '新年禮盒', '賀年禮盒', '賀年禮籃', '企業賀年禮品', '公司賀年禮物'], use='H2：按對象（長輩、客戶、同事）、按預算、企業訂製（連去客製化紀念品頁）')
add('B3', '長尾', ['新年祝福語', '新年賀詞', '新年祝福語四字'], use='H2「禮物卡及拜年祝福語」：量大但屬資訊型，只做一節，不作 Title')
add('B4', '主要', ['新年禁忌', '新年習俗'], use='Title 開頭／H1／首段')
add('B4', '次要', ['新年剪頭髮'], use='H2「新年前後剪頭髮」及 FAQ')
add('B4', '長尾', ['年初二', '拜年'], use='年初一至十五習俗表各一節：量大但意圖很闊，不作 Title 主字')
add('B5', '主要', ['撈起'], use='Title 開頭／H1／首段')
add('B5', '次要', ['魚生撈起'], use='H2：意思／材料／步驟及說話／魚生以外的撈起')
add('B6', '主要', ['春茗'], use='Title 開頭／H1／首段')
add('B6', '次要', ['公司春茗', '春茗套餐', '春茗遊戲', '春茗到會', '公司春茗到會', 'spring dinner'], use='H2：日期／人數及預算／形式比較／遊戲及抽獎；訂購連去公司到會頁')
add('CORP', '主要', ['公司開年飯'], use='公司到會頁「年會、春茗及團年飯」分頁 H3；公司活動指南 H2')
add('CORP', '次要', ['公司團年飯', '開工飯', '開工到會', '團拜到會', '公司新年到會', 'annual dinner', '年尾飯'], use='同上；訂購字放公司到會頁')
add('LP-EN', '主要', ['chinese new year catering'], lang='EN', use='EN H1／Title')
add('LP-EN', '次要', ['cny catering', 'lunar new year catering', 'chinese new year catering hong kong', 'cny catering hong kong', 'lunar new year catering hong kong', 'new year catering', 'chinese new year food delivery', 'chinese new year party food', 'reunion dinner catering', 'reunion dinner hong kong', 'suckling pig hong kong'], lang='EN', use='EN 頁頂／FAQ（量少，不另開英文廣告組）')
add('CORE', '通用', ['到會推介', '到會服務', '到會套餐', '家庭到會', '自助餐到會', '到會10人', '到會20人', '到會30人', '到會50人', '到會100人'], use='全年字，不放新年頁；由首頁、到會推介頁及人數選餐分類負責')
add('X', '不放', ['盆菜', '盆菜外賣', '盆菜到會'], use='沒有盆菜產品：不做專頁，Google Ads 加否定關鍵字（B1 只保留盆菜由來一節）')
add('X', '不放', ['poon choi', 'poon choi hong kong'], lang='EN', use='沒有盆菜產品')
add('X', '不放', ['丁未年生肖', '丁未年五行', '丁未月', '丁未月柱', '月柱丁未', '2022年丁未月', '2022丁未月', '丁未月2022', '丁未月運勢', '壬寅年丁未月'], use='命理或 2022 年月份搜尋，與到會無關')
add('X', '不放', ['新年快樂', '嚦咕嚦咕新年財', '新年好去處', '新年貼圖', 'lunar new year', 'chinese new year 2027', '新年假期'], use='與到會及禮盒無關，或 KD 太高（lunar new year 72）')
add('X', '不放', ['黃油雞'], use='新年套餐主菜已改為春意慢煮頭抽豉油雞（12-31），不再使用')
add('X', '不放', ['利是', '利是封', '揮春', '年宵'], use='與到會關係弱，不做')
_k = [r['kw'] for r in R]
assert len(_k) == len(set(_k)), [k for k in _k if _k.count(k) > 1]
assert {KEY(k) for k in _k} == set(GK), {KEY(k) for k in _k} ^ set(GK)
PR = lambda x: 'P1' if x.startswith('P1') else 'P2' if x.startswith('P2') else 'SEO' if x.startswith('SEO') else ''

rows = []
for r in R:
    k = GK[KEY(r['kw'])]; g = GSC.get(r['kw']); i = lambda v: None if v is None else int(v)
    rows.append(dict(kw=r['kw'], pg=r['pg'], typ=r['typ'], lang=r['lang'], use=r['use'],
        vol=i(k['avg']), jan=i(k['m'][1]), feb=i(k['m'][2]), mar=i(k['m'][3]), comp=k['comp'] or '',
        bid=f"${k['low']:.2f}–${k['high']:.2f}" if k['low'] is not None and k['high'] is not None else '',
        ad=PR(k['prio']), sv=i(k['sv']), kd=i(k['kd']), gi=g[0] if g else None, gp=g[1] if g else None))
CORE_T = ('主要', '次要')

def stats(pg):
    rs = [r for r in rows if r['pg'] == pg]
    m = [r for r in rs if r['typ'] in CORE_T] or rs
    return len(rs), sum(r['jan'] or 0 for r in m), sum(r['feb'] or 0 for r in m), sum(r['gi'] or 0 for r in rs)
def T(pg): return f'{stats(pg)[2]:,}'
def kwli(pg, typs=None, lim=10):
    ORD = {'主要': 0, '次要': 1, '主題字': 2}
    rs = sorted([r for r in rows if r['pg'] == pg and (not typs or r['typ'] in typs)], key=lambda r: (ORD.get(r['typ'], 3), -(r['feb'] or 0), -(r['vol'] or 0), -(r['gi'] or 0)))[:lim]
    def meta(r):
        a = []
        if r['feb'] is not None: a.append(f"2 月 {r['feb']:,}")
        if r['vol'] is not None: a.append(f"月均 {r['vol']:,}")
        if not a: a.append('KP 沒有數據')
        if r['kd']: a.append(f"KD {r['kd']}")
        if r['ad']: a.append(r['ad'])
        if r['gi']: a.append(f"GSC {r['gi']} #{r['gp']}")
        return ' · '.join(a)
    out = ''.join(f"<li>{'<mark>' + E(r['kw']) + '</mark>' if r['typ'] == '主要' else E(r['kw'])}<span>{meta(r)}</span></li>" for r in rs)
    return f'<ul class="kw">{out}</ul>'
def num(pg):
    c, a, b, g = stats(pg)
    z = lambda v: f'{v:,}' if v else '—'
    return f'<div class="num n4"><div><b>{c}</b><small>關鍵字</small></div><div><b>{z(a)}</b><small>主攻字 1 月搜尋（KP）</small></div><div><b>{z(b)}</b><small>主攻字 2 月搜尋（KP）</small></div><div><b>{z(g)}</b><small>GSC 3 個月曝光</small></div></div>'

def card(pg, status, seo, outline, notes, links):
    name, url = PAGES[pg]
    u = f'<a href="{P}{url}" target="_blank">{E(url)}</a>' if url.startswith('/') else E(url)
    s = ''.join(f'<p><small>{a}</small>{b}</p>' for a, b in seo)
    o = ''.join(f'<li>{x}</li>' for x in outline)
    nt = ''.join(f'<li>{x}</li>' for x in notes)
    ln = ''.join(f'<span class="ln">{x}</span>' for x in links)
    return f'''<div class="pc big" id="{pg}" data-pg="{pg}"><div class="ph"><b>{pg}</b><span class="st">{status}</span><a class="anc" href="#{pg}" title="複製這頁的連結">🔗</a></div>
<h3>{name}</h3><p class="u">{u}</p>{num(pg)}
<div class="two"><div><h4>建議 SEO 設定</h4><div class="seo">{s}</div><h4>主攻字</h4>{kwli(pg, ('主要', '次要', '主題字'))}</div>
<div><h4>建議內容架構</h4><ol class="out">{o}</ol><h4>注意</h4><ul class="iss">{nt}</ul></div></div>
<div class="lns">{ln}</div><button class="more" data-pg="{pg}">查看全部關鍵字 ↓</button></div>'''

LP = card('LP', '交易型｜1 月 5 日前上線', [
  ('H1', '新年到會 2027｜丁未羊年賀年套餐・團年飯及開年飯到會'),
  ('SEO Title', '新年到會 2027｜團年飯・開年飯到會套餐全港送貨｜Kitchen AO'),
  ('Meta Description', 'Kitchen AO 丁未羊年新年到會：5 至 100 人賀年套餐，團年飯、年初二開年飯及公司春茗適用，9 款賀年新菜配西班牙乳豬加配，1 月 30 日至 2 月 21 日送貨（年初一除外），宜提早預訂。'),
  ('Focus Keyword', '<mark>新年到會</mark>（副：農曆新年到會、新春到會、團年飯到會、開年飯到會）'),
  ('網址', '<code>/catering/chinese-new-year/</code>（不帶年份，每年沿用；跟 <code>/catering/christmas/</code> 同一格式）')], [
  '頁頂 150 至 300 字：2027 新年到會、5 至 100 人、送貨期 1 月 30 日至 2 月 21 日（年初一休息）及截單日（「新年到會」放首段 100 字內）',
  '新春賀年新品 9 款（蟹肉撈連去 B5，賀年菜寓意連去 B2）',
  '鎮桌加配：全隻西班牙乳豬，連去乳豬產品頁',
  '丁未賀年套餐：10 個人數（5–6 至 90–100 人）',
  '按場合選：團年飯及年初二開年飯（連 B1）／公司開工飯及春茗（連 B6、公司到會）',
  '新春送貨安排：連去送貨需知',
  '常見問題（FAQPage）：團年飯及開年飯日子、要提早多久訂、年初一有沒有送貨、可否加素食',
  '「新春派對必讀」系列導航：B1 至 B6'], [
  'KP：「新年到會」1 月 1,300、2 月 1,900，競爭 High，首頁出價 $5.72–$16.16，是本頁及 Google Ads 主力。',
  'KP：「團年飯外賣」「新年外賣」平日幾乎沒有搜尋，2 月分別升到 390 及 590，套餐列表及 FAQ 要出現「外賣」一詞。',
  'GSC 已有需求：「開年飯到會」73 曝光 #37、「新年到會」56 #47、「新年到會2026」66 #48，現時沒有專頁承接。',
  'KP：「新年到會2026」1 月 720、2 月 1,000，即是很多人連年份一起搜尋，所以 Title 及 H1 要寫「新年到會 2027」。',
  '「丁未年」11 月升到 720、「丁未羊年」170，仍在上升：放 H1 及 Meta 作主題字，不作 Focus。',
  '2027 年初一（2 月 6 日）比 2026 年（2 月 17 日）早 11 日，高峰預計提早到 1 月尾至 2 月初，LP 不可遲過 1 月 5 日。',
  '節後（送貨期 2 月 21 日完結後）：保留頁面，頁頂改為「2027 新年到會已完結」，連去現行活動，不要 301。'],
  ['← 首頁 Hero／優惠訊息條', '← B1 至 B6 CTA', '→ 新年套餐產品頁', '→ 乳豬產品頁', '→ 公司到會', '→ 送貨需知', '→ 初一十五食齋 Blog'])

PRD = card('PRD', '交易型｜10 個套餐名稱及 Meta 已定（12-30），待上線', [
  ('套餐頁 Focus', '<mark>新年到會＋人數</mark>（例如 新年到會6人）'),
  ('副 Focus', '5 至 40 人：團年飯到會＋人數、開年飯到會＋人數；48 至 100 人：春茗到會＋人數、開年飯到會＋人數'),
  ('產品名（H1）', 'AO {人數}pax 玉羊迎春．丁未賀年新春盛宴｜新年到會套餐（團年飯、開年飯、公司春茗及派對到會），10 個套餐一致'),
  ('套餐頁 SEO Title', '{人數}人新年到會套餐｜團年飯、開年飯、公司春茗及派對｜Kitchen AO（10 個一致；年份寫在 Meta Description）'),
  ('Slug', '{人數}pax-chinese-new-year-catering-set（不帶年份及生肖，明年沿用）'),
  ('賀年到會套餐分類頁', '名稱：玉羊迎春．丁未賀年新春派對到會套餐；Focus：<mark>賀年到會</mark>（副：賀年套餐、新春套餐）；網址：/product-category/chinese-new-year-catering-set/；Title：丁未賀年到會套餐 2027｜5 至 100 人賀年套餐一覽｜Kitchen AO（不用「新年到會」開頭，避免和 LP 互搶）'),
  ('乳豬子分類', '名稱：新年鎮桌加配｜原隻鴻運西班牙乳豬；網址：/product-category/chinese-new-year-catering-set/whole-suckling-pig/；Focus：新年乳豬（沒有搜尋數據，只作導覽；「乳豬外賣」留給 M0600 產品頁）'),
  ('乳豬頁 Focus', '<mark>乳豬外賣</mark>（副：乳豬到會、全隻乳豬）')], [
  '簡短說明：首句寫人數、款數及場合，再列 3 款新菜',
  '商品說明 H2：{人數}人新年到會套餐；內有餐牌、9 款新菜相片及介紹、團年飯及開年飯配搭建議（48 人或以上：開年飯、公司春茗配搭建議）',
  '延伸閱讀：LP、B1、公司到會（12 人以上）、送貨需知',
  '乳豬 M0600：Title 及首段加「乳豬外賣」「乳豬到會」，寫明須於三日前訂購'], [
  '分工：單獨的「新年到會」由 LP 負責，「團年飯」「開年飯」由 B1 負責，產品頁一定要加人數，避免互搶。「派對到會」由派對到會套餐分類負責，產品名只作場合字，不作 Focus；「新年到會」四字要相連，不可寫成「新年派對到會」。',
  'KP：加人數的字（開年飯到會6人、10人、20人）沒有搜尋數據；做法跟聖誕產品頁「聖誕到會＋人數」一致。',
  'KP：「乳豬外賣」2 月 390，首頁出價只需 $0.83–$6.42，低於「新年到會」，適合獨立廣告組。',
  '網址不帶年份；產品名及 Title 每年更新。節後設缺貨及目錄隱藏，不要轉址。'],
  ['← LP 按人數連入', '← LP 鎮桌加配', '← B1 意頭菜', '→ LP', '→ 公司到會'])
_PM = [('25081','5-6',6),('25087','8-10',10),('25088','12-16',16),('25089','18-22',20),('25090','26-30',30),('25099','35-40',40),('25142','48-54',50),('25143','63-68',65),('25146','78-85',80),('25147','90-100',100)]
PRDT = '<h2 id="prd-map">產品頁 Focus KW 對照（10 個套餐・12-30）</h2><div class="card"><div class="tw"><table><tr><th>商品 ID</th><th>人數</th><th>Focus KW</th><th>副 Focus KW</th><th>Slug</th></tr>' + ''.join(f"<tr><td>{a}</td><td>{b}</td><td><mark>新年到會{n}人</mark></td><td>{('團年飯到會%d人、開年飯到會%d人' if n <= 40 else '春茗到會%d人、開年飯到會%d人') % (n, n)}</td><td>/product/{b}pax-chinese-new-year-catering-set/</td></tr>" for a, b, n in _PM) + '</table></div></div>'

B1 = card('B1', '資訊型｜已上線｜1 月 2 日前更新', [
  ('現時 Title', '【農曆新年冷知識】2027 團年飯及開年飯：日子、寓意及意頭菜｜Kitchen AO'),
  ('建議 Title', '2027 團年飯及開年飯幾時食？菜式推介、寓意及意頭菜一覽｜Kitchen AO'),
  ('Focus Keyword', '<mark>團年飯</mark>、<mark>開年飯</mark>（副：團年飯幾時食、開年飯幾時食、團年飯菜式、團年飯寓意）'),
  ('分類', '節日攻略（現時「香港到會資訊」，同聖誕 Blog 一致改）')], [
  '沿用現有 8 節，團年飯及開年飯留在同一篇，不另開開年飯文章',
  '第 3 節改為「團年飯菜式推介及寓意」：加菜式配搭，以及自己煮、酒樓、外賣或到會的比較',
  '第 4 節改為「開年飯幾時食？年初二開年習俗及菜式推介」：加開年飯菜式',
  'FAQ 加兩條：團年飯到會要提早多久預訂、開年飯可否改期',
  'LP 上線後：「即將推出」框改連 LP；B4 上線後：習俗一節連去 B4'], [
  'KP：「團年飯」2 月 12,100、「開年飯」6,600；「開年飯幾時食」2,400、「團年飯幾時食」1,300、「團年飯菜式」1,000。主攻字 2 月合計 ' + T('B1') + '，是六篇中最多的一篇。',
  'GSC 12 月 20 至 26 日：頁面 21 click、844 曝光、#6.5；「團年飯 2027」181 曝光 #6.5，但「團年飯」#26.8、「開年飯」#25.6，所以 Title 前段要同時有「團年飯」及「開年飯」。',
  '合併的好處：沿用已收錄的網址，不會有兩篇互搶。如 1 月中仍未入前 20 名，再考慮分拆。',
  '交易字（團年飯到會、開年飯到會、外賣）不要放 Title／H1，交給 LP。',
  '英文網址 /en/blog/cny-reunion-dinner-guide/ 12 月中仍有 41 曝光，請確認有 301。'],
  ['→ LP（團年飯及開年飯到會）', '→ 乳豬產品頁', '→ 公司到會', '↔ B4 習俗及禁忌', '↔ B2 賀年食品', '→ 初一十五食齋'])

B2 = card('B2', '資訊型｜新文章｜1 月 12 日前上線', [
  ('H1', '賀年食品 2027：新年糕點、全盒、賀年菜及新春聚會食物推介'),
  ('SEO Title', '賀年食品推介 2027｜新年糕點、全盒及賀年菜寓意｜Kitchen AO'),
  ('Meta Description', '2027 賀年食品一覽：蘿蔔糕、年糕等新年糕點、全盒擺法、賀年菜及年菜寓意，附新年飲食禁忌及新春聚會食物配搭，團年飯及開年飯都適用。'),
  ('Focus Keyword', '<mark>賀年食品</mark>（副：新年糕點、農曆新年食物、新年菜、年菜）')], [
  '30 秒速覽：新年吃甚麼？一表看清（糕點／全盒／賀年菜／元宵）',
  '新年糕點：蘿蔔糕、年糕、芋頭糕、馬蹄糕（寓意＋煎法）',
  '新年全盒：放甚麼、擺法及意思',
  '賀年菜及年菜：寓意表，連去 LP 9 款新品（牛翼板、豉油雞、百花菇等）',
  '新春聚會食物：連去 LP 及單點小食',
  '元宵節及湯圓（2 月 20 日）',
  '新年飲食禁忌：一段摘要，連去 B4',
  'FAQ（FAQPage）：年初一吃甚麼、拜年帶甚麼食物'], [
  'Focus 由「新年食品」改為「賀年食品」：KP 1 月 4,400、2 月 8,100。連同新年食品（3,600）、新年全盒（3,600）、新年菜式（1,900）等，主攻字 2 月合計 ' + T('B2') + '。',
  '聖誕 B2（聖誕小食）同類做法有效：3,574 曝光 #6.8、91 click。',
  '蘿蔔糕（2 月 40,500）、年糕（27,100）量最大，但主要是食譜及外購搜尋，KD 32 至 34，做一節即可，不計入主攻字；Kitchen AO 沒有賣賀年糕點，只寫類別及做法，不寫其他品牌。',
  '盆菜不再做 H2：沒有產品，B1 已有由來一節。'],
  ['→ LP（9 款新品）', '→ 單點小食', '↔ B1 意頭菜', '↔ B3 禮盒', '↔ B4 習俗及禁忌', '↔ B5 撈起'])

B3 = card('B3', '資訊型（送禮）｜新文章｜1 月 14 日前上線', [
  ('H1', '新年送禮 2027：拜年禮物及新年禮物推薦，按對象及預算選（長輩、客戶、同事）'),
  ('SEO Title', '新年送禮 2027｜拜年禮物、新年禮物及企業賀年禮品推薦｜Kitchen AO'),
  ('Meta Description', '新年送禮送甚麼？按長輩、親戚、客戶及同事整理拜年禮物，附預算參考、送禮禁忌及拜年祝福語，並介紹企業賀年禮品訂製。'),
  ('Focus Keyword', '<mark>新年送禮</mark>（副：新年禮物、拜年禮物、賀年禮盒）'),
  ('分類', '節日攻略')], [
  '預算速查表：$200／$500／$1,000 以上',
  '按對象：長輩及父母、親戚拜年、客戶及合作伙伴、同事',
  '企業賀年禮品：大量訂製、印 logo（連去客製化紀念品訂製服務）',
  '拜年禮物禁忌（送鐘、送梨等）',
  '拜年祝福語：20 句（承接「新年祝福語」2 月 74,000）',
  'CTA：新春聚會美食（連去 LP）'], [
  '主字由「賀年禮盒」改為「新年送禮」：KP 顯示「賀年禮盒」每月平均只有 10、「新年禮盒」40；「新年送禮」2 月 3,600、「新年禮物」1,300、「拜年禮物」1,000。主攻字 2 月合計 ' + T('B3') + '。',
  '兩個工具不一致：Semrush 顯示賀年禮盒、新年禮盒各 1,300（KD 17、14），高峰卻在 8 至 10 月，與新年時間不符，所以以 KP 為準；內文仍保留「賀年禮盒」一節。',
  '與到會的關係較弱，六篇中次序排後；如時間不足可先不做。',
  '企業送禮連去「客製化紀念品訂製服務」（GSC 546 曝光 #37.9），幫該頁加內鏈。',
  '「新年祝福語」量很大，但與生意無關：只做一節，不要放 Title。',
  '不寫沒有根據的排行、不用「酒店級」；價錢寫參考價及整理日期。'],
  ['→ 客製化紀念品', '→ LP', '↔ B2'])

B4 = card('B4', '資訊型｜新文章｜1 月 8 日前上線', [
  ('H1', '新年禁忌及新年習俗 2027：年廿八至正月十五要做及避免的事'),
  ('SEO Title', '新年禁忌及習俗 2027｜初一至十五習俗、剪頭髮及拜年禁忌一覽｜Kitchen AO'),
  ('Meta Description', '2027 農曆新年習俗及禁忌一覽：由年廿八大掃除、除夕團年、年初一拜年、年初二開年到元宵，逐日整理習俗、寓意及禁忌，包括新年可否剪頭髮、掃地及洗頭。'),
  ('Focus Keyword', '<mark>新年禁忌</mark>、<mark>新年習俗</mark>（副：新年剪頭髮）'),
  ('分類', '節日攻略')], [
  '速覽表：2027 年新年日期（除夕 2 月 5 日、年初一 2 月 6 日、年初二 2 月 7 日、元宵 2 月 20 日）',
  '新年前：大掃除、辦年貨、貼揮春、剪頭髮的時間',
  '年初一至十五逐日習俗表（拜年、開年、赤口、人日、元宵）',
  '新年禁忌一覽：禁忌、傳統說法、現代做法（掃地、洗頭、剪頭髮、打爛東西、借錢）',
  '新年剪頭髮：何時剪、正月剪髮的說法（獨立一節＋FAQ）',
  '飲食習俗：團年飯、開年飯連去 B1；糕點、全盒連去 B2；撈起連去 B5',
  '拜年禮儀及利是：連去 B3',
  'FAQ（FAQPage）＋CTA 新春聚會到會（連去 LP）'], [
  'KP：「新年禁忌」2 月 4,400、「新年習俗」3,600、「新年剪頭髮」6,600；主攻字 2 月合計 ' + T('B4') + '，競爭全部 Low。',
  '「年初二」2 月 12,100、「拜年」8,100：各做一節，不作主字。',
  'KD：新年習俗 34、新年禁忌 27（12-16 數字），禁忌較易排名，Title 要同時有兩個字。',
  '習俗及禁忌屬傳統說法，要寫「傳統認為」，並引用可靠來源；不寫吉凶預測。',
  '這篇與到會關係較間接，作用是帶流量去 B1、B2 及 LP。'],
  ['↔ B1 團年飯及開年飯', '↔ B2 賀年食品', '↔ B3 拜年禮物', '↔ B5 撈起', '→ LP'])

B5 = card('B5', '資訊型｜新文章｜1 月 10 日前上線', [
  ('H1', '撈起 2027：撈起意思、材料、步驟及吉祥說話'),
  ('SEO Title', '撈起 2027｜撈起意思、材料步驟及吉祥說話一覽｜Kitchen AO'),
  ('Meta Description', '新年撈起怎樣做？整理撈起的意思及由來、材料寓意、落料次序及每一步的吉祥說話，並介紹不用魚生的蟹肉撈起，適合團年飯、開年飯及公司春茗。'),
  ('Focus Keyword', '<mark>撈起</mark>（副：魚生撈起、撈起吉祥說話、撈起材料）'),
  ('分類', '節日攻略')], [
  '速答：撈起是甚麼、甚麼時候做',
  '意思及由來（要引用可靠來源）',
  '材料及寓意表',
  '步驟及每一步的吉祥說話（可列印）',
  '魚生以外的撈起：介紹金絲銀縷蟹肉撈（稻庭烏冬、蟹肉、蟹籽），連去 LP',
  '人數及份量、公司春茗撈起安排，連去 B6',
  'FAQ（FAQPage）'], [
  'KP：「撈起」1 月 2,400、2 月 9,900，競爭 Low，配合新菜「金絲銀縷蟹肉撈」。',
  '蟹肉撈沒有魚生：Title 不要寫「魚生撈起推介」，只在內文比較。',
  '撈起意思、吉祥說話、材料、步驟未查 KP，現作內文小標題，不當作目標字。'],
  ['→ LP（蟹肉撈）', '↔ B2 賀年食品', '↔ B6 春茗'])

B6 = card('B6', '資訊型（公司）｜新文章｜1 月 15 日前上線', [
  ('H1', '春茗 2027：公司春茗日期、預算、形式及到會安排'),
  ('SEO Title', '春茗 2027｜公司春茗日期、預算、遊戲及到會安排｜Kitchen AO'),
  ('Meta Description', '2027 公司春茗攻略：春茗是甚麼、適合舉行的日期、按人數估算預算、酒樓與辦公室到會比較、春茗遊戲及流程，附預訂時間表。'),
  ('Focus Keyword', '<mark>春茗</mark>（副：公司春茗、春茗套餐、春茗遊戲）'),
  ('分類', '同公司活動到會指南一致')], [
  '春茗是甚麼、與開年飯及團拜的分別',
  '2027 春茗日期：開工後至 3 月',
  '人數及預算表（價錢待套餐公布）',
  '形式比較：酒樓、場地、辦公室到會',
  '流程、遊戲及抽獎（春茗遊戲 1、2 月各 320，KD 10）；加入撈起環節，連去 B5',
  '預訂時間表及報價，連去公司到會頁',
  'FAQ（FAQPage）'], [
  'KP：「春茗」2 月 4,400、3 月仍有 3,600，是新年大字中唯一延續到 3 月的；「公司春茗」2、3 月各 260，首頁出價 $6.89–$21.88。',
  '改變 12-16 的決定：當時春茗併入公司活動到會指南；KP 顯示量足夠獨立成篇。',
  '公司活動到會指南現時標題有「春茗」：B6 上線同日要把該字移出指南標題，內文留一段連去 B6，否則兩篇互搶。',
  '送貨期 2 月 21 日完結，之後的春茗查詢連去公司到會頁及全年套餐。'],
  ['→ 公司到會', '→ 報價查詢', '→ LP（大人數套餐）', '↔ 公司活動到會指南', '↔ B1、B5'])

CORP = card('CORP', '併入現有頁｜1 月 10 日前更新', [
  ('公司到會頁', '「年會、春茗及團年飯」分頁：加 H3「公司開年飯」「公司團年飯」及團拜到會'),
  ('公司活動到會指南', '<a href="https://aoaodelivery.com/blog/company-event-catering-guide/" target="_blank">/blog/company-event-catering-guide/</a>：加 H2「公司開年飯（開工飯）」；春茗部分縮短，連去 B6')], [
  '公司開年飯日子：開工後至元宵（2 月 20 日）；尾禡 1 月 23 日',
  '預算及人數：每位參考、30 人以上報價',
  'CTA：LP（新年到會）、報價查詢'], [
  'KP：「公司開年飯」2 月 480、競爭 Low，適合用公司到會頁做廣告落地頁；「公司團年飯」1 月 140、2 月 210，首頁出價 $10.40–$20.04。',
  '團拜到會、開工到會、公司新年到會：KP 沒有數據，只作內文字眼。',
  '「annual dinner」1,600 已由 NB1 Annual Dinner 籌備全攻略負責。'],
  ['→ LP', '→ 報價查詢', '↔ B1 開年飯', '↔ B6 春茗'])

LPEN = card('LP-EN', '交易型｜英文版｜同中文 LP 一齊上', [
  ('H1', 'Chinese New Year Catering Hong Kong 2027: Party Sets for Families and Offices'),
  ('SEO Title', 'Chinese New Year Catering Hong Kong 2027 | CNY Party Sets | Kitchen AO'),
  ('Focus Keyword', '<mark>chinese new year catering</mark>')], [
  '英文頁頂介紹（Reunion dinner 2 月 5 日、Hoi Nin dinner 2 月 7 日）', '套餐列表及乳豬', 'Office CNY lunch：連去 /en/corporate-catering-hk/', 'Delivery during CNY holidays：連去 /en/delivery/', 'FAQ'], [
  'KP：英文到會字（chinese new year catering 等）在香港每月平均只有 0 至 10 次，不要獨立開英文廣告組；頁面跟中文版同步即可。',
  'GSC：「new year catering」35 曝光 #43.9；聖誕英文 LP 排到 #11（388 曝光）。',
  'Blog 只有中文版，英文新年字全部交給這頁。'],
  ['→ /en/corporate-catering-hk/', '→ /en/delivery/'])

COREC = f'''<div class="pc" id="CORE" data-pg="CORE"><div class="ph"><b>CORE</b><span class="st">核心頁面負責</span><a class="anc" href="#CORE" title="複製這頁的連結">🔗</a></div>
<h3>到會通用字：不放新年頁</h3>{num('CORE')}<ul class="iss"><li>全年都有搜尋，由首頁、到會推介頁及人數選餐分類負責，新年頁不要搶。詳見<a href="core-pages-kw.html">核心頁面 KW 分配</a>。</li></ul>{kwli('CORE', None, 10)}<button class="more" data-pg="CORE">查看全部 ↓</button></div>'''

XC = f'''<div class="pc" id="X" data-pg="X"><div class="ph"><b>X</b><span class="st">不放</span><a class="anc" href="#X" title="複製這頁的連結">🔗</a></div>
<h3>不放：沒有產品、與到會無關、或難度太高</h3>{num('X')}<ul class="iss"><li>「盆菜」2 月 40,500、「盆菜到會」平均 1,000，但沒有盆菜產品：不做頁，並加入 Google Ads 否定關鍵字。</li><li>丁未月、丁未年五行等是命理搜尋。</li><li>新年快樂、新年好去處、新年貼圖等量大，但與到會無關，不會帶來訂單。</li><li>「lunar new year」KD 76、「chinese new year 2027」KD 50，排名難。</li></ul>{kwli('X', None, 8)}<button class="more" data-pg="X">查看全部 ↓</button></div>'''

# ---------- 架構圖 ----------
PIG = '/product/m0600-whole-spanish-style-crispy-suckling-pig-sliced-or-unsliced/'
nodes = [N('H', '首頁', '/', 'ok', '首頁'), N('LP', 'LP｜新年到會 Landing page（建議新增）', '', 'new', '場景 Landing 頁'),
 N('EN', 'LP-EN｜Chinese New Year Catering（建議新增）', '', 'new', '頁面'), N('PP', '新年套餐產品頁：10 個人數（待建立）', '', 'new', '產品頁'),
 N('PG', '全隻西班牙乳豬 M0600', PIG, 'ok', '產品頁'),
 N('B1', 'B1｜團年飯及開年飯 2027 指南（已上線，要更新）', '/blog/cny-reunion-dinner-guide/', 'old', 'Blog 文章'),
 N('B2', 'B2｜賀年食品及新年食物（新文章）', '', 'new', '計劃中'), N('B3', 'B3｜新年送禮及拜年禮物（新文章）', '', 'new', '計劃中'),
 N('B4', 'B4｜新年習俗及新年禁忌（新文章）', '', 'new', '計劃中'), N('B5', 'B5｜撈起（新文章）', '', 'new', '計劃中'), N('B6', 'B6｜公司春茗攻略（新文章）', '', 'new', '計劃中'),
 N('CG', '公司活動到會指南（春茗移去 B6）', '/blog/company-event-catering-guide/', 'old', 'Blog 文章'),
 N('V1', '公司到會（加公司開年飯）', '/corporate-catering-hk/', 'old', '服務頁'), N('GF', '客製化紀念品訂製服務', '/客製化紀念品訂製服務/', 'ok', '服務頁'),
 N('VG', '初一十五食齋懶人包', '/blog/chu-yat-sap-ng-vegetarian-guide/', 'ok', 'Blog 文章'), N('DL', '送貨需知（新春假期送貨）', '/delivery/', 'ok', '支援頁'),
 N('Q', '報價查詢', '/catering-quote-enquiry/', 'ok', '支援頁'), N('S1', '單點小食', '/product-category/a-la-carte/snacks/', 'ok', '產品分類頁')]
edges = ['H -- 首頁 banner／訊息條 --> LP', 'LP --> PP', 'LP -- 鎮桌加配 --> PG', 'PP -. "CTA：查看全部新年套餐" .-> LP',
 'B1 -. "團年飯／開年飯到會" .-> LP', 'B2 -. "9 款賀年新品" .-> LP', 'B3 -. "新春聚會美食" .-> LP', 'B4 -. "新春聚會到會" .-> LP', 'B5 -. "金絲銀縷蟹皇撈" .-> LP', 'B6 -. "大人數套餐" .-> LP',
 'B1 <-. 系列導航 .-> B4', 'B1 <-. 系列導航 .-> B2', 'B2 <-. 系列導航 .-> B3', 'B2 <-. 系列導航 .-> B5', 'B4 <-. 系列導航 .-> B2', 'B5 <-. 系列導航 .-> B6',
 'B1 -. "乳豬" .-> PG', 'B1 -. "公司開年飯" .-> V1', 'B6 -. "公司春茗到會" .-> V1', 'B6 -. "索取報價" .-> Q', 'CG -. "春茗攻略" .-> B6', 'CG -. "訂購" .-> V1', 'LP -. "公司開工飯" .-> V1', 'B3 -. "企業賀年禮品" .-> GF',
 'B1 -. "年初一食齋" .-> VG', 'LP -. "FAQ：素食" .-> VG', 'LP -. "新春假期送貨" .-> DL', 'LP -. "大型活動報價" .-> Q', 'B2 -. "派對小食" .-> S1', 'LP <-. 中英版本 .-> EN']
DIAG = mm('LR', nodes, edges)

TL = '''<h2 id="time">時間表（2027 農曆新年：2 月 6 日）</h2><div class="card"><div class="tw"><table class="pmap"><tr><th>日子</th><th>工作</th><th>原因</th></tr>
<tr class=gap><td>1 月 2 日前</td><td><b>B1</b> 更新 Title、菜式推介、開年飯菜式及 FAQ</td><td>「團年飯」2 月 12,100、「開年飯」6,600，要趕在高峰前重新收錄</td></tr>
<tr><td>1 月 5 日前</td><td><b>LP</b>（中＋英）上線；乳豬產品頁加字；首頁 Hero／訊息條換新年</td><td>交易字高峰 1 月中至 2 月初</td></tr>
<tr><td>1 月 8 日前</td><td><b>B4</b> 新年習俗及禁忌上線，B1 習俗一節連去 B4</td><td>「新年剪頭髮」2 月 6,600、「新年禁忌」4,400、「新年習俗」3,600</td></tr>
<tr><td>1 月 10 日前</td><td><b>B5</b> 撈起上線；公司到會頁及公司活動指南加「公司開年飯」</td><td>「撈起」2 月 9,900；公司開工飯多數 1 月中前落實</td></tr>
<tr><td>1 月 12 日前</td><td><b>B2</b> 賀年食品上線</td><td>「賀年食品」1 月 4,400、2 月 8,100</td></tr>
<tr><td>1 月 14 日前</td><td><b>B3</b> 新年送禮上線（時間不足可先不做）</td><td>「新年送禮」1 月 1,300、2 月 3,600；與到會關係較弱</td></tr>
<tr><td>1 月 15 日前</td><td><b>B6</b> 春茗上線，同日把「春茗」移出公司活動指南標題</td><td>「春茗」2 月 4,400、3 月 3,600，高峰較遲</td></tr>
<tr><td>1 月 23 日</td><td>尾禡：社交帖連去公司到會頁／LP</td><td>公司年尾飯日子</td></tr>
<tr><td>2 月 22 日起</td><td>節後設定：LP 保留改「已完結」、產品缺貨及隱藏、首頁連結移除；B6 保留推廣至 3 月</td><td>送貨期 2 月 21 日完結；不要 301</td></tr>
</table></div></div>'''

NODATA = [r['kw'] for r in rows if r['vol'] is None]
GKPBOX = f'''<h2 id="gkp">KP 沒有數據的字（{len(NODATA)} 個）</h2><div class="card"><p style="margin:0;font-size:14px;line-height:1.7">{len(rows)} 個字已於 12-30 全部查過，不用再查。以下的字 KP 沒有數據，只作內文字眼，不作主字或廣告字：{E('、'.join(NODATA))}</p></div>'''

CSS = open(os.path.join(HERE, 'core-kw.css'), encoding='utf-8').read() + DCSS + NAV_CSS + TOP_CSS + '''
.pc{scroll-margin-top:16px}.pc .anc{margin-left:auto;text-decoration:none;font-size:15px;opacity:.55}.pc .anc:hover{opacity:1}.pc.hit{outline:3px solid #C8A24A;outline-offset:2px}
.copied{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#1A1A1A;color:#F7CE46;padding:8px 16px;border-radius:20px;font-size:14px;z-index:9}
.pmap tr.gap td{background:#FFF8E6}
.num.n4{grid-template-columns:repeat(4,1fr);max-width:680px}@media(max-width:600px){.num.n4{grid-template-columns:1fr 1fr}}'''
JS = r'''const sel=document.getElementById('pg'),typ=document.getElementById('typ');
Object.entries(D.pages).forEach(([k,v])=>{const o=document.createElement('option');o.value=k;o.textContent=k+' '+v;sel.appendChild(o)});
[...new Set(D.rows.map(r=>r.typ))].forEach(t=>{const o=document.createElement('option');o.value=t;o.textContent=t;typ.appendChild(o)});
const f=x=>x==null||x===''?'':Number(x).toLocaleString();
const C=[['kw','關鍵字'],['pg','頁面'],['typ','角色'],['lang','語言'],['vol','KP 月均'],['jan','1 月'],['feb','2 月'],['mar','3 月'],['comp','競爭'],['bid','首頁出價 HKD'],['ad','廣告／SEO'],['sv','Semrush 月均'],['kd','KD'],['gi','GSC 曝光'],['gp','GSC 排名'],['use','用法']];
const NUM=['vol','jan','feb','mar','sv','kd','gi','gp'];let sk='feb',sd=-1,cur=[];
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

PLAN = [('B1', '已上線，要更新', '1 月 2 日前'), ('B2', '新文章', '1 月 12 日前'), ('B3', '新文章', '1 月 14 日前'), ('B4', '新文章', '1 月 8 日前'), ('B5', '新文章', '1 月 10 日前'), ('B6', '新文章', '1 月 15 日前')]
def _pr(pg):
    k = next(r for r in rows if r['pg'] == pg and r['typ'] == '主要'); c, a, b, g = stats(pg)
    return k['kw'], f"{k['jan']:,}", f"{k['feb']:,}", f'{b:,}'
SUMT = '<h2 id="blogs">Blog 編號總表（B1 至 B6）</h2><div class="card"><table class="pmap own"><tr><th>編號</th><th>文章</th><th>主字</th><th>主字 1 月</th><th>主字 2 月</th><th>主攻字合計 2 月</th><th>狀態</th><th>上線／更新</th></tr>' + ''.join('<tr><td><b><a href="#{0}">{0}</a></b></td><td>{1}</td><td><mark>{2}</mark></td><td class=n>{3}</td><td class=n>{4}</td><td class=n>{5}</td><td>{6}</td><td>{7}</td></tr>'.format(k, PAGES[k][0].split('｜', 1)[1].split('（')[0], *_pr(k), st, dt) for k, st, dt in PLAN) + '</table><p class="foot">搜尋量＝KP 2026 年 1 月及 2 月；主攻字＝主要＋次要，不計只做一節的大字（例如蘿蔔糕、年初二）。2027 年初一早了 11 日，高峰預計較去年提早。</p></div>'
DATA = json.dumps(dict(rows=rows, pages={k: v[0] for k, v in PAGES.items()}), ensure_ascii=False)
page = f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>新年 CNY KW 分配｜Kitchen AO</title><style>{CSS}</style></head><body>
{top_html('新年')}
<header><h1>🧧 農曆新年（CNY）：架構圖＋KW 分配</h1>
<p>資料：KP 174 字（香港，2025-12 至 2026-11，匯出 12-30）、Semrush HK（12-30）、GSC（9-14 至 12-14；B1 另有 12-20 至 12-26）｜<b>2026-12-30 更新：</b>合併兩個關鍵字清單，Blog 定為 B1 至 B6｜2027 年團年飯 2 月 5 日、年初一 2 月 6 日、開年飯 2 月 7 日、元宵 2 月 20 日</p></header>
<div class="wrap">
{DSEC(DIAG, "架構圖（新年）", "12-30 更新：開年飯留在 B1；加入 B4 新年習俗及禁忌、B5 撈起、B6 公司春茗及乳豬產品頁。")}
{SUMT}
<div class="rule"><b>分工：</b>訂購字（新年到會、團年飯到會／外賣、開年飯到會、新年外賣）全部交給 <b>LP</b>；資訊字分給 <b>B1 至 B6</b>，每個字只屬一頁；公司開年飯交給<b>公司到會頁</b>；乳豬字交給<b>乳豬產品頁</b>；英文字交給 <b>LP-EN</b>。六篇 Blog 用「新春派對必讀」系列導航互連，CTA 去 LP（B6 主要去公司到會頁）。<br><b>與 12-16 初版的分別：</b>①開年飯維持與團年飯同一篇（B1），B4 改為新年習俗及新年禁忌；②「春茗」由公司活動指南分拆成 B6；③新增 B5 撈起；④B2 主字由「新年食品」改為「賀年食品」；⑤B3 主字由「賀年禮盒」改為「新年送禮」；⑥盆菜字全部移到「不放」。B1、B2、B3 編號不變。</div>
<h2>頁面分配</h2><div class="grid1">{LP}{B1}{B2}{B3}{B4}{B5}{B6}{CORP}{PRD}{LPEN}</div>{PRDT}
<div class="grid">{COREC}{XC}</div>
{TL}
{GKPBOX}
<h2 id="all">全部關鍵字</h2><div class="card">
<div class="tools"><select id="pg"><option value="">全部頁面</option></select><select id="typ"><option value="">全部角色</option></select><input id="q" placeholder="搜尋關鍵字"><span id="cnt"></span><button class="dl" id="dl">⬇ 下載 CSV</button></div>
<div class="tw"><table id="tb"></table></div>
<p class="foot">KP 月均＝2025-12 至 2026-11 平均；1 至 3 月＝KP 2026 年該月搜尋；競爭及出價＝KP；Semrush 月均＝12-30 查詢，空白＝Semrush 沒有資料；KD＝Semrush 12-30，沒有新值時用 12-16；廣告／SEO：P1＝廣告主力、P2＝廣告次要、SEO＝用內容承接；GSC＝9-14 至 12-14 曝光／平均排名。</p></div>
</div>
<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script>try{{mermaid.initialize({{startOnLoad:true,securityLevel:'loose',flowchart:{{htmlLabels:true,curve:'basis'}}}});}}catch(e){{}}const D={DATA};{JS}</script>{NAV_JS}</body></html>'''
open(os.path.join(HERE, 'cny-kw.html'), 'w', encoding='utf-8').write(page)
print('rows', len(rows))
for pg in PAGES: print(pg, stats(pg))
