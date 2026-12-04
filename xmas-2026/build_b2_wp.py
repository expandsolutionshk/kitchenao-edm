# -*- coding: utf-8 -*-
# B2 聖誕小食 blog｜由 v5 mockup 轉成 WordPress（WPBakery Raw HTML）版本
# 用法：python3 build_b2_wp.py  -> b2-christmas-food-hong-kong-WORDPRESS.html
import re, pathlib
HERE = pathlib.Path(__file__).parent
SRC = HERE / 'b2-christmas-party-food-mockup-v5.html'
OUT = HERE / 'b2-christmas-food-hong-kong-WORDPRESS.html'

h = SRC.read_text(encoding='utf-8')
head, body = h.split('<body>', 1)
body = body.replace('</body></html>', '')

links = ''.join(re.findall(r'<link rel="stylesheet"[^>]*>', head))
css = re.search(r'<style>(.*?)</style>', head, re.S).group(1)
ld = ''.join(re.findall(r'<script type="application/ld\+json">.*?</script>', head, re.S))

# 移走 mockup 專用的全頁樣式（WordPress 主題已處理）
for pat in [r'(?m)^body\{margin:0;background:#FBF8F2\}\s*', r'(?m)^\.mk\{[^\n]*\n', r'(?m)^\.page\{[^}]*\}\s*',
            r'(?m)^\.crumb\{[^\n]*\n', r'(?m)^\.ttl\{[^}]*\}\s*']:
    css, n = re.subn(pat, '', css, count=1)
    assert n == 1, pat
css = css.replace('.ttl{font-size:25px}', '')
# 主題有 #main img{height:auto}，會蓋過圖片高度設定：相關規則加 !important
def _imp(m):
    sel, decl = m.group(1), m.group(2)
    if re.search(r'\bimg\b|\.li\b|\.lt\b', sel):
        decl = re.sub(r'(?<![-\w])height:\s*([^;}!]+)', r'height:\1!important', decl)
    # 主題喺 1279px 以下有 .lafka_post_data_holder p{font-size:initial}，會令 KV 等字變細：字體大小全部加 !important
    decl = re.sub(r'(?<![-\w])(font|font-size):\s*([^;}!]+?)\s*(?=;|$)', r'\1:\2!important', decl)
    return sel + '{' + decl + '}'
css = re.sub(r'([^{}]+)\{([^{}]*)\}', _imp, css)
# 版面闊度：跟激光打印 blog 一樣放闊文章容器
# 網站全域 html,body{overflow-x:hidden!important} 會令側欄 sticky 失效：只喺呢篇改用 clip
css = '.lafka_post_data_holder:has(.b2x){max-width:1240px!important}\nhtml:has(.b2x),body:has(.b2x){overflow-x:clip!important}\n' + css
# 共用樣式喺手機將 .ao-article 左右拉闊 22px，B2 內文冇內距會貼邊：改為只拉闊 8px（左右約留 19px）
css += '\n@media(max-width:600px){.wpb_raw_html .b2x .ao-article{margin-left:0!important;margin-right:0!important}.wpb_raw_html .b2x{width:100vw;margin-left:calc(50% - 50vw)!important;padding:0 18px!important;box-sizing:border-box}}\n'

# 內容：去掉 mockup 橫額、麵包屑、H1（WordPress 文章標題已是 H1）、H1 下資料行
body = re.sub(r'<div class="mk">.*?</div>\s*', '', body, count=1, flags=re.S)
body = body.replace('<div class="page">', '<div class="b2x">', 1)
body = re.sub(r'<div class="crumb">.*?</div>\s*', '', body, count=1, flags=re.S)
body = re.sub(r'<h1 class="ttl">.*?</h1>\s*', '', body, count=1, flags=re.S)
body = re.sub(r'<p class="meta meta-m">.*?</p>\s*', '', body, count=1, flags=re.S)
assert '<h1' not in body and 'Mock-up' not in body
# WordPress 主題已有「關於作者」框（讀取 Amy 帳戶的自傳資訊），移走 HTML 版避免重複
body, _n = re.subn(r'<div class="aubox">.*?</div></div>\s*', '', body, count=1, flags=re.S)
assert _n == 1

# 移走所有 CSS 註解（內部筆記，唔放上網）
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
out = (links + '\n<style>' + css + '</style>\n' + ld + '\n' + body.strip() + '\n')
assert '→' not in out
OUT.write_text(out, encoding='utf-8')
print('wp ok', len(out))
