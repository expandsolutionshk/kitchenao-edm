/* Kitchen AO product page notice on ALL product pages: xmas sets extended to 12.31 + other sets paused 12.23 - 12.27 (auto hides after 12.27) + fully booked slots 24/25 Dec (auto hides after 12.25). Styles: Additional CSS + inline. */
(function () {
	var NOW = Date.now();
	var PAUSE_SHOW = NOW > Date.parse('2026-12-27T23:59:59+08:00') ? false : true;
	var FULL_SHOW = NOW > Date.parse('2026-12-25T23:59:59+08:00') ? false : true; /* 已滿額時段，12/25 後自動隱藏 */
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
	/* 三行提示：同一字款、顏色及圖示欄，左邊對齊 */
	function noteLine(cls, icon, txt) {
		var d = el('span', cls);
		d.style.cssText = 'display:flex;align-items:flex-start;gap:9px;flex-basis:100%;width:100%;margin:0;font-size:13px;font-weight:600;line-height:20px;color:#EDE6D8;letter-spacing:.03em;text-align:left';
		var box = el('span', '');
		box.style.cssText = 'flex:none;display:flex;align-items:center;justify-content:center;width:18px;height:20px';
		box.appendChild(icon);
		d.appendChild(box);
		d.appendChild(el('span', '', txt));
		return d;
	}
	function pauseLine(en) {
		var ic = el('span', '', '!');
		ic.style.cssText = 'display:flex;align-items:center;justify-content:center;width:15px;height:15px;border-radius:50%;background:#E0604F;color:#fff;font-size:10px;font-weight:900;line-height:1';
		return noteLine('ao-pause', ic, en ? 'Except Christmas sets, other sets and à la carte items are unavailable from 23 to 27 Dec.' : '除聖誕套餐外，12 月 23 至 27 日其他套餐及單點暫停供應');
	}
	function fullLine(en) {
		var ic = el('span', '');
		ic.style.cssText = 'display:block;width:9px;height:9px;border-radius:50%;background:#E4C77E;box-shadow:0 0 0 3px rgba(228,199,126,.25)';
		return noteLine('ao-full', ic, en ? 'Some delivery slots on 24 & 25 Dec are fully booked' : '12 月 24 及 25 日部分送貨時段已滿額');
	}
	function soldLine(en) {
		var ic = el('span', '', '🥧');
		ic.style.cssText = 'display:block;font-size:15px;line-height:1';
		return noteLine('ao-sold', ic, en ? 'Christmas Reindeer Crunchy Pistachio Chocolate Tart is sold out 🦌' : '「聖誕馴鹿脆脆開心果朱古力撻」已售罄 🦌');
	}
	function fullItem(en) {
		var li = el('li', 'hl');
		li.appendChild(el('b', '', en ? 'Thank you for your support. These delivery slots are now fully booked:' : '多謝各位支持，以下送貨時段已滿額：'));
		var s = el('span', '');
		s.style.cssText = 'display:block;margin-top:4px';
		s.appendChild(el('span', '', en ? '24 Dec (Christmas Eve): 17:30–19:30, 18:30–20:30' : '12 月 24 日（平安夜）：17:30–19:30、18:30–20:30'));
		s.appendChild(el('br'));
		s.appendChild(el('span', '', en ? '25 Dec (Christmas Day): 17:30–19:30' : '12 月 25 日（聖誕節）：17:30–19:30'));
		s.appendChild(el('br'));
		s.appendChild(el('span', '', en ? 'Other time slots are still available at checkout.' : '其他時段仍可預訂，請於落單時選擇送貨時間。'));
		li.appendChild(s);
		return li;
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
		st.style.cssText = 'display:inline-block;width:8px;height:8px;background:#C8A24A;transform:rotate(45deg);margin:0 5px;flex:none';
		sum.appendChild(st);
		sum.appendChild(el('b', 'ext', en ? 'Extended' : '延長供應'));
		var t = el('span', '', en ? 'Christmas sets ' : '聖誕套餐 ');
		t.appendChild(el('i', '', '12.12 – 12.31'));
		if (!en) t.appendChild(document.createTextNode(' 供應'));
		sum.appendChild(t);
		if (PAUSE_SHOW) sum.appendChild(pauseLine(en));
		if (FULL_SHOW) sum.appendChild(fullLine(en));
		sum.appendChild(soldLine(en));
		sum.appendChild(el('span', 'm', en ? 'Details' : '詳情'));
		box.appendChild(sum);

		var bd = el('div', 'bd');
		var ul = el('ul');
		if (FULL_SHOW) ul.appendChild(fullItem(en));
		if (en) {
			ul.appendChild(el('li', 'hl', 'Christmas sets are now available until 31 December, in time for year-end and New Year parties.'));
			if (PAUSE_SHOW) {
				var e2 = el('li', 'hl', 'Except Christmas sets, other sets and à la carte items are unavailable from 23 to 27 Dec. Corporate orders: ');
				e2.appendChild(waLink(en));
				ul.appendChild(e2);
			}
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
