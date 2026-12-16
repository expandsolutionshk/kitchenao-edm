/* Kitchen AO xmas supply box on Christmas product pages (12.12 - 12.31). Styles are in Additional CSS. */
(function () {
	function run() {
		if (Date.now() > Date.parse('2027-01-01T00:00:00+08:00')) return;
		var sd = document.querySelector('.woocommerce-product-details__short-description');
		if (!sd || sd.querySelector('.ao-xnew')) return;
		var prod = document.querySelector('div.product') || document.body;
		var cls = ' ' + prod.className + ' ' + document.body.className + ' ';
		var cats = ['christmas-party-catering-set', 'twin-treasures-chicken-beef', 'golden-roast-chicken', 'treasure-box-beef', 'christmas-add-ons'];
		var hit = cats.some(function (c) { return cls.indexOf(' product_cat-' + c + ' ') > -1; });
		if (!hit) return;
		var en = /^en/i.test(document.documentElement.lang || '');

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
		sum.appendChild(el('span', 'm', en ? 'Details' : '詳情'));
		box.appendChild(sum);

		var bd = el('div', 'bd');
		var ul = el('ul');
		if (en) {
			ul.appendChild(el('li', 'hl', 'Christmas sets are now available until 31 December, in time for year-end and New Year parties.'));
			ul.appendChild(el('li', '', 'Other sets and à la carte items are available as usual until 19 December.'));
			var l3 = el('li', '', 'Apart from corporate orders, ');
			l3.appendChild(link('Christmas sets', '/en/product-category/christmas-party-catering-set/'));
			l3.appendChild(document.createTextNode(' are not available on other dates.'));
			ul.appendChild(l3);
			var l4 = el('li', '', 'Availability will be updated on our website. Please see ');
			l4.appendChild(link('Delivery Info', '/en/delivery/'));
			l4.appendChild(document.createTextNode('.'));
			ul.appendChild(l4);
		} else {
			ul.appendChild(el('li', 'hl', '聖誕套餐供應期已延長至 12 月 31 日，年終派對及除夕聚會都可預訂。'));
			ul.appendChild(el('li', '', '12 月 19 日前，其他套餐及單點照常供應。'));
			var z3 = el('li', '', '除企業訂單外，其他日子不供應');
			z3.appendChild(link('聖誕套餐', '/product-category/christmas-party-catering-set/'));
			z3.appendChild(document.createTextNode('。'));
			ul.appendChild(z3);
			var z4 = el('li', '', '套餐供應情況會持續於網站更新，請密切留意網站內容及參閱');
			z4.appendChild(link('送貨需知', '/delivery/'));
			z4.appendChild(document.createTextNode('。'));
			ul.appendChild(z4);
		}
		bd.appendChild(ul);
		box.appendChild(bd);

		var old = sd.querySelectorAll('details.ao-xdate');
		for (var i = 0; i !== old.length; i++) { if (old[i] !== box) old[i].parentNode.removeChild(old[i]); }
		sd.appendChild(box);
	}
	if (document.readyState !== 'loading') run();
	else document.addEventListener('DOMContentLoaded', run);
})();
