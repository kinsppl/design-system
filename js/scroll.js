// The scroll button of the design pages. A tap goes to the next section that is not fully on the screen, and a step is never small.
// Near the end it turns into one chevron up, which goes back to the top.
(() => {
  const line = d => `<path d="${d}"/>`, svg = (c, d) => `<svg class="${c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const b = document.createElement('button'); b.type = 'button'; b.className = 'scroller gl1 tap';
  b.innerHTML = svg('down', line('M6 5.500l6 6 6-6') + line('M6 12.500l6 6 6-6')) + svg('up', line('M6 15l6-6 6 6')); document.body.append(b);
  const calm = matchMedia('(prefers-reduced-motion: reduce)'); let goal = null, timer;
  const end = () => document.documentElement.scrollHeight - innerHeight;
  const next = y => [...document.querySelectorAll('main > section')].filter(s => s.offsetHeight).map(s => [Math.round(s.getBoundingClientRect().top + scrollY - 8), s.offsetHeight]).find(([t, h]) => t >= y + innerHeight * .35 && t + h > y + innerHeight)?.[0];
  const draw = () => { const y = goal ?? scrollY, up = end() > 0 && (y >= end() - innerHeight * .4 || next(y) === undefined); b.classList.toggle('end', up); b.setAttribute('aria-label', up ? 'Back to the top' : 'Next section'); b.hidden = end() < innerHeight * .5; };
  const go = y => { goal = Math.max(0, Math.min(y, end())); scrollTo({ top: goal, behavior: calm.matches ? 'auto' : 'smooth' }); draw(); clearTimeout(timer); timer = setTimeout(rest, 1500); };
  const rest = () => { goal = null; clearTimeout(timer); draw(); };
  b.onclick = () => go(b.classList.contains('end') ? 0 : next(goal ?? scrollY));
  addEventListener('scrollend', rest); addEventListener('scroll', draw, { passive: true }); addEventListener('resize', draw); addEventListener('wheel', rest, { passive: true }); addEventListener('touchmove', rest, { passive: true });
  new ResizeObserver(draw).observe(document.body); draw();
})();
