# -*- coding: utf-8 -*-
"""聖誕 KW 分配頁（Seasonal › 聖誕節）
資料：xmas-kw-sources.json（GKP 香港 2025-10 至 2026-09）、core-kw-sources.json（Semrush 10-23、GSC 10-08）
輸出：xmas-kw.html
"""
import json, re, html, os
from diag_embed import section as DSEC, from_index, CSS as DCSS, nav_html, NAV_CSS, NAV_JS, top_html, TOP_CSS
HERE = os.path.dirname(os.path.abspath(__file__))
X = json.load(open(os.path.join(HERE, 'xmas-kw-sources.json'), encoding='utf-8'))
C = json.load(open(os.path.join(HERE, 'core-kw-sources.json'), encoding='utf-8'))
n = lambda k: re.sub(r'\s+', '', k).lower()
GKP = {n(r['kw']): r for r in X['rows']}
NEW = json.load(open(os.path.join(HERE, 'xmas-gkp-2026-10-31.json'), encoding='utf-8'))   # Xmas (2).xlsx，GKP 2026-10-31
for _k, _v in NEW.items():
    GKP[_k] = dict(kw=_v['kw'], vol=_v['vol'], m3=_v['m3'], nov=_v['nov'], dec=_v['dec'], new=False, gsc=_v.get('src') == 'GSC')
for _k, _v in json.load(open(os.path.join(HERE, 'xmas-gkp-b3-2026-12-05.json'), encoding='utf-8')).items():   # Xmas (5).xlsx GKP row 2608+（B5 酒店到會）
    GKP[_k] = dict(kw=_v['kw'], vol=_v['vol'], m3=_v['m3'], nov=_v['nov'], dec=_v['dec'], new=False, gsc=False)
def _m3(x):
    try: return float(str(x).replace('%','').replace(',',''))/100
    except: return None
GIFT = json.load(open(os.path.join(HERE, 'xmas-gkp-gift-2026-12-13.json'), encoding='utf-8'))   # Xmas 試算表 GKP master list 禮物 cluster＋三大商戶 kw（12-13）
for _k, _v in GIFT.items():
    GKP.setdefault(_k, dict(kw=_v['kw'], vol=_v['vol'], m3=_m3(_v['m3']), nov=_v['nov'], dec=_v['dec'], new=False, gsc=False))
SEM, GSC = C['semrush'], C['gsc']
P = 'https://aoaodelivery.com'
E = html.escape

PAGES = {
 'LP':    ('聖誕到會 Landing page（中文）', '/catering/christmas/（11-19 已上線）'),
 'LP-EN': ('聖誕到會 Landing page（英文）', '/en/catering/christmas/（11-19 已上線）'),
 'OLD':   ('舊 Blog：聖誕到會（12-04 已 301 去 LP）', '/blog/christmas-catering-hong-kong/（12-04 中文 Rank Math 301；英文 WPCode 301 去英文 LP）'),
 'B2':    ('Blog 2｜香港人聖誕餐點準備？聖誕小食及派對食物推介', '/blog/christmas-food-hong-kong/（12-04 已上線）'),
 'B5':    ('Blog 5｜酒店到會 2026：10 間酒店聖誕火雞訂購及派對套餐比較', '建議新增：/blog/hotel-christmas-turkey-hong-kong/'),
 'B3':    ('Blog 3｜聖誕禮物推薦 2026：按對象及預算選禮（情侶、家人、朋友、同事）', '建議新增：/blog/christmas-gift-ideas-hong-kong/'),
 'B4':    ('Blog 4｜聖誕交換禮物推薦：$100 至 $500 實用之選（MUJI、IKEA、LOG-ON、Donki）', '建議新增：/blog/christmas-gift-exchange-ideas/'),
 'SER':   ('三個系列子分類（牛翼板肉／原隻黃油雞／開箱雙寶）', '父分類 /product-category/christmas-party-catering-set/ 之下（已上線）'),
 'PRD':   ('16 個聖誕套餐產品頁', '/product/{人數}pax-christmas-set-{系列}/（11-29 檢查：16 頁全部上線、可收錄）'),
 'ADD':   ('聖誕神秘單品分類＋聖誕樹芝士火腿拼盤（11-29 新增）', '建議網址：/product-category/christmas-party-catering-set/christmas-add-ons/ 及 /product/christmas-tree-cold-cut-cheese-platter/'),
 'X':     ('不放', ''),
}

R = []
def add(pg, typ, kws, lang='中', use=''):
    for k in kws: R.append(dict(kw=k, pg=pg, typ=typ, lang=lang, use=use))

# ---------- 聖誕神秘單品（11-29 新增）----------
add('ADD', '主要', ['聖誕小食到會'], use='分類 Focus：Rank Math Title／分類描述首句')
add('ADD', '主要', ['芝士拼盤'], use='產品 Focus：聖誕樹芝士火腿拼盤 SEO Title／簡短說明首句')
add('ADD', '次要', ['聖誕拼盤', '冷肉拼盤', '芝士火腿拼盤', '聖誕食物到會'], use='產品及分類 Meta／商品說明 H2')
add('ADD', '長尾', ['風乾火腿拼盤', '聖誕樹拼盤', '聖誕派對拼盤', 'charcuterie board'], use='商品說明內文（風乾火腿、聖誕樹造型、英文名）')

# ---------- Landing page（交易型）----------
add('LP', '主要', ['聖誕到會'], use='H1／Title／頁頂首段')
add('LP', '次要', ['聖誕大餐', '聖誕外賣', '聖誕套餐', '聖誕大餐到會', '聖誕到會套餐', '聖誕派對到會', '公司聖誕派對到會'], use='頁頂內容／H2／Meta')
add('PRD', '主要', ['聖誕到會6人', '聖誕到會4人'], use='5-6 人寶藏箱 Focus／Title（產品頁負責人數長尾，LP 只連過去）')
add('PRD', '次要', ['聖誕到會10人', '聖誕到會16人', '聖誕到會20人', '聖誕到會30人', '聖誕到會40人', '聖誕到會50人', '聖誕到會65人', '聖誕到會80人', '聖誕到會100人'], use='寶藏箱及開箱雙寶各人數的 Focus（GKP 未有數字，跟「聖誕到會4人／6人」格式）')
add('PRD', '次要', ['聖誕套餐6人', '聖誕套餐10人', '聖誕套餐16人', '聖誕套餐20人', '聖誕套餐30人', '聖誕套餐40人'], use='原隻黃油雞套餐各人數的 Focus（和寶藏箱分開，避免同人數兩頁互搶）')
add('PRD', '長尾', ['聖誕外賣套餐', '聖誕家庭聚餐食物', '聖誕派對外賣', '屋企聖誕派對食物', '公司聖誕派對食物', '公司聖誕聚餐食物', '聖誕派對餐飲預訂'], use='按人數放入簡短說明首句及 Meta 的場合字（不作 Focus）')
add('PRD', '產品字', ['牛翼板肉', '美國牛翼板肉', '座布團', '羽下肉', 'chuck flap', '煙燻牛肉', '南乳燒雞', '黃油雞', '原隻燒雞', '龍蝦煲仔飯', '布袋芝士', '玫瑰醬意大利飯', '石榴沙律', '栗子酥盒'], use='商品說明逐道菜的 H3 及內文（競爭低，只有我們有完整介紹）')
add('SER', '主要', ['牛翼板肉聖誕套餐', '聖誕燒雞套餐', '大型聖誕派對到會'], use='三個子分類各自的 H1／Title（牛翼板肉／原隻黃油雞／開箱雙寶）')
add('LP', '長尾', ['聖誕到會2人', '聖誕二人餐外賣', '一人聖誕餐'], use='按人數篩選區（4 人、6 人等連去對應產品頁）')
add('LP', '長尾', ['聖誕外賣到會', '聖誕餐到會', '聖誕到會外賣', '聖誕套餐到會', '聖誕party到會', 'christmas到會', 'christmasparty到會', 'xmas到會', '到會聖誕', '聖誕小食到會', '聖誕美食到會', '聖誕食物到會', '聖誕到會餐盒', '聖誕便當到會', '聖誕外賣下午茶', '聖誕海鮮到會', '聖誕套餐 2026'], use='頁頂內容／產品描述／FAQ 自然出現')
add('LP', '長尾', ['聖誕大餐外賣', '聖誕大餐外送', '聖誕素食餐'], use='頁頂內容／FAQ')
# 12-05：火雞訂購字由 LP 移去 B5（Kitchen AO 冇賣火雞，LP 無法真實回應；B5 以酒店火雞清單承接）
add('LP-EN', '主要', ['christmas catering hong kong'], lang='EN', use='EN H1／Title')
add('LP-EN', '次要', ['christmas catering', 'xmas catering', 'xmas party catering', 'xmas lunch'], lang='EN', use='EN 頁頂內容／Meta')
add('LP-EN', '長尾', ['turkey hk', 'roast turkey hong kong', 'turkey catering hong kong', 'order turkey online', 'christmas bbq menu'], lang='EN', use='EN 產品名／FAQ')
# ---------- 舊 Blog 1 已併入 Landing page（301）----------
add('LP', '次要', ['聖誕節到會', '聖誕到會推介', '聖誕到會餐單'], use='H2「聖誕到會推介：按場合揀套餐」／套餐餐單（由舊 Blog 1 併入）')
# ---------- B5 酒店到會（12-05 新增；Excel「Blog KW 重整」B5＋GKP row 2608-2633）----------
add('B5', '主要', ['酒店到會'], use='Title／H1／首段 100 字內（Title 以「酒店到會」開頭，唔好以「到會推介」開頭，避免同 REC 到會推介頁互搶）')
add('B5', '次要', ['聖誕火雞訂購', '酒店聖誕到會', '聖誕到會酒店', '聖誕酒店到會'], use='H2「聖誕火雞訂購：6 間酒店原隻火雞」／H2「聖誕酒店到會：4 間派對套餐」／Meta')
add('B5', '長尾', ['酒店到會推介'], use='開場第二段及比較表標題各一次（不放 Title 開頭）')
add('B5', '長尾', ['聖誕火雞外賣', '聖誕火雞套餐', '酒店火雞', '酒店聖誕套餐', '酒店聖誕外賣', '聖誕酒店外賣', '聖誕外賣酒店', '火雞訂購', '訂火雞', '聖誕火雞到會', '聖誕到會火雞', '火雞到會', '火雞餐'], use='比較表欄名／H3／FAQ（由 LP 及 B2 移入）')
add('B5', '酒店字', ['港島香格里拉聖誕', '帝苑酒店聖誕', 'hotelicon聖誕', 'rosewood聖誕', '文華東方火雞', '文華東方酒店火雞', '君悅聖誕', '君悅酒店聖誕', '君悅酒店火雞', 'ritzcarlton聖誕', '黃金海岸酒店聖誕', '海洋公園酒店聖誕'], use='各酒店 H3（酒店全名＋聖誕／火雞）；未有介紹的酒店（君悅、Ritz-Carlton、黃金海岸、海洋公園）唔好硬塞')

# ---------- B3 聖誕禮物推薦／B4 交換禮物（12-13 新增；Xmas 試算表 GKP master list 禮物 cluster）----------
add('B3', '主要', ['聖誕禮物推薦', '聖誕禮物'], use='Title 以「聖誕禮物推薦」開頭；H1／首段 100 字內同時出現「聖誕禮物」')
add('B3', '次要', ['聖誕節禮物', '聖誕禮物女生', '聖誕禮物男生', '聖誕節禮物排行', '聖誕禮物實用', '實用聖誕禮物', '聖誕小禮物', '男朋友聖誕禮物', '聖誕禮物女朋友', '男士聖誕禮物', '聖誕禮物推介'],
    use='H2／H3：按對象（女生、男生、男朋友、女朋友、男士）、按預算、實用排行；Meta')
add('B3', '長尾', ['$150聖誕禮物推介', '$200聖誕禮物', '200蚊禮物', '$300聖誕禮物', '$500聖誕禮物', '$1000聖誕禮物'], use='H2「按預算選聖誕禮物」表格及 H3')
add('B4', '主要', ['交換禮物', '聖誕交換禮物推薦'], use='Title／H1／首段（Title 以「聖誕交換禮物推薦」開頭）')
add('B4', '次要', ['聖誕交換禮物', '交換禮物推薦', '交換禮物排行榜', '交換禮物最想收到', '聖誕禮物交換禮物', '聖誕節交換禮物', 'logon聖誕禮物', 'muji聖誕禮物', 'donki聖誕禮物', '伏禮物'],
    use='H2：最想收到／排行榜、按商戶（LOG-ON、MUJI、Donki、IKEA）、避雷（伏禮物）')
add('B4', '長尾', ['交換禮物伏', '聖誕交換禮物搞笑', '聖誕交換禮物伏', '最實用的交換禮物', '聖誕禮物交換200元', '聖誕交換禮物推薦200元', '$300交換禮物', '100蚊交換禮物', '$200交換禮物', '$100交換禮物', '學生交換禮物', '地獄交換禮物', '公司交換禮物', '同事聖誕交換禮物', 'logon禮物', '無印聖誕禮物', '禮物盒muji'],
    use='預算速查表（$100／$200／$300／$500）、搞笑及避雷、公司交換禮物段落（連去公司到會）')
_used = {n(k) for r in R for k in [r['kw']]}
def _top(pred, lim):
    xs = sorted([v for k, v in GIFT.items() if pred(v) and n(v['kw']) not in _used], key=lambda v: -v['dec'])[:lim]
    for v in xs: _used.add(n(v['kw']))
    return [v['kw'] for v in xs]
add('B3', '長尾', _top(lambda v: '交換' not in str(v['cl']) and v['cl'] != '三大商戶' and not any(b in v['kw'].lower() for b in ['logon','log on','muji','無印','donki','驚安']) and 'sub' in v and '語意不明' not in str(v['sub']), 70), use='各對象 H3／產品段落／FAQ（自動按 12 月搜尋量列出，選用自然句子）')
add('B4', '長尾', _top(lambda v: '交換' in str(v['cl']) or v['cl'] == '三大商戶' or any(b in v['kw'].lower() for b in ['logon','muji','無印','donki']), 50), use='商戶 H2／產品 H3／FAQ（自動按 12 月搜尋量列出）')
# ---------- Blog 2（新文章：資訊型）----------
add('B2', '次要', ['聖誕前菜', '聖誕派對前菜'], use='H2「聖誕前菜及小食」＋Kitchen AO 餐牌「聖誕前菜」分類（11-17 新增；GKP 未有數字，下次查詢）')
add('B2', '長尾', ['partyroom聖誕食物', 'party room聖誕到會', 'party room到會', '聖誕派對場地食物', '學校聖誕派對食物', '教會聖誕聯歡食物', '戶外聖誕派對食物', '聖誕船河食物'], use='H2「不同場地的聖誕派對到會安排」（Party Room、辦公室、家中、學校教會機構、會所天台戶外、船河）；GKP 未有數字，下次查詢')
add('B2', '主要', ['聖誕小食'], use='Title／H1／首段（H1 以「香港人聖誕餐吃甚麼？」開頭）')
add('B2', '次要', ['聖誕餐', '聖誕派對食物', '聖誕派對小食', '聖誕party小食', 'christmasparty食物', '聖誕晚餐', '聖誕大餐吃什麼'], use='H1／30 秒速覽／H2「香港人聖誕餐的 5 個場景」')
add('B2', '次要', ['聖誕大餐食譜', '聖誕火雞', '聖誕小食diy', '簡易聖誕小食'], use='H2「在家吃聖誕大餐：自己煮還是訂到會？」／H2「簡易聖誕小食」')
add('B2', '長尾', ['聖誕大餐自己煮', '聖誕小食食譜', '聖誕派對小食食譜', '聖誕簡易小食', '聖誕健康小食', '聖誕大餐食物', '港式聖誕大餐', '茶餐廳聖誕大餐', '聖誕節火雞', '火雞聖誕', '聖誕火雞餐', '聖誕食火雞', '火雞聖誕大餐', '聖誕火雞大餐', '聖誕大餐火雞', '聖誕節火雞大餐', '火雞自助餐', '聖誕火雞餐廳'], use='H3／FAQ（火雞夠幾多人吃、自家煮還是訂到會）')
add('B2', '次要', ['火雞', '薑餅人', '聖誕蛋糕', '聖誕曲奇', '聖誕甜品', '薑餅屋', '聖誕朱古力'], use='H2「聖誕主菜」／H2「聖誕甜品」／FAQ（火雞夠幾多人吃）')
add('B2', '長尾', ['聖誕食品', '聖誕節美食', '聖誕節菜式', '聖誕糖果', '拐杖糖', '聖誕布甸', '樹幹蛋糕', '聖誕冬甩', '聖誕馬卡龍', '聖誕杯子蛋糕', '聖誕泡芙', '聖誕可麗露', '聖誕布朗尼', '聖誕雪人蛋糕', '意大利聖誕麵包', '史多倫麵包', '肉餡餅', '簡單聖誕甜品', '糖霜曲奇', '薑餅曲奇', '聖誕軟餐'], use='H3／經典聖誕食物表')
add('B2', '長尾', ['panettone', 'gingerbread man', 'gingerbread house', 'christmas cake', 'candy cane', 'mince pie', 'christmas cookies', 'stollen', 'christmas dessert', 'yule log cake'], lang='EN', use='中文 Blog 內以括號寫英文名，例如「意大利聖誕麵包（Panettone）」（Blog 沒有英文版）')
PARTY = ['瑞士雞翼', '蜜汁雞翼', '烤雞翼', '水牛城雞翼', '薯角', '菠蘿腸仔', '迷你漢堡', '一口漢堡', 'sliders', '炸蝦多士', '一口多士', '沙嗲牛肉串', '沙嗲雞肉串', '照燒雞肉串',
         '凱撒沙律', '薯仔沙律', '雜果沙律', '蝦沙律', '蔬菜條沙律', 'popcorn chicken', '爆谷雞', '炸雞粒', '墨西哥脆片', '煙三文魚卷', '煙三文魚脆餅', '泡芙塔',
         '芝士條', '炸蟹鉗', '椒鹽蝦', '椒鹽魷魚', '炸魷魚圈', '炸洋蔥圈', '炸廣島蠔', '炸莫札瑞拉芝士', '笑臉薯餅', '芝士肉丸', '瑞典肉丸', '黑椒牛柳粒', '蒜蓉牛柳粒',
         '蛋沙律三文治', '吞拿魚三文治', '一口三文治', '碎蛋牛角包', '迷你牛角包', '迷你熱狗', '香腸卷', 'sausage rolls', 'pigs in blankets', '煙肉包腸仔', '迷你鹹批', 'quiche',
         '蜜瓜火腿', '風乾火腿拼盤', '冷肉拼盤', 'charcuterie board', '芝士拼盤', '忌廉芝士餅乾', 'bruschetta', '法式麵包脆片', '焗青口', 'prawn cocktail', '雞尾酒蝦', '鮮蝦杯',
         '煙肉卷帶子', 'bacon wrapped scallops', '水果串', '焗棉花糖', 'brownie', '布朗尼', '心太軟', '熔岩朱古力蛋糕', '松露朱古力', '蘋果批', '肉桂卷']
for k in PARTY:
    add('B2', '搵食工具食物', [k], lang='EN' if re.match(r'^[a-z ]+$', k) else '中', use='搵食工具卡片及「聖誕小食推介」清單，有售的連去產品頁')
# ---------- 不放 ----------
add('X', '不放', ['canapes'], lang='EN', use='已分配給商務活動頁（canapés）')
add('X', '不放', ['感恩節火雞訂購', '聖誕event'], use='和聖誕到會無關')
# 12-14：「聖誕派對必讀」定位，原本「不放」的禮物／遊戲字改分配到 B3、B4
add('B4', '次要', ['聖誕遊戲', '聖誕party遊戲', '聖誕派對遊戲', '聖誕聯歡會遊戲', '聖誕集體遊戲', '聖誕抽獎禮物'], use='H2「聖誕派對交換禮物玩法及遊戲：5 個 Party Game」及 FAQ「公司聖誕抽獎禮物」')
add('B4', '長尾', ['聖誕partygame', '聖誕小遊戲', '聖誕節遊戲大人', '公司聖誕抽獎禮物', '聖誕禮物公司抽獎', '公司聖誕交換禮物'], use='遊戲段落內文及 FAQ')
add('B3', '次要', ['聖誕禮物公司', '公司聖誕禮物', '聖誕公司禮物'], use='H3「工作客戶、伙伴及公司聖誕禮物」')
add('B3', '長尾', ['聖誕party禮物', '聖誕派對禮物'], use='H3「去朋友家聖誕派對，帶甚麼禮物做手信？」')
add('X', '不放', ['大快活聖誕到會', '聖誕到會大快活', 'delifrance聖誕到會', 'delifrance聖誕套餐', '意粉屋聖誕到會', '銀杏館聖誕到會', 'spaghettihouse聖誕到會', '一田聖誕到會', '太興聖誕到會', '大家樂聖誕火雞', '大快活聖誕火雞'], use='對手品牌字，不寫品牌名、不放連結')
add('X', '不放', [r['kw'] for r in X['rows'] if r.get('brand')], use='對手品牌字，不寫品牌名、不放連結')

# Kitchen AO 有售的相關產品
PROD = {
 '瑞士雞翼': ('蜜蜜燒雞翼配脆薯角', '/product/a0500-honey-glazed-chicken-wings-w-potato-wedges/'),
 '蜜汁雞翼': ('蜜蜜燒雞翼配脆薯角', '/product/a0500-honey-glazed-chicken-wings-w-potato-wedges/'),
 '烤雞翼': ('蜜蜜燒雞翼配脆薯角', '/product/a0500-honey-glazed-chicken-wings-w-potato-wedges/'),
 '薯角': ('蜜蜜燒雞翼配脆薯角', '/product/a0500-honey-glazed-chicken-wings-w-potato-wedges/'),
 '菠蘿腸仔': ('甜甜鮮茄菠蘿焗芝士腸', '/product/a1120-baked-cheese-sausage-with-fresh-tomato-pineapple-sauce-2-pounds/'),
 '迷你漢堡': ('迷你芝士手打豬肉牛肉漢堡', '/product/a0700-handmade-mini-cheeseburger/'),
 '一口漢堡': ('迷你芝士手打豬肉牛肉漢堡', '/product/a0700-handmade-mini-cheeseburger/'),
 'sliders': ('迷你芝士手打豬肉牛肉漢堡', '/product/a0700-handmade-mini-cheeseburger/'),
 '炸蝦多士': ('懷舊芝麻蝦滑多士', '/product/a3400-deep-fried-sesame-shrimp-toast-with-thai-sauce/'),
 '一口多士': ('懷舊芝麻蝦滑多士', '/product/a3400-deep-fried-sesame-shrimp-toast-with-thai-sauce/'),
 '沙嗲牛肉串': ('香烤沙嗲串燒（豬雞）', '/product/a0200-grilled-satay-skewer-pork-and-chicken/'),
 '沙嗲雞肉串': ('香烤沙嗲串燒（豬雞）', '/product/a0200-grilled-satay-skewer-pork-and-chicken/'),
 '凱撒沙律': ('油香煙三文魚凱撒沙律', '/product/s0300-smoked-salmon-caesar-salad/'),
 '蝦沙律': ('千島汁大蝦蜜桃沙律', '/product/shrimp-and-peach-salad-in-thousand-island-dressing/'),
 'popcorn chicken': ('台式九層塔鹽酥雞', '/product/a2800-crispy-basil-chicken-dice/'),
 '爆谷雞': ('台式九層塔鹽酥雞', '/product/a2800-crispy-basil-chicken-dice/'),
 '炸雞粒': ('台式九層塔鹽酥雞', '/product/a2800-crispy-basil-chicken-dice/'),
 '墨西哥脆片': ('芝士粟米片配三色醬', '/product/a3100-cheese-nachos-with-flavorful-three-colour-salsa/'),
 '煙三文魚卷': ('煙三文魚卷牛油果醬法包多士', '/product/c1001-煙三文魚卷牛油果醬法包多士-1件/'),
 '泡芙塔': ('珍珠泡芙', '/product/d05-pearl-sugar-puffs-10pic/'),
 '聖誕泡芙': ('珍珠泡芙', '/product/d05-pearl-sugar-puffs-10pic/'),
 '聖誕馬卡龍': ('法式七彩馬卡龍', '/product/d01-french-colorful-macarons-10-pieces/'),
 '炸洋蔥圈': ('日式雞皮餃子配洋蔥圈', '/product/a1600-japanese-chicken-skin-dumplings-with-crispy-onion-rings/'),
}

rows, seen = [], set()
for r in R:
    k = n(r['kw'])
    if k in seen: continue
    seen.add(k)
    g = GKP.get(k) or {}
    s = SEM.get(k) or {}
    gs = GSC.get(k)
    pr = PROD.get(r['kw'])
    src = []
    if g: src.append('GKP' + ('（Ads 搜尋字新增）' if g.get('new') else '') + ('（GSC 有曝光）' if g.get('gsc') else ''))
    if s: src.append('Semrush')
    if gs: src.append('GSC')
    rows.append(dict(kw=r['kw'], pg=r['pg'], typ=r['typ'], lang=r['lang'], use=r['use'],
        vol=int(g['vol']) if g.get('vol') is not None else (s.get('vol') or None),
        nov=int(g['nov']) if g.get('nov') is not None else None, dec=int(g['dec']) if g.get('dec') is not None else None, m3=round(g['m3'] * 100) if g.get('m3') is not None else None,
        gi=gs[1] if gs else None, gp=round(gs[2], 1) if gs and gs[2] else None,
        prod=pr[0] if pr else '', purl=P + pr[1] if pr else '', src='、'.join(src) or '—'))

def stats(pg):
    rs = [r for r in rows if r['pg'] == pg]
    return len(rs), sum(r['vol'] or 0 for r in rs), sum(r['dec'] or 0 for r in rs)

def kwli(pg, typs=None, lim=8):
    ORD = {'主要': 0, '次要': 1}
    rs = sorted([r for r in rows if r['pg'] == pg and (not typs or r['typ'] in typs)], key=lambda r: (ORD.get(r['typ'], 2), -(r['dec'] or r['vol'] or 0)))[:lim]
    out = ''.join(f"<li>{'<mark>' + E(r['kw']) + '</mark>' if r['typ'] == '主要' else E(r['kw'])}<span>{'Vol ' + format(r['vol'], ',') if r['vol'] else '待 KP'}{' · 12 月 ' + format(r['dec'], ',') if r['dec'] else ''}</span></li>" for r in rs)
    return f'<ul class="kw">{out}</ul>'

def num(pg):
    c, v, d = stats(pg)
    return f'<div class="num"><div><b>{c}</b><small>關鍵字</small></div><div><b>{int(v):,}</b><small>平均月搜合計</small></div><div><b>{int(d):,}</b><small>2025 年 12 月搜尋合計</small></div></div>'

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

LP = card('LP', '交易型｜11 月 10 日前上線', [
  ('H1', '聖誕到會套餐 2026｜聖誕大餐外賣・公司及家庭聖誕派對到會'),
  ('SEO Title', '聖誕到會 2026｜聖誕大餐外賣・聖誕派對套餐全港送貨｜Kitchen AO'),
  ('Meta Description', 'Kitchen AO 2026 聖誕到會套餐，適合公司聖誕派對及家庭聚會，按人數選擇，全港送貨。平安夜及聖誕節送貨時段有限，建議提早預訂。'),
  ('Focus Keyword', '<mark>聖誕到會</mark>（副：聖誕大餐、聖誕外賣、聖誕套餐）')], [
  '頁頂 150 至 300 字：聖誕到會套餐 2026、適合人數、截單日期及送貨時段（「聖誕到會」放在首段 100 字內）',
  '聖誕到會推介：按場合揀套餐（公司、家庭、小朋友、素食），承接舊 Blog 1 的「聖誕到會推介」「聖誕節到會」',
  '按人數揀聖誕套餐對照表（5 至 100 人，包括範圍之間的人數，例如 23 至 25 人：選 26-30 人套餐，或 18-22 人套餐加配單點），每行連去對應產品頁（詳見下方「LP 按人數揀套餐對照」）',
  '聖誕套餐列表（產品分類本身），每個套餐寫明人數、每位價錢及菜式',
  '聖誕小食加配：連去單點小食、甜品及 Blog 2 搵食工具',
  '公司聖誕派對到會：連去公司到會頁',
  '平安夜及聖誕節送貨安排、截單日期：連去送貨需知',
  '常見問題（FAQPage schema）：要提早幾多預訂、平安夜可否送貨、有沒有火雞、可否加素食、「10 人／20 人聖誕派對應揀哪個套餐？」'], [
  '用產品分類頁做 Landing page（類似萬聖節狂嘩套餐分類），網址不帶年份，每年沿用。上線當日把舊 Blog「聖誕到會」301 轉到這頁。',
  'GKP 10-31：「聖誕到會」平均月搜 1,000，2025 年 11 月 3,600、12 月 8,100；「聖誕外賣」及「聖誕派對食物」12 月各 1,300；「聖誕套餐」12 月 880。11 月起急升，所以要 11 月 10 日前上線。',
  '對手做法（只作參考，頁面不寫品牌）：連鎖快餐及餐廳聖誕套餐約每位 HK$70 至 200，套餐按人數由 2 至 35 人；常見賣點是早鳥折扣（12 月中前預訂）、原隻燒火雞、滿額送贈品及熱食送到樓下。Kitchen AO 可突出食物質素、按人數配搭及全港送貨。',
  '只寫真實資料：2026 聖誕套餐、價錢、截單日期、早鳥優惠及火雞（如有）。'],
  ['← Blog 2 搵食工具', '← 舊 Blog 301', '→ 公司到會', '→ 送貨需知', '→ 報價查詢'])
LPEN = card('LP-EN', '交易型｜英文版', [
  ('H1', 'Christmas Catering Hong Kong 2026: Party Sets for Offices and Families'),
  ('SEO Title', 'Christmas Catering Hong Kong 2026 | Xmas Party Sets | Kitchen AO'),
  ('Meta Description', 'Kitchen AO Christmas catering sets for office parties and family gatherings, by number of guests, with delivery across Hong Kong. Book early for Christmas Eve and Christmas Day.'),
  ('Focus Keyword', '<mark>christmas catering hong kong</mark>（副：xmas catering、xmas party catering）')], [
  '英文頁頂介紹（用 English SEO 方格及 English H1 欄）',
  '聖誕套餐列表',
  'Office Christmas party catering：連去 /en/corporate-catering-hk/',
  'Christmas Eve and Christmas Day delivery：連去 /en/delivery/',
  'FAQ'], [
  'Blog 只有中文版，所有英文聖誕字由這頁負責。',
  '「christmas catering」12 月 590 搜尋量；Kama 第 11 名、Bear 第 18 名。'],
  ['→ /en/corporate-catering-hk/', '→ /en/delivery/'])
B2 = card('B2', '資訊型＋搵食工具｜新文章｜11 月中前上線', [
  ('H1', '香港人聖誕餐吃甚麼？2026 聖誕小食、派對食物及聖誕甜品推介（附搵食工具）'),
  ('SEO Title', '聖誕小食推介 2026｜香港人聖誕餐吃甚麼？派對食物搵食工具｜Kitchen AO'),
  ('Meta Description', '香港人聖誕餐吃甚麼？2026 聖誕小食、派對食物、火雞及聖誕甜品一次看，用搵食工具按人數、預算及口味篩選，附簡易聖誕小食做法及預訂貼士。'),
  ('Focus Keyword', '<mark>聖誕小食</mark>（副：聖誕餐、聖誕派對食物、火雞）')], [
  '30 秒速覽：香港人聖誕餐吃甚麼？50 字直接答案＋表（場景／常見食物／人數／預算／提早幾多預訂）',
  '🔍 聖誕食物搵食工具：按類別（小食／主菜／甜品／飲品）、人數、預算、素食、小朋友篩選，有售的連去產品頁',
  '聖誕小食推介：鹹點及 Finger Food（瑞士雞翼、迷你漢堡、蝦多士等）',
  '聖誕主菜：火雞、燒牛肉、焗豬手（附「火雞夠幾多人吃」）',
  '聖誕甜品：薑餅人、樹幹蛋糕、聖誕布甸、Panettone（中英對照）',
  '香港人聖誕餐的 5 個場景：到會派對、快餐套餐、酒店及餐廳、火鍋打邊爐、自己煮（只寫類別，不寫品牌）',
  '在家吃聖誕大餐：自己煮還是訂到會？（承接聖誕大餐食譜；「聖誕大餐」由 Landing page 主攻，這節用「聖誕大餐到會」作連結文字連過去）',
  '簡易聖誕小食 DIY：3 至 5 款簡單做法',
  '香港人訂聖誕餐的習慣：提早預訂、平安夜送貨時段 → CTA 聖誕到會套餐',
  '不同場地的聖誕派對到會安排（11-16 新增）：Party Room、辦公室、家中、學校教會及機構、會所天台戶外、船河，附場地重點比較表及 FAQ',
  '常見問題（FAQPage schema）：聖誕小食有甚麼、火雞夠幾多人吃、聖誕大餐在家吃甚麼、幾時要訂'], [
  '整合原本「香港人聖誕餐吃甚麼」及「聖誕小食＋搵食工具」兩個方向：保留場景分類及在家吃聖誕大餐，主攻字改為「聖誕小食」（12 月 3,600，競爭低，首頁沒有專門清單）。',
  '「聖誕大餐」（12 月 12,100）改由 Landing page 負責，這篇不放在 H1、Title 及 Meta，避免兩頁互搶；文內只在「在家吃聖誕大餐」一節自然提及並連去 Landing page。',
  '和 Landing page 的分界：這篇負責「吃甚麼」（食物、靈感、做法），Landing page 負責「在哪裡訂」（到會、外賣、套餐）。',
  '「聖誕派對食物」（12 月 1,300，競爭低）及約 70 個派對食物字由 Landing page 及舊 Blog 1 移到這篇，成為搵食工具的食物清單。「聖誕蛋糕」（12 月 14,800）只放在聖誕甜品一節，Kitchen AO 沒有售賣聖誕蛋糕，不宜作主攻。',
  '對手品牌字（快餐、連鎖店）只寫類別，不寫品牌名、不放連結。'],
  ['→ 聖誕 Landing page', '→ 單點小食', '→ 甜品', '→ 公司到會'])
B5 = card('B5', '比較清單（交易前）｜新文章｜12-10 前上線', [
  ('H1', '酒店到會 2026：10 間酒店聖誕火雞訂購及派對套餐比較（附價錢、截單及送貨）'),
  ('SEO Title', '酒店到會 2026｜10 間酒店聖誕火雞訂購・外賣套餐比較｜Kitchen AO'),
  ('Meta Description', '2026 酒店到會及聖誕火雞訂購比較：10 間香港酒店聖誕火雞及派對套餐，一表看清人數、每位價錢、早鳥截單、送貨或自取，另附不用自取的聖誕到會選擇。'),
  ('Focus Keyword', '<mark>酒店到會</mark>（副：聖誕火雞訂購、酒店聖誕到會、酒店到會推介）'),
  ('網址', '<code>/blog/hotel-christmas-turkey-hong-kong/</code>（不帶年份，每年更新）')], [
  '答案框：2026 酒店聖誕火雞及派對套餐重點（最平每位、最遲截單、可送貨的酒店）',
  '10 間酒店比較表（可篩選：派對套餐／原隻火雞、送貨／自取）：人數、原價、優惠價、每位約、截單、取貨',
  'H2 聖誕酒店到會：4 間派對套餐（港島香格里拉、九龍東帝苑、萬麗海景、唯港薈）',
  'CTA1：唔想自取？原隻黃油雞套餐全港送貨（連去聖誕金雞獻禮系列）',
  'H2 聖誕火雞訂購：6 間酒店原隻火雞（四季、瑰麗、文華東方、The Mira、富豪、朗廷）',
  'H2 點揀酒店火雞：份量（每人約 1 磅，連去 B2）、送貨 vs 自取、翻熱方法、截單日',
  'CTA2：火雞以外的配菜及主菜（寶藏箱牛肉、聖誕樹拼盤、龍蝦煲仔飯）',
  'FAQ（FAQPage schema）：要提早幾耐訂、邊間可送貨、火雞夠幾多人食、點翻熱、配甚麼菜'], [
  'GKP：「酒店到會」平均 110（2025 年 11 月 260、12 月 90）；「聖誕火雞訂購」11 月 590、12 月 10；但「火雞訂購」12 月 880、「火雞到會」12 月 720、「訂火雞」12 月 320。B5 全部字 12 月合計約 2,700，12 月中前上線仍有效，亦為 2027 年累積排名；明年 10 月更新內容。',
  '分工：B5 負責「酒店」及「火雞訂購」交易前比較字；B2 負責「火雞」「聖誕火雞」資訊字；LP 負責「聖誕到會」「聖誕外賣」「聖誕套餐」。B5 唔好單獨用「聖誕到會推介」「聖誕外賣」「到會推介」作 Title／H1。',
  '「酒店到會推介」包含 REC 頁主攻字「到會推介」（2,400）：B5 Title 以「酒店到會」開頭，內文「酒店到會推介」只出現 1 至 2 次，並連去 REC 頁，避免互搶。',
  '酒店相片唔好直接盜用或熱連結（版權）；用自家菜式相、免費圖或純文字卡。外連酒店訂購頁加 rel="nofollow noopener"。',
  '價錢、早鳥及截單日期（例如唯港薈 12/9、文華東方 12/10）會過期：頁頂寫「資料更新日期」，過期項目標示「已截單」。',
  '編號跟 Excel「Blog KW 重整」：B3＝聖誕禮物推薦、B4＝交換禮物、B5＝酒店到會。'],
  ['← B2（想訂酒店火雞）', '→ B2（火雞份量）', '→ 聖誕金雞獻禮系列', '→ 聖誕寶藏箱系列', '→ 聖誕樹芝士火腿拼盤', '→ LP', '→ REC 到會推介'])
B3 = card('B3', '資訊型（送禮）｜Mockup 已完成（12-13）｜待上線', [
  ('H1', '2026 聖誕禮物推薦：60 款實用聖誕禮物，按對象及預算選禮（情侶、家人、朋友、同事）'),
  ('SEO Title', '聖誕禮物推薦 2026｜60 款實用聖誕禮物：女生、男生、父母及同事｜Kitchen AO'),
  ('Meta Description', '2026 聖誕禮物推薦：60 款 HK$100 至 HK$3,999 實用聖誕禮物，按女生、男生、男女朋友、父母、小朋友及同事分類，附預算速查表及送禮禁忌。'),
  ('Focus Keyword', '<mark>聖誕禮物推薦</mark>（副：聖誕禮物、聖誕禮物女生、聖誕禮物男生、實用聖誕禮物）'),
  ('網址', '<code>/blog/christmas-gift-ideas-hong-kong/</code>（不帶年份，每年更新）'),
  ('分類', '節日攻略（唔好放「香港到會資訊」，保持到會主題清晰）')], [
  'H2 聖誕節禮物買甚麼好？$100 至 $3,999 實用聖誕禮物推介（四色預算表＋聖誕小禮物段落）',
  'H3 2026 聖誕節禮物排行：編輯精選 Top 10（註明非銷量統計）',
  '對象分頁（tab 置頂）：聖誕禮物男生推薦／聖誕禮物女生推薦／父母及長輩／小朋友／朋友、同事及客戶',
  'H2 男女朋友及夫妻聖誕禮物推薦 → H3 情侶聖誕禮物、男朋友聖誕禮物、老公及男士聖誕禮物、女朋友聖誕禮物、老婆聖誕禮物',
  'H2 父母及長輩｜H2 小朋友（兒童、中學生）｜H2 朋友及同事（同事及公司聖誕禮物 → 連 B4）',
  'H2 甚麼都不缺的人要送甚麼？ → H3 去朋友家聖誕派對，帶甚麼禮物做手信？（聖誕 party 禮物）｜H2 最好的聖誕禮物，是與重要的人一起度過的時光（派對倒數清單）',
  'FAQ 8 條（FAQPage schema）'], [
  '12-13 KW 覆蓋檢查：主要字 2/2；次要字 9/11（「聖誕禮物實用」「聖誕禮物女朋友」只是字序不同，唔使硬塞）；預算長尾（$100／$200／$300／$500／$1,000）已放入預算段落。',
  '12-14 定位為「聖誕派對必讀」系列：KV 眉標改 CHRISTMAS PARTY GUIDE、加系列導航及派對倒數清單；客戶段 H3 加「公司聖誕禮物」（720）。內容跟返 Google Doc 原稿（書面語），標題按 KW plan 微調；搞笑、伏禮物、抽獎類長尾留給 B4。',
  'GKP（2025 年 12 月）：「聖誕禮物」74,000、「聖誕禮物推薦」8,100、「聖誕禮物女生」6,600、「聖誕禮物男生」4,400、「聖誕節禮物排行」3,600。',
  '12-13 加入 5 款 M&S（護手霜禮盒、皮革手套、嬰兒聖誕老人服、倒數日曆、紐約雪景球），共 60 款。非香港官網產品改連香港零售店，按鈕註明「零售店：XXX」（DCH Living、友和 YOHO、Broadway、Vetopia 等）；價錢只寫一個參考價。',
  '避免字眼：「送咩」等口語、「酒店級」、標題放「聖誕大餐」；B3 有連結去 B4，兩篇同日上線。'],
  ['→ LP', '→ 聖誕金雞獻禮系列', '→ 兒童套餐', '→ 公司到會', '↔ B4 交換禮物', '→ B2 聖誕小食', '→ B5 酒店到會比較'])
B4 = card('B4', '資訊型（交換禮物）｜Mockup 已完成（12-13）｜待上線', [
  ('H1', '2026 聖誕交換禮物推薦：$100 至 $500 實用之選，MUJI、IKEA、LOG-ON、Donki、M&S 送禮攻略'),
  ('SEO Title', '聖誕交換禮物推薦 2026｜$100–500 實用之選及派對玩法｜聖誕派對必讀｜Kitchen AO'),
  ('Meta Description', '聖誕交換禮物送甚麼？ 35 款 HK$100 至 HK$500 實用交換禮物，MUJI、IKEA、LOG-ON、Donki 及 M&S 精選，附預算速查表、最想收到及最不想收到的禮物。'),
  ('Focus Keyword', '<mark>聖誕交換禮物推薦</mark>（副：交換禮物、交換禮物最想收到、logon 聖誕禮物）'),
  ('網址', '<code>/blog/christmas-gift-exchange-ideas/</code>（不帶年份）'),
  ('分類', '節日攻略')], [
  'H2 聖誕交換禮物推介：$100、$200、$300、$500 最實用的交換禮物（四色預算表）',
  'H2 交換禮物最想收到甚麼？男女適用的聖誕節交換禮物（3 個選禮貼士 → 連 B3）',
  '商戶分頁（tab 置頂）：MUJI 聖誕禮物／IKEA 交換禮物／LOG-ON 聖誕禮物／Donki 聖誕禮物（各 4 款）／M&S 聖誕禮物（19 款：聖誕裝飾買 3 件 7 折、聖誕熱紅酒、兒童及嬰兒、送給她、送給他）',
  'H2 交換禮物排行榜：MUJI、IKEA、LOG-ON、Donki 如何選擇？ → H3 三大伏禮物（加搞笑但不伏段落）',
  'H2 聖誕派對交換禮物玩法及遊戲：5 個 Party Game（聖誕遊戲 1,600、聖誕 party 遊戲等）＋聖誕派對倒數清單 → LP',
  'H2 交換禮物準備好了，聖誕派對美食也安排好了嗎？ → 公司到會、LP',
  'FAQ 8 條：含 $200 公司交換禮物、學生 $100 以下、同事聖誕交換禮物注意事項'], [
  '12-13 KW 覆蓋檢查後已加：聖誕交換禮物推介、最實用的交換禮物、男女適用、聖誕節交換禮物、搞笑、學生交換禮物、同事聖誕交換禮物、$200 交換禮物。',
  'GKP（2025 年 12 月）：「交換禮物」6,600、「聖誕交換禮物」3,600、「聖誕交換禮物推薦」2,400、「交換禮物最想收到」1,300、「logon 聖誕禮物」3,600、「伏禮物」2,400。',
  '12-14 定位為「聖誕派對必讀」系列：KV 下加系列導航（B2／B3／B4／B5／LP）及派對倒數清單；新增 FAQ「公司聖誕抽獎禮物送甚麼？」。定位：五篇入面最接近派對生意，交換禮物＝聖誕派對＝派對到會。公司交換禮物段落連去公司到會頁及公司活動到會籌備指南。',
  'Donki 產品冇官方網店，唔連外賣平台（同業），卡上顯示「門市有售」；MUJI、IKEA、LOG-ON 連官方網店。',
  '刪除冇根據字眼：「零負評」「瑞典式肉丸」（Kitchen AO 冇呢樣菜）、「2 人世界」（套餐 5 人起）。'],
  ['→ 公司到會', '→ 公司活動到會籌備指南', '→ LP', '↔ B3 聖誕禮物推薦', '→ B2 聖誕小食'])
ADD_C = card('ADD', '交易型｜加配單品＋分類｜11-29 新增', [
  ('Focus Keyword', '分類：<mark>聖誕小食到會</mark>；產品：<mark>芝士拼盤</mark>'),
  ('SEO Title', '分類：聖誕小食到會｜聖誕神秘單品及派對加配｜Kitchen AO；產品：聖誕樹芝士火腿拼盤｜聖誕小食・芝士拼盤加配｜Kitchen AO'),
  ('網址', '分類 slug 改 <code>christmas-add-ons</code>；產品 slug 改 <code>christmas-tree-cold-cut-cheese-platter</code>（現時中文＋emoji 網址太長），改後 301 舊網址'),
  ('分工', '「聖誕小食」「聖誕派對小食」仍由 Blog 2 主攻（資訊型）；呢兩頁只做「聖誕小食到會」及「芝士拼盤／聖誕拼盤／冷肉拼盤」交易字')], [
  '產品簡短說明：首句「所有聖誕套餐均可加配」＋三款火腿三種口感，再列 4 個賣點',
  '產品說明 H2：聖誕樹芝士火腿拼盤：派對焦點芝士拼盤；H3：三種口感／風味平衡／色彩繽紛／立體聖誕樹',
  '分類描述：2 句，首句含「聖誕小食到會」，連去 LP 及聖誕套餐分類'], [
  '產品現價 $0：必須設價錢或改為只可隨套餐加配／WhatsApp 查詢，否則客人可 $0 落單。',
  '產品名、Title 唔好放 emoji 🎄（搜尋結果可能被刪或顯示怪）。',
  'LP 聖誕樹區「WhatsApp 查詢加配」可改連去產品頁；Blog 2「聖誕小食推介」清單亦連去產品頁。'],
  ['← LP 聖誕樹區', '← Blog 2 聖誕小食清單', '→ LP（查看全部聖誕到會套餐）', '→ 聖誕套餐分類'])
PRD_C = card('PRD', '交易型｜產品頁｜11-15 新增', [
  ('Focus Keyword', '牛翼板肉及開箱雙寶：<mark>聖誕到會＋人數</mark>（例如 聖誕到會6人）；原隻黃油雞：<mark>聖誕套餐＋人數</mark>（例如 聖誕套餐6人）'),
  ('SEO Title', '牛：{人數}人聖誕到會｜煙燻慢煮美國牛翼板肉寶藏箱｜Kitchen AO；雞：{人數}人聖誕套餐｜燒南乳香慢煮原隻黃油雞｜Kitchen AO；雙寶：{人數}人聖誕到會｜南乳原隻黃油雞×慢煮牛翼板肉｜Kitchen AO'),
  ('產品名（H1）', 'AO {人數}pax ＋ 系列名．主菜全名｜聖誕套餐（例如 AO 5-6pax 聖誕寶藏箱．煙燻慢煮美國牛翼板肉盛宴｜聖誕套餐）；雙寶：AO 48-54pax 聖誕開箱雙寶．燒南乳香慢煮原隻黃油雞 × 煙燻慢煮美國牛翼板肉｜聖誕套餐'),
  ('Meta Description', 'Kitchen AO {人數}人聖誕到會套餐＋主菜賣點＋適合場合＋立即網上預訂（約 70 至 85 字）'),
  ('人數寫法', 'Focus 用上限人數（6／10／16／20／30／40／50／65／80／100），Title 寫完整範圍（5-6人）')], [
  '商品簡短說明：首句寫人數及場合，再列 6 道主打菜（雙寶 7 道），每道一句；最後連去「完整介紹見下方說明」及「查看全部聖誕到會套餐」',
  '商品說明 H2：{人數}人聖誕到會首選：{套餐名}',
  '開場一段：場合＋主菜＋五款聖誕新菜',
  'H3 逐道菜：主菜（牛翼板肉／燒雞）、龍蝦煲仔鍋飯、玫瑰醬意大利飯、栗子酥盒、辣肉腸芝士杯、石榴沙律',
  '資料表：適合人數、場合、主菜、聖誕新菜（部分可選）、溫馨提示、WhatsApp 查詢',
  '延伸閱讀：更多聖誕到會套餐（LP）、公司聖誕派對到會（12 人以上）、送貨安排、購買流程'], [
  '不用單獨的「聖誕到會」「聖誕大餐」「聖誕外賣」「聖誕套餐」作 Focus，這些由 LP 主攻；也不用「火雞」「聖誕小食」，由 Blog 2 主攻。',
  '「聖誕大餐」不放在產品名、Title、H1 及 Meta；商品說明最多出現一次，以「聖誕大餐到會」作連結文字連去 LP。',
  '同人數的牛翼板肉及黃油雞頁 Focus 分開（聖誕到會 vs 聖誕套餐），Rank Math 不會報重複，兩頁亦不會互搶。',
  '主分類要設為對應系列：截圖見 26-30 牛翼板肉套餐的麵包屑在黃油雞系列之下，要改。',
  '父分類現名「2026聖誕限定到會套餐」：名稱及網址建議不帶年份，每年沿用排名。',
  '節後：設缺貨或預購截止、目錄隱藏、不轉址；明年更新再上架。',
  '完整文案及 16 頁 SEO：Downloads／Kitchen AO 聖誕套餐 2026 商品說明及 SEO.xlsx'],
  ['← LP 按人數連入', '→ LP（查看全部聖誕到會套餐）', '→ 公司到會（12 人以上）', '→ 送貨需知'])
SERC = f'''<div class="pc" id="SER" data-pg="SER"><div class="ph"><b>SER</b><span class="st">子分類｜11-15 新增</span><a class="anc" href="#SER" title="複製這頁的連結">🔗</a></div>
<h3>三個系列子分類</h3><p class="u">父分類 /product-category/christmas-party-catering-set/ 之下（已上線）：<code>treasure-box-beef/</code>、<code>golden-roast-chicken/</code>、<code>twin-treasures-chicken-beef/</code></p>{num('SER')}
<ul class="iss"><li><b>聖誕寶藏箱．煙燻慢煮美國牛翼板肉盛宴｜聖誕套餐</b>：主攻「牛翼板肉聖誕套餐」，頁頂一段介紹寶箱煙燻慢煮美國牛翼板肉（全港限量 100 個），列 6 個人數。</li>
<li><b>聖誕金雞獻禮．燒南乳香慢煮原隻黃油雞｜聖誕套餐</b>：主攻「聖誕燒雞套餐」，頁頂一段介紹燒南乳香慢煮原隻黃油雞，列 6 個人數。</li>
<li><b>聖誕開箱雙寶｜聖誕套餐</b>：主攻「大型聖誕派對到會」，48 至 100 人，連去公司到會及報價查詢。</li>
<li>子分類不用「聖誕到會」作 Focus，避免和 LP 互搶；每個子分類連回 LP。</li></ul>{kwli('SER', None, 6)}</div>'''
_P = [('牛翼板肉','5-6','聖誕到會6人'),('牛翼板肉','8-10','聖誕到會10人'),('牛翼板肉','12-16','聖誕到會16人'),('牛翼板肉','18-22','聖誕到會20人'),('牛翼板肉','26-30','聖誕到會30人'),('牛翼板肉','35-40','聖誕到會40人'),
 ('原隻黃油雞','5-6','聖誕套餐6人'),('原隻黃油雞','8-10','聖誕套餐10人'),('原隻黃油雞','12-16','聖誕套餐16人'),('原隻黃油雞','18-22','聖誕套餐20人'),('原隻黃油雞','26-30','聖誕套餐30人'),('原隻黃油雞','35-40','聖誕套餐40人'),
 ('開箱雙寶','48-54','聖誕到會50人'),('開箱雙寶','63-68','聖誕到會65人'),('開箱雙寶','78-85','聖誕到會80人'),('開箱雙寶','90-100','聖誕到會100人')]
_SC = {'5-6':'小型聖誕聚會','8-10':'小型聖誕派對','12-16':'中型聖誕派對','18-22':'中型聖誕派對','26-30':'大型聖誕派對','35-40':'大型聖誕派對','48-54':'大型聖誕派對','63-68':'大型聖誕派對','78-85':'大型聖誕派對','90-100':'大型聖誕派對'}
_SLUG = {'牛翼板肉':'treasure-box-beef','原隻黃油雞':'golden-roast-chicken','開箱雙寶':'twin-treasures-chicken-beef'}
_TT = {'牛翼板肉':'{n}人聖誕到會｜煙燻慢煮美國牛翼板肉寶藏箱','原隻黃油雞':'{n}人聖誕套餐｜燒南乳香慢煮原隻黃油雞','開箱雙寶':'{n}人聖誕到會｜南乳原隻黃油雞×慢煮牛翼板肉'}
PTAB = '<h2 id="prd-map">產品頁 Focus KW 對照（16 頁・11-29 已全部上線）</h2><div class="card"><div class="tw"><table class="pmap"><tr><th>#</th><th>系列</th><th>人數</th><th>Focus KW</th><th>Live 網址</th><th>Live Title（11-29）</th><th>狀態</th></tr>' + ''.join(f'<tr><td>{i}</td><td>{a}</td><td>{b}</td><td><mark>{c}</mark></td><td><a href="{P}/product/{b}pax-christmas-set-{_SLUG[a]}/" target="_blank">/product/{b}pax-christmas-set-{_SLUG[a]}/</a></td><td>{_TT[a].format(n=b)}｜Kitchen AO</td><td>✅ 上線・可收錄・canonical 正確・有連 LP</td></tr>' for i,(a,b,c) in enumerate(_P,1)) + '</table><p style="margin:10px 0 0;font-size:14px;color:#6b6252">16 頁場合一致：「家庭聚會、好友派對、公司部門、學校、教會及機構聖誕活動皆宜」，只按人數寫規模。</p></div></div><style>.pmap{border-collapse:collapse;width:100%;font-size:14px}.pmap th,.pmap td{border:1px solid #eee;padding:6px 10px;text-align:left}.pmap th{background:#1A1A1A;color:#F7CE46}</style>'
PAXTAB = '<h2 id="pax-map">LP 按人數揀套餐對照（5 至 100 人）</h2><div class="card"><p style="margin:0 0 8px;font-size:14px;color:#6b6252">放在 Landing page「按人數揀聖誕套餐」一節；黃底＝套餐人數之間的空隙，給兩個選擇。每行連去對應產品頁（5 至 40 人每個套餐都有牛翼板肉及原隻黃油雞兩款，兩款都要連）。</p><div class="tw"><table class="pmap"><tr><th>實際人數</th><th>建議套餐</th><th>另一選擇</th></tr><tr><td>5 至 6 人</td><td>5-6 人套餐</td><td></td></tr><tr class=gap><td>7 人</td><td>8-10 人套餐</td><td>或 5-6 人套餐加配單點</td></tr><tr><td>8 至 10 人</td><td>8-10 人套餐</td><td></td></tr><tr class=gap><td>11 人</td><td>12-16 人套餐</td><td>或 8-10 人套餐加配單點</td></tr><tr><td>12 至 16 人</td><td>12-16 人套餐</td><td></td></tr><tr class=gap><td>17 人</td><td>18-22 人套餐</td><td>或 12-16 人套餐加配單點</td></tr><tr><td>18 至 22 人</td><td>18-22 人套餐</td><td></td></tr><tr class=gap><td>23 至 25 人</td><td>26-30 人套餐</td><td>或 18-22 人套餐加配單點</td></tr><tr><td>26 至 30 人</td><td>26-30 人套餐</td><td></td></tr><tr class=gap><td>31 至 34 人</td><td>35-40 人套餐</td><td>或 26-30 人套餐加配單點</td></tr><tr><td>35 至 40 人</td><td>35-40 人套餐</td><td></td></tr><tr class=gap><td>41 至 47 人</td><td>48-54 人開箱雙寶聖誕套餐</td><td>或 35-40 人套餐加配單點</td></tr><tr><td>48 至 54 人</td><td>48-54 人開箱雙寶聖誕套餐</td><td></td></tr><tr class=gap><td>55 至 62 人</td><td>63-68 人開箱雙寶聖誕套餐</td><td>或 48-54 人套餐加配單點</td></tr><tr><td>63 至 68 人</td><td>63-68 人開箱雙寶聖誕套餐</td><td></td></tr><tr class=gap><td>69 至 77 人</td><td>78-85 人開箱雙寶聖誕套餐</td><td>或 63-68 人套餐加配單點</td></tr><tr><td>78 至 85 人</td><td>78-85 人開箱雙寶聖誕套餐</td><td></td></tr><tr class=gap><td>86 至 89 人</td><td>90-100 人開箱雙寶聖誕套餐</td><td>或 78-85 人套餐加配單點</td></tr><tr><td>90 至 100 人</td><td>90-100 人開箱雙寶聖誕套餐</td><td></td></tr><tr><td>100 人以上</td><td>報價查詢</td><td>連去報價查詢頁</td></tr></table></div></div><style>.pmap tr.gap td{background:#FFF8E6}</style>'
OLDC = f'''<div class="pc" id="OLD" data-pg="OLD"><div class="ph"><b>OLD</b><span class="st">301 轉址｜Landing page 上線當日</span><a class="anc" href="#OLD" title="複製這頁的連結">🔗</a></div>
<h3>舊 Blog：聖誕到會（併入 Landing page）</h3><p class="u"><a href="{P}/blog/christmas-catering-hong-kong/" target="_blank">/blog/christmas-catering-hong-kong/</a></p>
<ul class="iss"><li><b>原因</b>：「聖誕到會推介」首頁全是傳媒的多品牌推介清單（HK01、星島），不寫對手就排不上；只寫自家套餐又和 Landing page 重疊，兩頁會互搶「聖誕到會」。</li>
<li><b>現況</b>：這篇現時為「聖誕到會」排名（GSC 265 曝光、第 16.7 名），301 後排名及連結價值交給 Landing page。</li>
<li><b>Rank Math › Redirections</b>：Source <code>blog/christmas-catering-hong-kong</code>（Exact）→ Destination Landing page 網址 → 301 Permanent Move。</li>
<li><b>時間</b>：Landing page 上線當日才做；之前不要轉址，舊文章繼續保留排名。轉址後到 GSC 用「網址審查」提交 Landing page。</li>
<li>它的關鍵字（聖誕節到會、聖誕到會推介、聖誕到會餐單）已移到 Landing page；酒店聖誕到會比較字（12-05）由 Blog 2 再移到 Blog 5。</li></ul></div>
'''
XC = f'''<div class="pc" id="X" data-pg="X"><div class="ph"><b>X</b><span class="st">不放</span><a class="anc" href="#X" title="複製這頁的連結">🔗</a></div>
<h3>不放：對手品牌字及無關字</h3>{num('X')}<ul class="iss"><li>對手品牌字（快餐及連鎖店聖誕套餐）搜尋量大多只有每月 10 至 170，而且會幫對手做 SEO。</li><li>canapes 已分配給商務活動頁；感恩節、聖誕 event 和聖誕到會無關。</li></ul>{kwli('X', None, 6)}<button class="more" data-pg="X">查看全部 ↓</button></div>'''

CSS = open(os.path.join(HERE, 'core-kw.css'), encoding='utf-8').read() + DCSS + NAV_CSS + TOP_CSS + '''
.pc{scroll-margin-top:16px}.pc .anc{margin-left:auto;text-decoration:none;font-size:15px;opacity:.55}.pc .anc:hover{opacity:1}.pc.hit{outline:3px solid #C8A24A;outline-offset:2px}
.copied{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#1A1A1A;color:#F7CE46;padding:8px 16px;border-radius:20px;font-size:14px;z-index:9}'''
JS = r'''const sel=document.getElementById('pg'),typ=document.getElementById('typ');
Object.entries(D.pages).forEach(([k,v])=>{const o=document.createElement('option');o.value=k;o.textContent=k+' '+v;sel.appendChild(o)});
[...new Set(D.rows.map(r=>r.typ))].forEach(t=>{const o=document.createElement('option');o.value=t;o.textContent=t;typ.appendChild(o)});
const f=x=>x==null||x===''?'':Number(x).toLocaleString();
const C=[['kw','關鍵字'],['pg','頁面'],['typ','角色'],['lang','語言'],['vol','平均月搜'],['nov','2025 年 11 月'],['dec','2025 年 12 月'],['m3','3 個月變化 %'],['gi','GSC 曝光'],['gp','GSC 排名'],['prod','Kitchen AO 有售'],['src','來源'],['use','用法']];
const NUM=['vol','nov','dec','m3','gi','gp'];let sk='dec',sd=-1,cur=[];
function draw(){const pg=sel.value,tp=typ.value,q=document.getElementById('q').value.trim().toLowerCase();
let rs=D.rows.filter(r=>(!pg||r.pg===pg)&&(!tp||r.typ===tp)&&(!q||r.kw.toLowerCase().includes(q)));
rs.sort((a,b)=>{let x=a[sk],y=b[sk];if(NUM.includes(sk)){if(x==null&&y==null)return 0;if(x==null)return 1;if(y==null)return -1;return (x-y)*sd}return String(x||'').localeCompare(String(y||''),'zh-HK')*sd});cur=rs;
document.getElementById('tb').innerHTML='<tr>'+C.map(([k,t])=>`<th class="s${sk===k?' on':''}" data-k="${k}">${t} <i>${sk===k?(sd>0?'▲':'▼'):'⇅'}</i></th>`).join('')+'</tr>'+
rs.map(r=>'<tr>'+C.map(([k])=>NUM.includes(k)?`<td class=n>${f(r[k])}</td>`:k==='kw'&&(r.typ==='主要')?`<td><mark>${r.kw}</mark></td>`:k==='prod'&&r.purl?`<td><a href="${r.purl}" target="_blank">${r.prod}</a></td>`:`<td>${r[k]??''}</td>`).join('')+'</tr>').join('');
document.querySelectorAll('#tb th.s').forEach(t=>t.onclick=()=>{const k=t.dataset.k;if(sk===k)sd=-sd;else{sk=k;sd=NUM.includes(k)?-1:1}draw()});
document.getElementById('cnt').textContent=rs.length+' 項';}
['pg','typ'].forEach(i=>document.getElementById(i).onchange=draw);document.getElementById('q').oninput=draw;
document.getElementById('dl').onclick=()=>{const esc=v=>{v=v==null?'':String(v);return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};const L=[C.map(c=>c[1]).map(esc).join(',')].concat(cur.map(r=>C.map(([k])=>r[k]).map(esc).join(',')));const b=new Blob(['﻿'+L.join('\n')],{type:'text/csv'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='xmas-kw.csv';a.click();};
document.querySelectorAll('.more').forEach(b=>b.onclick=()=>{sel.value=b.dataset.pg;draw();document.getElementById('all').scrollIntoView({behavior:'smooth'})});
function goHash(){const id=decodeURIComponent(location.hash.slice(1));if(!id)return;const c=document.getElementById(id);if(c&&c.classList.contains('pc')){document.querySelectorAll('.pc.hit').forEach(x=>x.classList.remove('hit'));c.classList.add('hit');c.scrollIntoView({behavior:'smooth'});}if([...sel.options].some(o=>o.value===id)){sel.value=id;draw();}}
document.querySelectorAll('.pc .anc').forEach(a=>a.onclick=e=>{e.preventDefault();history.replaceState(null,'',a.getAttribute('href'));goHash();(navigator.clipboard?navigator.clipboard.writeText(location.href):Promise.reject()).then(()=>{const d=document.createElement('div');d.className='copied';d.textContent='已複製連結';document.body.appendChild(d);setTimeout(()=>d.remove(),1500);}).catch(()=>{});});
window.addEventListener('hashchange',goHash);draw();setTimeout(goHash,200);'''

DATA = json.dumps(dict(rows=rows, pages={k: v[0] for k, v in PAGES.items()}), ensure_ascii=False)
page = f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>聖誕 KW 分配｜Kitchen AO</title><style>{CSS}</style></head><body>
{top_html('聖誕節')}
<header><h1>🎄 聖誕節：架構圖＋KW 分配</h1>
<p>資料：Google Keyword Planner 香港（2025-10 至 2026-09，10-27 及 10-31 匯出）、Semrush HK（10-23）、GSC（10-08）｜2026-12-13 更新：加入 B3 聖誕禮物推薦、B4 交換禮物，並按 mockup 更新兩篇的標題、內容架構及 KW 覆蓋檢查；12-14 改為「聖誕派對必讀」定位，聖誕遊戲及公司禮物字由「不放」改分配到 B3、B4（GKP master list 禮物 cluster 1,928 字）；2026-11-29 更新（LP、16 個產品頁及系列分類已上線，按 live 網址更新）</p></header>
<div class="wrap">
{DSEC(from_index("聖誕節"), "架構圖（聖誕節）", "11-29 更新：Landing page 最後用場景頁 /catering/christmas/（中英已上線）；聖誕套餐分類 /product-category/christmas-party-catering-set/ 及三個系列子分類、16 個產品頁全部已上線。舊 Blog 仍未 301。")}
<div class="rule"><b>分工（10-31 更新）：</b>只有兩頁。<b>聖誕到會 Landing page</b>負責所有訂購及揀套餐字（聖誕到會、聖誕大餐、聖誕節到會、聖誕到會推介、聖誕外賣、聖誕套餐、聖誕大餐到會），11 月 10 日前上線；<b>Blog 5（12-05 新增）</b>負責酒店到會及火雞訂購比較字（由 LP 及 B2 移入）；<b>Blog 2（新文章＋搵食工具）</b>負責資訊字（聖誕小食、聖誕餐、聖誕派對食物、火雞、聖誕甜品），11 月中前上線，再連去 Landing page。舊 Blog「聖誕到會」在 Landing page 上線當日 301 轉到 Landing page。英文聖誕字全部交給英文 Landing page。對手品牌字不做。<br><b>產品頁（11-15 新增）：</b>LP 之下分三個系列子分類，再到 16 個產品頁。產品頁只做「人數＋聖誕到會／聖誕套餐」長尾字及產品字（牛翼板肉、南乳燒雞等），全部連回 LP。<br><b>連結：</b>每張卡右上角 🔗 可複製該頁的獨立網址（例如 <code>xmas-kw.html#B2</code>），打開後會自動跳到該頁及篩選關鍵字。</div>
<h2>頁面分配</h2><div class="grid1">{LP}{PRD_C}{ADD_C}{B2}{B5}{B3}{B4}{LPEN}</div>
<div class="grid">{SERC}</div>
{PTAB}
{PAXTAB}
<div class="grid">{OLDC}{XC}</div>
<h2 id="after">🎄 節後設定（12 月 27 日起）</h2><div class="card snote"><ol>
<li><b>Landing page：保留，不 301。</b>網址用 <code>/catering/christmas/</code>，不要加年份，每年 11 月沿用；H1、Title 內的年份每年更新即可。</li>
<li><b>節後內容：</b>頁頂改為「2026 聖誕到會套餐已完結，2027 年 11 月再推出」；連去現行活動（年尾飯局、新年及團年飯）；加 WhatsApp 預先登記；保留今年餐單作參考；保持收錄。</li>
<li><b>產品：</b>名稱不要加年份（例如「聖誕派對套餐 12–16 人」），節後設為「缺貨」或「預購已截止」，目錄可見度設為「隱藏」，不轉址；明年更新價錢及日期後重新上架。若產品名稱或網址有年份、明年不再沿用，才逐個 <b>301 到聖誕分類頁</b>（不要轉首頁）。</li>
<li><b>舊 Blog：聖誕到會</b> <code>/blog/christmas-catering-hong-kong/</code>：⚠ 11-29 檢查仍未 301（仍 200，Title 寫「聖誕到會2025」，同 LP 搶「聖誕到會」）。請即 301 到 <code>/catering/christmas/</code>（永久合併）。</li>
<li><b>新 Blog：香港人聖誕餐吃甚麼？</b>不轉址，每年更新年份及推介。</li>
<li><b>不想保留過期頁：</b>只可用 <b>302</b> 到現行活動頁，不要 301。</li>
<li><b>內鏈清理：</b>首頁 Hero 及 pop up、頂部選單、派對分類 quick pick、EDM 連結，節後全部移除或改為下一個活動。</li>
</ol></div>
<style>.snote{{border-left:5px solid #C8A24A;font-size:14.5px;line-height:1.75}}.snote ol{{margin:0;padding-left:22px}}.snote li{{margin:4px 0}}.snote code{{background:#f4efe4;padding:1px 6px;border-radius:5px;font-size:12.5px;word-break:break-all}}</style>
<h2 id="all">全部關鍵字</h2><div class="card">
<div class="tools"><select id="pg"><option value="">全部頁面</option></select><select id="typ"><option value="">全部角色</option></select><input id="q" placeholder="搜尋關鍵字"><span id="cnt"></span><button class="dl" id="dl">⬇ 下載 CSV</button></div>
<div class="tw"><table id="tb"></table></div>
<p class="foot">平均月搜、11 月、12 月＝GKP（2025 年）；沒有 GKP 數字的用 Semrush；GSC＝曝光／平均排名（近 3 個月，10-08）；Kitchen AO 有售＝可在 Blog 派對食物清單連去的產品頁。</p></div>
</div>
<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script>try{{mermaid.initialize({{startOnLoad:true,securityLevel:'loose',flowchart:{{htmlLabels:true,curve:'basis'}}}});}}catch(e){{}}const D={DATA};{JS}</script>{NAV_JS}</body></html>'''
open(os.path.join(HERE, 'xmas-kw.html'), 'w', encoding='utf-8').write(page)
print('rows', len(rows))
for pg in PAGES: print(pg, stats(pg))
