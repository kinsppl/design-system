// B1 Ring: plays the recorded silver colours around every .btn.ring, .ringline and .ring-fill. Same picture and timing as Kinsmusic.
(() => {
  const all = document.querySelectorAll('.btn.ring, .ringline, .ring-fill'); if (!all.length) return;
  const img = new Image(), reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  img.onload = () => {
    const c = document.createElement('canvas'), w = c.width = img.width, h = c.height = img.height, x = c.getContext('2d');
    x.drawImage(img, 0, 0); const d = x.getImageData(0, 0, w, h).data;
    const FPS = 60, FADE = .4, len = h / FPS;
    const paint = s => {
      let t = s % (len + FADE), i, j, m;
      if (t <= (h - 1) / FPS) { i = Math.floor(t * FPS); j = (i + 1) % h; m = t * FPS - i; }
      else { i = h - 1; j = 0; m = Math.min(1, (t - (h - 1) / FPS) / (FADE + 1 / FPS)); }
      let g = 'conic-gradient(from 0deg';
      for (let a = 0; a <= w; a += 4) { const p = (i * w + a % w) * 4, q = (j * w + a % w) * 4; g += `,rgb(${[0, 1, 2].map(k => d[p + k] + (d[q + k] - d[p + k]) * m | 0)}) ${a * 360 / w}deg`; }
      all.forEach(e => e.style.setProperty('--ring', g + ')'));
    };
    paint(0); if (reduced) return;
    let last = 0; const tick = n => { if (!document.hidden && n - last > 66) { last = n; paint(n / 1000); } requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  };
  img.src = 'assets/ring.png';
})();
