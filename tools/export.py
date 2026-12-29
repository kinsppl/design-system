"""Makes dist/kinsppl.css and dist/kinsppl.js: every part, with "k-" in front of each class and variable,
so another site can load them without changing its own styles.   python3 tools/export.py"""
import re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
css = '\n'.join(open(f'css/{f}.css').read() for f in ('tokens', 'glass', 'buttons', 'parts', 'sheet', 'page', 'music', 'dark'))
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
css = re.sub(r'\.([a-z][\w-]*)(?=[^{}]*\{)', r'.k-\1', css)
css = re.sub(r'--([a-z])', r'--k-\1', css)
# element styles stay inside k- parts
css = re.sub(r'(^|[,}\n]\s*)(h2|h3|p)\.k-', r'\1\2.k-', css)
css = re.sub(r'\n\s*\n+', '\n', css)
js = open('js/slide.js').read() + '\n' + open('js/ring.js').read()
for c in ('slide', 'rise', 'card', 'btn', 'ring', 'ringline', 'ring-fill'): js = re.sub(rf"(['\"\s.])\.{c}\b", rf"\1.k-{c}", js)
for c in ('rise', 'two', 'slide', 'more-left', 'more-right', 'dragging'): js = js.replace(f"'{c}'", f"'k-{c}'")
js = js.replace("'.btn.ring'", "'.k-btn.k-ring'").replace(".k-btn.ring", ".k-btn.k-ring").replace("'--ring'", "'--k-ring'")
js = js.replace("img.src = 'assets/ring.png'", "img.src = 'assets/kinsppl/ring.png'")
os.makedirs('dist', exist_ok=True)
note = 'Made by tools/export.py in kinsppl/design-system. Do not edit here: change the design system, then export again.'
open('dist/kinsppl.css', 'w').write(f'/* {note} */\n{css.strip()}\n'); open('dist/kinsppl.js', 'w').write(f'// {note}\n{js}')
