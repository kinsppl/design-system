// The design pages: the brand tiles (light or dark) and the product tabs. Products do not need this file: they set class="dark-mode" themselves.
// Links: ?mode=dark, ?product=kinsmusic, or #footer-like ids. The last choice is kept on this phone.
(() => {
  const all = s => [...document.querySelectorAll(s)], modeOf = { kinsppl: 'light', kinsmusic: 'light', map: 'dark' };
  const save = (k, v) => { try { localStorage.setItem(k, v); } catch {} }, saved = k => { try { return localStorage.getItem(k); } catch {} };
  let mode, product;
  const draw = () => {
    if (modeOf[product] && modeOf[product] !== mode) product = 'shared';
    document.body.classList.toggle('dark-mode', mode === 'dark'); document.body.dataset.product = product;
    all('[data-mode]').forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === mode)); all('button[data-product]').forEach(b => b.setAttribute('aria-pressed', b.dataset.product === product));
    window.kinsSlide?.();   // titles that were hidden can move now
  };
  const link = () => { if (all('button[data-product]').length) history.replaceState(null, '', `?mode=${mode}&product=${product}`); };
  const jump = () => { const s = location.hash.length > 1 && document.getElementById(location.hash.slice(1))?.closest('section[data-in]'); if (!s) return; product = s.dataset.in; if (modeOf[product]) mode = modeOf[product]; else if (s.classList.contains('only-light')) mode = 'light'; draw(); document.getElementById(location.hash.slice(1)).scrollIntoView(); };
  const q = new URLSearchParams(location.search); product = q.get('product') || saved('product') || 'shared'; if (!modeOf[product]) product = 'shared';
  mode = q.get('mode') || (q.get('product') && modeOf[product]) || saved('mode'); mode = mode === 'dark' ? 'dark' : 'light';
  all('[data-mode]').forEach(b => b.onclick = () => { mode = b.dataset.mode; draw(); save('mode', mode); save('product', product); link(); });
  all('button[data-product]').forEach(b => b.onclick = () => { product = b.dataset.product; draw(); save('product', product); link(); });
  draw(); jump(); addEventListener('hashchange', jump);
})();
