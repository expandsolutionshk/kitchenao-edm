/* Kitchen AO 2026 Christmas floating icon + promotion banner (zh / en auto)
   - Floating "XMAS" icon bottom-left (WhatsApp button stays bottom-right)
   - Banner opens only when the icon is clicked (no auto popup)
   - Hidden on cart / checkout / my-account (not shown on the Christmas LP); removes itself after 19 Dec 2026 23:59 HKT (LATE92) */
(function(){
  try{
    var END = Date.parse('2026-12-19T23:59:59+08:00');
    if (Date.now() > END) return;
    var p = location.pathname;
    if (/\/(cart|cart-3|checkout|my-account|my-account-2|wp-admin|wp-login)/.test(decodeURIComponent(p))) return;
    if (/\/catering\/christmas\/?/.test(p)) return; /* 聖誕 LP（中／英）不顯示 */
    if (document.getElementById('ao-x26-fab')) return;
    var en = /^en/i.test(document.documentElement.lang || '') || /^\/en(\/|$)/.test(p);
    var CODE = 'LATE92';
    var T = en ? {
      fab: 'OFFER', title: 'Late Bird · Christmas Sets', head: 'Hours to slow-cook. Minutes to smoke.<br>One second to <span class="wow">WOW</span>',
      lead: '', code: 'LATE BIRD · PROMOTION CODE', copy: 'Copy', copied: 'Copied',
      date: '8% off Christmas Sets<br>Valid until 19 Dec 2026, 23:59', cta: 'Open the Box! It\u2019s Christmas!', more: '', close: 'Close',
      kv: 'https://aoaodelivery.com/wp-content/uploads/2026/11/20-%E5%AF%B6%E7%AE%B1-%E4%BF%AE%E6%AD%A3%E7%99%BD%E9%82%8A-768x768.jpg', home: '/en/#christmas-sets', menu: '/en/product-category/christmas-party-catering-set/'
    } : {
      fab: '優惠', title: '聖誕套餐遲鳥優惠', head: 'Hours to slow-cook. Minutes to smoke.<br>One second to <span class="wow">WOW</span>',
      lead: '慢煮數小時，煙燻數分鐘，開箱驚喜只需一秒。', code: 'LATE BIRD · 遲鳥優惠', copy: '複製', copied: '已複製',
      date: '聖誕套餐 92 折<br>優惠期至 2026.12.19 23:59', cta: 'Open the Box! It\u2019s Christmas!', more: '', close: '關閉',
      kv: 'https://aoaodelivery.com/wp-content/uploads/2026/11/20-%E5%AF%B6%E7%AE%B1-%E4%BF%AE%E6%AD%A3%E7%99%BD%E9%82%8A-768x768.jpg', home: '/#christmas-sets', menu: '/product-category/christmas-party-catering-set/'
    };
    var KB = 'https://aoaodelivery.com/wp-content/uploads/2026/11/20-%E5%AF%B6%E7%AE%B1-%E4%BF%AE%E6%AD%A3%E7%99%BD%E9%82%8A';
    var KVS = KB + '-600x600.jpg 600w, ' + KB + '-768x768.jpg 768w, ' + KB + '-1024x1024.jpg 1024w';
    function track(a){ try{ window.dataLayer = window.dataLayer || []; window.dataLayer.push({event:'xmas26_banner_' + a, promo_id:'late92_xmas2026'}); }catch(e){} }

    var SERIF = 'Baskerville,"Baskerville Old Face","Songti TC","Noto Serif TC",Georgia,serif';
    var SANS = '"Helvetica Neue",Helvetica,Arial,sans-serif';
    var css = ''
    + '#ao-x26-fab{position:fixed;left:18px;bottom:22px;z-index:99990;width:80px;height:80px;border-radius:50%;border:0;padding:0;cursor:pointer;background:#111;box-shadow:0 8px 22px rgba(0,0,0,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:inherit;outline:1px solid #C8A24A;outline-offset:-6px;animation:aoX26In .5s ease both}'
    + '#ao-x26-fab b{font-family:' + SERIF + ';font-style:italic;font-weight:400;font-size:19px;margin-top:-4px;line-height:1;color:#E4C77E;letter-spacing:.02em}'
    + '#ao-x26-fab small{font-family:' + SANS + ';font-size:8px;font-weight:600;color:#fff;margin-top:3px;letter-spacing:.05em;line-height:1.25;text-align:center}'
    + '#ao-x26-fab i{position:absolute;top:-14px;right:-24px;white-space:nowrap;background:#C8A24A;color:#111;font-style:normal;font-family:' + SANS + ';font-size:10.5px;font-weight:800;letter-spacing:.04em;padding:3px 7px;box-shadow:0 2px 6px rgba(0,0,0,.3)}'
    + '#ao-x26-fab:before{content:"";position:absolute;inset:-6px;border-radius:50%;border:1.5px solid rgba(200,162,74,.65);animation:aoX26Ring 2.4s ease-out infinite}'
    + '@keyframes aoX26Ring{0%{transform:scale(.9);opacity:1}100%{transform:scale(1.35);opacity:0}}'
    + '@keyframes aoX26In{from{transform:translateY(30px);opacity:0}to{transform:none;opacity:1}}'
    + '#ao-x26-ov{position:fixed;inset:0;z-index:99995;background:rgba(0,0,0,.72);display:none;align-items:center;justify-content:center;padding:16px}'
    + '#ao-x26-ov.on{display:flex}'
    + '#ao-x26-box{position:relative;width:100%;max-width:380px;max-height:calc(100vh - 32px);overflow-y:auto;background:#111;border:1px solid #C8A24A;box-shadow:0 20px 60px rgba(0,0,0,.5);font-family:inherit;color:#EDE6D8;animation:aoX26Pop .3s ease both}'
    + '@keyframes aoX26Pop{from{transform:scale(.94);opacity:0}to{transform:none;opacity:1}}'
    + '#ao-x26-box .kv{display:block;background:#0a0a0a}#ao-x26-box img{display:block;width:100%;height:auto;aspect-ratio:1/1;max-height:48vh;object-fit:contain;margin:0 auto}'
    + '#ao-x26-x{position:absolute;top:10px;left:10px;width:34px;height:34px;border:1px solid rgba(200,162,74,.7);border-radius:50%;background:rgba(0,0,0,.6);color:#E4C77E;font-size:20px;line-height:1;cursor:pointer;z-index:2}'
    + '#ao-x26-box .bd{padding:18px 20px 22px;text-align:center}'
    + '#ao-x26-box .hd{font-family:' + SERIF + ';font-style:italic;font-size:18px;line-height:1.4;color:#fff;margin:0 0 6px}#ao-x26-box .wow{color:#C8A24A;letter-spacing:.04em}'
    + '#ao-x26-box .ld{font-size:13px;color:#9b948a;letter-spacing:.06em;margin:0 0 14px}'
    + '#ao-x26-box .cd{border:1px solid #C8A24A;padding:4px}'
    + '#ao-x26-box .cd>div{border:1px solid rgba(200,162,74,.35);padding:14px 10px}'
    + '#ao-x26-box .cd small{display:block;padding-left:.3em;font-family:' + SANS + ';font-size:10px;letter-spacing:.3em;color:#C8A24A}'
    + '#ao-x26-box .cd .r{display:flex;align-items:center;justify-content:center;gap:14px;margin:9px 0 0}'
    + '#ao-x26-box .cd strong{padding-left:.24em;font-family:' + SANS + ';font-weight:200;font-size:27px;letter-spacing:.24em;color:#fff;user-select:all}'
    + '#ao-x26-box .cp{cursor:pointer;background:transparent;color:#C8A24A;border:1px solid #C8A24A;border-radius:0;padding:7px 14px;font:inherit;font-size:12px;font-weight:600;letter-spacing:.14em}'
    + '#ao-x26-box .cp.ok,#ao-x26-box .cp:hover{background:#C8A24A;color:#111}'
    + '#ao-x26-box .dt{display:block;margin:10px 0 0;font-size:12.5px;line-height:1.7;color:#9b948a;letter-spacing:.08em}'
    + '#ao-x26-box .b{display:flex;align-items:center;justify-content:center;width:100%;min-height:48px;margin:14px 0 0;border-radius:0;font:inherit;font-size:13.5px;font-weight:600;letter-spacing:.16em;text-decoration:none!important;cursor:pointer}'
    + '#ao-x26-box .gd{background:#C8A24A;border:1px solid #C8A24A;color:#111!important;font-family:' + SERIF + '!important;font-style:italic;font-size:17px!important;font-weight:400!important;letter-spacing:.02em!important}#ao-x26-box .gd:hover{background:#fff;border-color:#fff;opacity:1}'
    + '#ao-x26-box button.ol{background:transparent;border:1px solid rgba(237,230,216,.6);color:#EDE6D8;margin-top:10px}'
    + '#ao-x26-box .b:hover{opacity:.88}'
    + '#ao-x26-box .ob{margin:16px 0 0;font-family:' + SERIF + ';font-style:italic;font-size:19px;line-height:1.3;color:#E4C77E;letter-spacing:.02em}#ao-x26-box .ob:before,#ao-x26-box .ob:after{content:"";display:inline-block;width:22px;height:1px;background:#C8A24A;vertical-align:middle;margin:0 10px}'
    + '@media(max-width:640px){#ao-x26-fab{left:12px;bottom:14px;width:72px;height:72px}#ao-x26-fab b{font-size:16px}#ao-x26-fab small{font-size:7px}#ao-x26-box{max-width:340px}#ao-x26-box img{max-height:44vh}#ao-x26-box .bd{padding:12px 14px 14px}#ao-x26-box .hd{font-size:15px;margin:0 0 4px}#ao-x26-box .ld{font-size:12px;margin:0 0 10px}#ao-x26-box .cd>div{padding:10px 8px}#ao-x26-box .cd small{font-size:9px;letter-spacing:.16em;padding-left:.16em}#ao-x26-box .cd strong{font-size:22px}#ao-x26-box .cd .r{margin:6px 0 0}#ao-x26-box .dt{margin:6px 0 0;font-size:12px}#ao-x26-box .b{margin-top:10px;min-height:46px}#ao-x26-box .gd{font-size:16px!important}}'
    + '@media(prefers-reduced-motion:reduce){#ao-x26-fab,#ao-x26-fab:before,#ao-x26-box{animation:none}}';
    var st = document.createElement('style'); st.id = 'ao-x26-css'; st.textContent = css; document.head.appendChild(st);

    var fab = document.createElement('button');
    fab.id = 'ao-x26-fab'; fab.type = 'button'; fab.setAttribute('aria-label', T.title);
    fab.setAttribute('data-no-translation', '');
    fab.innerHTML = '<i>' + (en ? '8% OFF' : '92 折') + '</i><b>Xmas</b><small>LATE<br>BIRD</small>';

    var ov = document.createElement('div');
    ov.id = 'ao-x26-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-label', T.title);
    ov.setAttribute('data-no-translation', '');
    ov.innerHTML = '<div id="ao-x26-box"><button type="button" id="ao-x26-x" aria-label="' + T.close + '">×</button>'
      + '<a class="kv" href="' + T.menu + '"><img src="' + T.kv + '" srcset="' + KVS + '" sizes="(max-width:640px) 340px, 400px" alt="' + T.title + '" width="768" height="768" decoding="async"></a>'
      + '<div class="bd"><p class="hd">' + T.head + '</p>' + (T.lead ? '<p class="ld">' + T.lead + '</p>' : '')
      + '<div class="cd"><div><small>' + T.code + '</small><div class="r"><strong>' + CODE + '</strong></div>'
      + '<span class="dt">' + T.date + '</span></div></div>'
      + '<p class="ob">' + T.cta + '</p></div></div>';

    function open(src){ ov.classList.add('on'); track('open_' + src); }
    function close(){ ov.classList.remove('on'); track('close'); }
    fab.addEventListener('click', function(){ open('icon'); });
    ov.addEventListener('click', function(e){ if (e.target === ov) close(); });
    document.addEventListener('keydown', function(e){ if (e.key === 'Escape' && ov.classList.contains('on')) close(); });

    function mount(){
      document.body.appendChild(fab); document.body.appendChild(ov);
      document.getElementById('ao-x26-x').addEventListener('click', close);
      [].forEach.call(ov.querySelectorAll('a'), function(a){ a.addEventListener('click', function(){ track('click_kv'); }); });
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount); else mount();
    /* 預載寶箱圖：頁面載入完成後先在背景下載，撳 icon 時即時顯示 */
    function preload(){ try{ var im = new Image(); im.decoding = 'async'; im.srcset = KVS; im.sizes = (window.innerWidth <= 640 ? '340px' : '400px'); im.src = T.kv; }catch(e){} }
    if (document.readyState === 'complete') setTimeout(preload, 1200); else window.addEventListener('load', function(){ setTimeout(preload, 1200); });
    fab.addEventListener('mouseenter', preload, {once:true}); fab.addEventListener('touchstart', preload, {once:true, passive:true});
  }catch(err){}
})();
