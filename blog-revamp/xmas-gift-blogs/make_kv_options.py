import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
from design import kv, BGS
spec = importlib.util.spec_from_file_location('b3', 'build_b3.py')
src = open('build_b3.py').read()
PRODS = None
ns = {'__file__': os.path.abspath('build_b3.py')}
exec(src.split('KV = dict(')[0], ns)   # 取得 PRODS
PRODS = ns['PRODS']
blocks = ''
for k, (name, bg) in BGS.items():
    h = kv('CHRISTMAS GIFT GUIDE 2026', '聖誕禮物推薦', '送禮指南', '50', '款實用聖誕禮物', [], 'red', name, products=PRODS, bg=bg)
    blocks += f'<section><h2>方案 {k}｜{name}</h2><div class="row"><div class="dk"><p>電腦版</p>{h}</div><div class="mb"><p>手機版</p>{h}</div></div></section>'
html = f'''<!doctype html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>B3 KV 背景 3 個方案</title>
<style>body{{margin:0;background:#F6F1E7;font-family:-apple-system,"PingFang HK",sans-serif;color:#2B2722;padding:24px}}h1{{font-size:22px}}section{{margin:0 0 40px}}h2{{font-size:18px;margin:0 0 12px}}.row{{display:flex;gap:24px;align-items:flex-start;flex-wrap:wrap}}.dk{{flex:1 1 640px;max-width:820px}}.mb{{width:380px}}.row p{{font-size:13px;color:#8a7f6c;margin:0 0 6px}}</style></head><body>
<h1>B3 聖誕禮物推薦 KV：背景 3 個方案（Unsplash 免費授權相片）</h1>{blocks}</body></html>'''
open('b3-KV-3個背景方案.html', 'w').write(html)
print('ok')
