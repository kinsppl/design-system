// The Light and Dark switch of the design pages. Products do not need it: they set class="dark-mode" themselves.
// ?mode=dark opens in dark. The last choice is kept on this phone.
(() => {
  const set = (m, keep) => { document.body.classList.toggle('dark-mode', m === 'dark'); document.querySelectorAll('[data-mode]').forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === m)); if (keep) try { localStorage.setItem('mode', m); } catch {} };
  let m = new URLSearchParams(location.search).get('mode'); if (!m) try { m = localStorage.getItem('mode'); } catch {}
  document.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => set(b.dataset.mode, true));
  set(m === 'dark' ? 'dark' : 'light');
})();
