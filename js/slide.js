// M1 Slide: one behaviour for everything that is too long for its line (names, titles, one-liners, pill rows).
// Timing is Kinsmusic's song title: 34 px a second, 2 s still at the end, back, 3 s rest, again.
// In one card the lines take turns, top to bottom. A finger can always swipe the line; it then waits 2 s.
// Text that fits never moves. With "reduce motion" on, nothing moves by itself.
(() => {
  const SPEED = 34, STAY = 2000, AGAIN = 3000, START = 300;
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const room = el => el.scrollWidth - el.clientWidth;
  const seen = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.top >= 0 && r.bottom <= innerHeight && r.left >= -1 && r.right <= innerWidth + 1; };

  // Two-line titles (data-lines="2"): line 1 stays still, the rest goes on line 2, which slides.
  function split(h) {
    const all = h.dataset.text || (h.dataset.text = h.textContent.trim()), words = all.split(/\s+/);
    h.textContent = ''; const a = document.createElement('span'), b = document.createElement('span');
    a.className = 'line-1'; b.className = 'slide'; h.append(a, b); h.setAttribute('aria-label', all);
    let n = 0; do { a.textContent = words.slice(0, ++n).join(' '); } while (n < words.length && a.scrollWidth <= h.clientWidth);
    if (a.scrollWidth > h.clientWidth && n > 1) a.textContent = words.slice(0, --n).join(' ');
    b.textContent = words.slice(n).join(' '); if (!b.textContent) b.remove();
  }
  // Names (data-lines="name"): first name on line 1, the rest on line 2. Each line can slide.
  function name(h) {
    const all = h.textContent.trim(), i = all.lastIndexOf(' '), parts = i < 0 ? [all] : [all.slice(0, i), all.slice(i + 1)];
    h.textContent = ''; h.setAttribute('aria-label', all);
    parts.forEach((t, n) => { const e = document.createElement('span'); e.className = n ? 'slide' : 'slide line-1'; e.textContent = t; h.append(e); });
  }
  const edges = el => { el.classList.toggle('more-left', el.scrollLeft > 1); el.classList.toggle('more-right', el.scrollLeft < room(el) - 1); };

  async function move(el, to) {
    while (el.isConnected) {
      if (el.touched) { const t = el.touched; await wait(STAY); if (el.touched === t) el.touched = 0; continue; }
      const from = el.scrollLeft, goal = to(); if (Math.abs(goal - from) < 1) return;
      const time = Math.abs(goal - from) / SPEED * 1000, t0 = performance.now();
      await new Promise(done => { const step = () => {
        if (el.touched) return done();
        const p = Math.min(1, (performance.now() - t0) / time);
        el.scrollLeft = from + (goal - from) * (0.5 - Math.cos(Math.PI * p) / 2);
        p < 1 ? requestAnimationFrame(step) : done();
      }; requestAnimationFrame(step); });
      if (!el.touched) return;
    }
  }
  async function run(card) {
    await wait(START);
    while (card.isConnected) {
      let moved = false;
      if (!calm.matches && !document.hidden) for (const el of card.querySelectorAll('.slide')) {
        if (room(el) < 2 || !seen(el)) continue;
        moved = true; await move(el, () => room(el)); await wait(STAY); await move(el, () => 0);
      }
      await wait(moved ? AGAIN : 500);
    }
  }
  function setup() {
    document.querySelectorAll('[data-lines="2"]').forEach(split);
    document.querySelectorAll('[data-lines="name"]').forEach(name);
    const cards = new Set();
    document.querySelectorAll('.slide').forEach(el => {
      edges(el); el.addEventListener('scroll', () => edges(el), { passive: true });
      for (const e of ['touchstart', 'touchmove', 'wheel', 'pointerdown']) el.addEventListener(e, () => { el.touched = performance.now(); }, { passive: true });
      cards.add(el.closest('.card') || el.parentElement);
    });
    cards.forEach(run);
  }
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(setup);
})();
