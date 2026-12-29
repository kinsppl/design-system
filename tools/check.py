"""Checks a page against the Kinsppl design system. No opinions: every rule passes or fails.

  python3 tools/check.py [--dark] page.html [page2.html ...]        (--dark checks the same page in dark mode. Needs: pip install playwright)

Rules: text styles, text colours, button heights, contrast (WCAG AA 4.5:1), tap size, no sideways overflow, no missing pictures, no blurred layer inside round corners (Safari shows it square).
Text on photos (.card) is checked for size only: its background is a picture."""
import sys, json
from playwright.sync_api import sync_playwright

TEXT = {'600/12','700/40','700/28','600/22','600/18','600/16','500/16','400/16','400/15','500/14','600/13','400/13','600/15'}  # 600/15 = B1 Ring in the top bar
COLOURS = {'122,107,43,1','255,255,255,0.75','0,13,51,1','0,13,51,0.65','255,255,255,1','11,79,43,1','107,71,0,1','192,38,45,1','143,29,34,1','31,31,31,1'}  # 31,31,31 = Google's own button
DARK = {'122,107,43,1','255,255,255,1','255,255,255,0.75','0,0,0,1','0,13,51,1','29,34,48,1','74,222,128,1','255,212,121,1','255,154,143,1','31,31,31,1'}  # dark mode. 0,13,51 = only on B1 Ring, whose face stays silver
KM_TEXT = {'600/17','500/16','500/15','600/14','500/14','400/14','600/11','500/11','500/12','600/34','600/72','500/24'}   # only inside .km: Kinsmusic, copied from the live page
KM_COLOURS = {'255,255,255,0.65','194,65,110,1','153,53,86,1','74,74,74,1','46,75,145,1','29,107,52,1'}
HEIGHTS = {32, 40, 44, 48, 64}   # small, tab and choice, top bar, button; 64 = experience tile

JS = r"""() => {
  const out = {text:{}, colour:{}, height:{}, contrast:[], tap:[], overflow:[], picture:[], corners:[]};
  const rgba = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0],m[1],m[2],m[3] ?? 1]; };
  const over = (a,b) => [0,1,2].map(i => a[i]*a[3] + b[i]*(1-a[3])).concat(1);
  const photo = e => { if (e.closest('[data-photo]')) return true; for (let n=e; n; n=n.parentElement) if (getComputedStyle(n).backgroundImage.includes('url(')) return true; return false; };
  const scrolls = e => { for (let n=e.parentElement; n && n!==document.body; n=n.parentElement) if (/auto|scroll/.test(getComputedStyle(n).overflowX)) return true; return false; };
  const lum = c => { const f = c.slice(0,3).map(v => (v/=255) <= .03928 ? v/12.92 : ((v+.055)/1.055)**2.4); return .2126*f[0]+.7152*f[1]+.0722*f[2]; };
  const back = e => { const st=[]; for (let n=e; n; n=n.parentElement) { const c = rgba(getComputedStyle(n).backgroundColor); if (c[3]) st.push(c); if (c[3]===1) break; } let b=[255,255,255,1]; for (const c of st.reverse()) b = over(c,b); return b; };
  for (const e of document.querySelectorAll('body *')) {
    if (e.closest('[data-skip]') || !e.getClientRects().length) continue;
    const s = getComputedStyle(e), r = e.getBoundingClientRect(), own = [...e.childNodes].some(n => n.nodeType===3 && n.textContent.trim()) || (/INPUT|TEXTAREA/.test(e.tagName) && !/checkbox|radio/.test(e.type));
    const off = e.closest(':disabled,.is-off,.is-pressed'), name = ((e.textContent || e.placeholder || String(e.className))+'').trim().slice(0,30);
    if (own && s.visibility !== 'hidden' && r.width > 1) {
      const km = e.closest('.km') ? 'km ' : '', k = km + s.fontWeight + '/' + parseFloat(s.fontSize); out.text[k] ??= name;
      if (!e.closest('.card,.k-card')) { const c = rgba(s.color); out.colour[km + c.join()] ??= name;
        if (!off && !e.closest('.gl2,.btn.dark,.k-gl2,.k-btn.k-dark') && !photo(e)) { const b = back(e), f = over(c,b), x = lum(f), y = lum(b), q = (Math.max(x,y)+.05)/(Math.min(x,y)+.05); if (q < 4.5) out.contrast.push(name + ' ' + q.toFixed(2)); } }
    }
    if (e.matches('.btn,.profile-pill,.tabs button,.k-btn,.k-profile-pill,.k-tabs button')) out.height[Math.round(e.offsetHeight)] ??= name;
    if (e.matches('button,a[href],input,textarea') && !e.closest('p,label') && (r.width < 24 || r.height < 24)) out.tap.push(name);
    if (r.right > innerWidth + 1 && !e.closest('.card,.k-card') && !scrolls(e)) out.overflow.push(name);
    // Safari does not cut a blurred layer to its parent's round corners
    if (s.filter.includes('blur')) for (let n=e.parentElement; n; n=n.parentElement) { const c = getComputedStyle(n); if (c.overflowX !== 'visible' && parseFloat(c.borderTopLeftRadius)) { out.corners.push(e.className); break; } }
    if (e.tagName === 'IMG' && e.complete && !e.naturalWidth) out.picture.push(e.src.slice(-40));
  }
  return out;
}"""

def judge(o, colours=COLOURS):
    bad = []
    bad += [f'text style {k} ("{v}")' for k, v in o['text'].items() if not (k in TEXT or k[:3] == 'km ' and k[3:] in TEXT | KM_TEXT)]
    bad += [f'text colour {k} ("{v}")' for k, v in o['colour'].items() if not (k in colours or k[:3] == 'km ' and k[3:] in colours | KM_COLOURS)]
    bad += [f'button height {k} ("{v}")' for k, v in o['height'].items() if int(k) not in HEIGHTS]
    for k in ('contrast', 'tap', 'overflow', 'picture', 'corners'): bad += [f'{k}: {v}' for v in dict.fromkeys(o[k])]
    return bad

if __name__ == '__main__':
    fails = 0
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': 390, 'height': 844})
        dark = '--dark' in sys.argv
        for u in [a for a in sys.argv[1:] if a != '--dark']:
            import os
            g.goto(u if '://' in u else 'file://' + os.path.abspath(u)); g.wait_for_timeout(1200)
            if dark: g.evaluate("document.body.classList.add('dark-mode')"); g.wait_for_timeout(300)
            g.evaluate("document.body.removeAttribute('data-product')"); g.wait_for_timeout(200)   # every product at once
            bad = judge(g.evaluate(JS), DARK if dark else COLOURS); fails += len(bad)
            print('PASS' if not bad else 'FAIL', u, '(dark)' if dark else ''); [print('   ', x) for x in bad]
        b.close()
    sys.exit(1 if fails else 0)
