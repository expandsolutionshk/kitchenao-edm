# 公司到會頁 上線版修補（2026-12-06）：輸入 zh-rawhtml.html / en-rawhtml.html，輸出 launch-2026-12/
import re, json, sys, os
D=os.path.dirname(os.path.abspath(__file__))
U='https://aoaodelivery.com/wp-content/uploads/'
P={  # 網站「商業活動」相簿真實相片（600x600 裁切版）
 6:('2024/09/IMG_8929_jpg-4-1-600x600.jpg','迎賓小食拼盤','Canapé platter'),
 8:('2024/09/IMG_8927_jpg-4-1-600x600.jpg','木盒小食','Bites served in a wooden box'),
 10:('2024/09/d417ac7c-6741-4654-ba72-7c1878f5e64b-600x600.jpeg','節日活動餐檯','Festive event buffet table'),
 12:('2024/09/d2bfab27-33ba-4ed7-9a03-5039545157a2-600x600.jpeg','小食餐檯','Finger food table'),
 13:('2024/09/9bf75619-2dcc-467c-929e-7aa4d94bed08-600x600.jpeg','自助小食檯','Self-serve snack table'),
 14:('2024/10/ed2c8636-748e-427c-9ea7-87c96cb20c94-600x600.jpg','保溫爐熱盤','Hot dishes in a chafing dish'),
 15:('2024/10/211f9e82-25d0-4201-8f0a-aecb306182e0-2-600x600.jpg','一口 Canapés','Bite-size canapés'),
 16:('2024/10/0094506a-4c8c-444a-aafd-6500e66184d9-600x600.jpg','炸物小食','Fried bites'),
 17:('2024/10/344daae5-9bb2-4121-8d86-343880cb51f5-2-600x600.jpg','精緻小食拼盤','Assorted bites'),
 18:('2025/05/DSC02979-600x600.jpeg','熱盤主菜','Hot mains'),
 19:('2025/05/DSC02976-600x600.jpeg','甜品檯','Dessert table'),
 20:('2025/05/DSC02973-600x600.jpeg','活動場地餐檯','Event venue set-up'),
 22:('2025/05/IMG_6607-600x600.jpeg','保溫爐主菜','Mains in chafing dishes'),
 24:('2025/05/IMG_6606-600x600.jpeg','熱盤保溫','Hot trays kept warm'),
 25:('2025/05/IMG_6605-600x600.jpeg','保溫爐焗飯','Baked rice in a chafing dish'),
 27:('2025/05/DSC02966-600x600.jpeg','會場自助餐檯','Buffet set-up at the venue'),
 30:('2025/05/PHOTO-2025-03-14-16-33-30-600x600.jpeg','分享式小食盒','Sharing boxes'),
 31:('2025/05/PHOTO-2025-03-14-16-33-30-2-600x600.jpeg','會議茶點','Meeting refreshments'),
 32:('2025/05/PHOTO-2025-03-14-16-33-31-600x600.jpeg','自助小食盒','Self-serve snack boxes'),
 33:('2025/05/PHOTO-2025-03-14-16-33-29-600x600.jpeg','自助餐檯','Buffet spread'),
 36:('2025/10/f3317556-74b4-4c98-abcd-19c3cb238b2f-600x600.jpg','水果芝士串','Fruit and cheese skewers'),
 37:('2025/10/a586f78d-17b3-4074-a424-1ca787da3a1f-600x600.jpg','西瓜杯','Watermelon cups'),
 38:('2025/10/30903290-32d8-4c14-b087-228bc0f74211-2-600x600.jpg','分格小食盒','Portioned snack boxes'),
 43:('2025/10/c9841b22-728d-4ab8-a39d-a69eef61c910-2-600x600.jpg','湯品及熱飲','Soups and hot drinks'),
 47:('2025/10/e624ced6-6af9-456c-8fba-4898f72297b0-2-600x600.jpg','迷你甜品撻','Mini tarts'),
 48:('2025/10/3e6b1a59-5273-4349-adff-695f4898946f-2-600x600.jpg','甜品擺盤','Dessert display'),
 49:('2025/10/542216a4-4a20-4ab0-b78d-ef4e3a8a0cf8-2-600x600.jpg','花藝甜品檯','Dessert table with flowers'),
 51:('2025/10/d9f4d379-1a72-4ed1-bbaa-dcdf20711dec-2-600x600.jpg','迷你漢堡及小食','Mini burgers and bites'),
 54:('2025/10/08342fbe-e73b-4848-88e6-c58c85d1f7ed-600x600.jpg','飲品台','Drinks station'),
 56:('2025/10/8e2aa1fc-84bd-4728-b1cf-eb92b2352055-2-600x600.jpg','甜品杯','Dessert cups'),
 57:('2025/10/3812f95f-8a59-4cf6-9d53-8da4b98c8eae-2-600x600.jpg','一口甜品撻','Bite-size tarts'),
}
GAL={'overview':[15,38,22,33,36,57],'office-lunch':[38,30,32,18,51,37],'meeting':[31,43,54,56,16,17],
     'training':[33,13,14,25,47,36],'annual-dinner':[24,22,25,18,12,19],'festive':[19,10,51,37,48,16],
     'business-event':[15,17,6,8,57,49],'institutions':[27,20,31,32,30,56]}
ICONS=[12,38,31,33,24,19,15,27]   # 全部、員工午餐、會議、培訓、年會、公司聚會、Event、機構
BANNER=U+'2024/09/d417ac7c-6741-4654-ba72-7c1878f5e64b-1536x1152.jpeg'
FALLBACK=[20,27,33,14,24,15,31,19,10,22,36,57,38,30]
def img(i): return U+P[i][0]

def patch(s,lang):
    zh = lang=='zh'
    rep=[]
    # 1. 暫用字
    s=re.sub(r'<p class="ao-tmp"[^>]*>.*?</p>','',s)
    # 2. 假評語區
    s,n=re.subn(r'<section class="ao-rev" id="reviews">.*?</section>','',s,flags=re.S); rep.append(('reviews',n))
    # 3. galleries
    def galfix(m,key=[0]):
        return m.group(0)
    out=[];pos=0
    for m in re.finditer(r'<section class="ao-pane" id="([^"]+)"',s): pass
    blocks=list(re.finditer(r'<div class="ao-gal">.*?</div><a class="go"',s,flags=re.S))
    new=s;off=0
    for b in blocks:
        sec=(re.findall(r'<section class="ao-pane" id="([^"]+)"',s[:b.start()]) or ['overview'])[-1]
        ids=GAL.get(sec,GAL['overview'])
        blk=b.group(0);k=[0]
        def fig(fm):
            i=ids[k[0]%len(ids)];k[0]+=1
            cap=P[i][1] if zh else P[i][2]
            alt=('Kitchen AO 公司到會實景：'+cap) if zh else ('Kitchen AO corporate catering: '+cap)
            return f'<figure class="{fm.group(1)}"><img src="{img(i)}" loading="lazy" alt="{alt}" width="600" height="600" /><figcaption>{cap}</figcaption></figure>'
        nb=re.sub(r'<figure class="([^"]+)">.*?</figure>',fig,blk,flags=re.S)
        new=new[:b.start()+off]+nb+new[b.end()+off:];off+=len(nb)-len(blk)
    s=new
    # 4. tab icons
    k=[0]
    def ic(m):
        i=ICONS[k[0]] if k[0]<len(ICONS) else FALLBACK[k[0]%len(FALLBACK)];k[0]+=1
        return 'class="ic" style="background-image:url(\''+img(i)+'\')"'
    s=re.sub(r'class="ic" style="background-image:url\(\'https://images\.pexels\.com/[^\']+\'\)"',ic,s); rep.append(('icons',k[0]))
    # 5. banner
    s,n=re.subn(r'(class="ao-bn" style="background-image:url\(\')https://images\.pexels\.com/[^\']+',r'\g<1>'+BANNER,s); rep.append(('banner',n))
    # 6. 客服相：示意圖改為真實活動相
    s=re.sub(r'<img src="https://images\.pexels\.com/photos/7709229/[^"]+" loading="lazy" alt="[^"]*"','<img src="'+img(27)+'" loading="lazy" alt="'+('Kitchen AO 公司到會活動現場' if zh else 'Kitchen AO corporate catering on site')+'"',s)
    s=re.sub(r'<span class="tag">示意圖｜Kitchen AO 客服團隊</span>','<span class="tag">Kitchen AO 公司到會活動現場</span>',s)
    s=re.sub(r'<span class="tag">[^<]*(?:Illustrative|illustrative|Sample|sample)[^<]*</span>','<span class="tag">Kitchen AO corporate event</span>',s)
    # 7. 其餘 Pexels
    k=[0]
    def fb(m):
        i=FALLBACK[k[0]%len(FALLBACK)];k[0]+=1;return img(i)
    s=re.sub(r'https://images\.pexels\.com/photos/[^\'")\s]+',fb,s); rep.append(('fallback',k[0]))
    s=s.replace('https://aoaodelivery.com/blog/christmas-catering-hong-kong/','https://aoaodelivery.com/catering/christmas/')
    # 8. 箭咀
    s=s.replace('→','›')
    # 9. 文字更新
    if zh:
        T=[('</svg>每位 HK$108 起</li>','</svg>每位 HK$79 起</li>'),
           ('<td><a href="https://aoaodelivery.com/product-category/商務活動/commercial-lunch-box/">商務餐盒</a></td><td>每位 HK$108 起</td>','<td><a href="https://aoaodelivery.com/product-category/商務活動/staff-meal/">員工膳食餐盒</a>、<a href="https://aoaodelivery.com/product-category/商務活動/commercial-lunch-box/">商務餐盒</a></td><td>每位 HK$79 起</td>'),
           ('<h2>員工午餐到會：Office Lunch 每位 HK$108 起</h2>','<h2>員工午餐到會：Office Lunch 每位 HK$79 起</h2>'),
           ('員工午餐到會以每人一盒的餐盒為主，每位 HK$108 起','員工午餐到會以每人一盒的餐盒為主，員工膳食餐盒每位 HK$79 起、商務餐盒每位 HK$108 起'),
           ('員工午餐商務餐盒每位 HK$108 起','員工午餐每位 HK$79 起（員工膳食餐盒），商務餐盒每位 HK$108 起'),
           ('<span class="pr">8 至 85 人｜HK$1,988 起</span>','<span class="pr">5 至 85 人｜HK$1,388 起</span>'),
           ('美食派對 Gourmet 套餐</a>：熱盤主菜為主，8 至 85 人','美食派對 Gourmet 套餐</a>：熱盤主菜為主，5 至 85 人'),
           ('<span class="nm">員工膳食餐盒 Staff Meal</span><span class="pr">大量訂購</span>','<span class="nm">員工膳食餐盒 Staff Meal</span><span class="pr">每人一盒｜HK$79 起</span>'),
           ('員工膳食餐盒</a>：適合需要大量訂購的公司午餐','員工膳食餐盒</a>：每位 HK$79 起，適合需要大量訂購的公司午餐'),
           ('可使用轉數快或 PayMe 等方式付款','可使用 Visa、Mastercard、AE 信用卡或轉數快（FPS）付款'),
           ('Kitchen AO 公司到會服務：由員工午餐到年會的一站式企業到會','Kitchen AO 公司到會服務：由員工午餐到年會的一站式企業及商務到會'),
           ('Kitchen AO 為企業及機構提供一站式公司到會服務（又稱企業到會）','Kitchen AO 為企業及機構提供一站式公司到會服務（又稱企業到會或商務到會），已為超過 500 間企業及機構提供到會服務'),
           ('最後更新：2026 年 10 月','最後更新：2026 年 12 月'),
          ]
    else:
        T=[('From HK$108 per person','From HK$79 per person'),
           ('Office Lunch Catering and Office Lunch Delivery from HK$108','Office Lunch Catering and Office Lunch Delivery from HK$79'),
           ('built around one meal box per person from HK$108','built around one meal box per person, from HK$79 for the staff meal box and HK$108 for the business lunch box'),
           ('from HK$1,988 for 8 to 10 guests','from HK$1,388 for 5 to 6 guests'),
           ('payment methods include FPS and PayMe','payment methods include Visa, Mastercard, AE and FPS'),
           ('Last updated: November 2026','Last updated: December 2026'),
           ('Gourmet party sets</a>: for 8 to 85 guests','Gourmet party sets</a>: for 5 to 85 guests'),
           ('Staff Meal Box</a>: for large office catering orders','Staff Meal Box</a>: from HK$79 per person, for large office catering orders'),
           ('Kitchen AO is a one-stop corporate catering service for companies and organisations,','Kitchen AO is a one-stop corporate and business catering service for companies and organisations, trusted by more than 500 companies and organisations,'),
          ]
    for a,b in T:
        c=s.count(a); rep.append((a[:24],c)); s=s.replace(a,b)
    # 10. Schema：Service provider 指向全站 Organization
    def ld(m):
        d=json.loads(m.group(1))
        if d.get('@type')=='Service': d['provider']={'@id':'https://aoaodelivery.com/#organization'}; d.setdefault('alternateName',['企業到會','商務到会'.replace('会','會')] if zh else ['Business catering','Office catering'])
        return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
    s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
    s=s.replace('aria-label="Kitchen AO 團隊在公司活動現場準備到會食物"','aria-label="Kitchen AO 公司到會活動實景"').replace('aria-label="Kitchen AO team preparing corporate catering at a company event in Hong Kong"','aria-label="Kitchen AO corporate catering at a company event in Hong Kong"')
    return s,rep

for fn,lang in [('zh-rawhtml.html','zh'),('en-rawhtml.html','en')]:
    s=open(os.path.join(D,fn),encoding='utf-8').read()
    o,rep=patch(s,lang)
    open(os.path.join(D,'launch-2026-12',fn),'w',encoding='utf-8').write(o)
    print(fn,rep)
    print('  pexels',o.count('pexels'),'tmp',o.count('ao-tmp'),'arrow',o.count('→'),'〔',o.count('〔'),'示意',o.count('示意'),'sample image',o.count('sample image'))
