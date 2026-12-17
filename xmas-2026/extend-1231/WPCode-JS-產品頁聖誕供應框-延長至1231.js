/* Kitchen AO product page notice on ALL product pages: xmas sets extended to 12.31 + other sets paused 12.23 - 12.27 (auto hides after 12.27). Styles: Additional CSS + inline. */
(function () {
	var NOW = Date.now();
	var PAUSE_SHOW = NOW > Date.parse('2026-12-27T23:59:59+08:00') ? false : true;
	var WA = 'https://wa.me/85269011987?text=';

	function el(tag, c, txt) {
		var e = document.createElement(tag);
		if (c) e.className = c;
		if (txt) e.textContent = txt;
		return e;
	}
	function link(txt, href) {
		var a = el('a', '', txt);
		a.href = href;
		a.target = '_blank';
		a.rel = 'noopener';
		return a;
	}
	function pauseLine(en) {
		var d = el('span', 'ao-pause');
		d.style.cssText = 'display:flex;align-items:flex-start;gap:7px;flex-basis:100%;width:100%;margin:2px 0 0;font-size:13px;font-weight:700;line-height:1.5;color:#F6D2C8;letter-spacing:.03em';
		var ic = el('span', '', '!');
		ic.style.cssText = 'flex:none;display:inline-flex;align-items:center;justify-content:center;width:16px;height:16px;margin-top:2px;border-radius:50%;background:#E0604F;color:#fff;font-size:11px;font-weight:900;line-height:1';
		d.appendChild(ic);
		d.appendChild(el('span', '', en ? 'Except Christmas sets, other sets and à la carte items are unavailable from 23 to 27 Dec.' : '除聖誕套餐外，12 月 23 至 27 日其他套餐及單點暫停供應'));
		return d;
	}
	function waLink(en) {
		var a = link(en ? 'Contact our corporate team ›' : '客服專員查詢 ›', WA + encodeURIComponent(en ? 'Hi, I would like to ask about a corporate order for 23 to 27 Dec.' : '你好，我想查詢 12 月 23 至 27 日企業訂單。'));
		return a;
	}

	function run() {
		if (NOW > Date.parse('2027-01-01T00:00:00+08:00')) return;
		var sd = document.querySelector('.woocommerce-product-details__short-description');
		if (!sd || sd.querySelector('.ao-xnew')) return;
		var en = /^en/i.test(document.documentElement.lang || '');
		var old = sd.querySelectorAll('details.ao-xdate');
		for (var i = 0; i !== old.length; i++) old[i].parentNode.removeChild(old[i]);

		/* ---------- same box on all product pages (Christmas sets and other products) ---------- */
		var box = el('details', 'ao-xdate ao-xnew');
		var sum = el('summary');
		var st = el('span', 'st');
		st.style.cssText = 'display:inline-block;width:8px;height:8px;background:#C8A24A;transform:rotate(45deg);margin:0 3px;flex:none';
		sum.appendChild(st);
		sum.appendChild(el('b', 'ext', en ? 'Extended' : '延長供應'));
		var t = el('span', '', en ? 'Christmas sets ' : '聖誕套餐 ');
		t.appendChild(el('i', '', '12.12 – 12.31'));
		if (!en) t.appendChild(document.createTextNode(' 供應'));
		sum.appendChild(t);
		if (PAUSE_SHOW) sum.appendChild(pauseLine(en));
		sum.appendChild(el('span', 'm', en ? 'Details' : '詳情'));
		box.appendChild(sum);

		var bd = el('div', 'bd');
		var ul = el('ul');
		if (en) {
			ul.appendChild(el('li', 'hl', 'Christmas sets are now available until 31 December, in time for year-end and New Year parties.'));
			if (PAUSE_SHOW) {
				var e2 = el('li', 'hl', 'Except Christmas sets, other sets and à la carte items are unavailable from 23 to 27 Dec. Corporate orders: ');
				e2.appendChild(waLink(en));
				ul.appendChild(e2);
			}
			ul.appendChild(el('li', '', 'Other sets and à la carte items are available as usual until 19 December.'));
			var l4 = el('li', '', 'Availability will be updated on our website. Please see ');
			l4.appendChild(link('Delivery Info', '/en/delivery/'));
			l4.appendChild(document.createTextNode('.'));
			ul.appendChild(l4);
		} else {
			ul.appendChild(el('li', 'hl', '聖誕套餐供應期已延長至 12 月 31 日，年終派對及除夕聚會都可預訂。'));
			if (PAUSE_SHOW) {
				var z2 = el('li', 'hl', '除聖誕套餐外，12 月 23 至 27 日其他套餐及單點暫停供應；企業訂單請聯絡');
				z2.appendChild(waLink(en));
				ul.appendChild(z2);
			}
			ul.appendChild(el('li', '', '12 月 19 日前，其他套餐及單點照常供應。'));
			var z4 = el('li', '', '套餐供應情況會持續於網站更新，請密切留意網站內容及參閱');
			z4.appendChild(link('送貨需知', '/delivery/'));
			z4.appendChild(document.createTextNode('。'));
			ul.appendChild(z4);
		}
		bd.appendChild(ul);
		box.appendChild(bd);
		sd.appendChild(box);
	}
	if (document.readyState !== 'loading') run();
	else document.addEventListener('DOMContentLoaded', run);
})();
