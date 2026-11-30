"""Round 2 prototypes: the real 2.5.0 pages with override CSS and a little script, screenshotted for the canvas.
Rows: wide screens (today, A pinned facts, B wider picture), the type scale (today, proposed), the meta line (today, proposed)."""
import pathlib, json
from playwright.sync_api import sync_playwright
R = pathlib.Path('C:/Dev/html-explainer-skill'); EX = R / 'skills/glance-explainer/examples'
OUT = pathlib.Path(__file__).resolve().parent / 'shots'; OUT.mkdir(exist_ok=True)

WIDE_A_CSS = """
@media (min-width: 1500px) {
  .page { width: min(100% - 4rem, 1480px); grid-template-columns: var(--rail) minmax(0, 843px) 300px; justify-content: center; }
  .page > main { grid-column: 2; }
  .page > .side { grid-column: 3; grid-row: 1; position: sticky; top: 1.5rem; align-self: start; padding: 1rem 1.1rem 1.1rem; background: var(--card); border: 1px solid var(--line); border-left: 4px solid var(--memory-line); border-radius: var(--r-comp); }
  .side .cap { margin: 0 0 .5rem; font: 600 .778rem/1.4 var(--font-head); color: var(--ink-soft); }
  .side ol { list-style: none; margin: 0; padding: 0; counter-reset: k; }
  .side li { counter-increment: k; display: grid; grid-template-columns: 1.2rem minmax(0, 1fr); gap: .5rem; padding: .6rem 0; font-size: .889rem; line-height: 1.4; max-width: none; }
  .side li + li { border-top: 1px solid var(--line); }
  .side li::before { content: counter(k); font: 700 .889rem/1.4 var(--font-head); }
  main > .keep { display: none; }
}
"""
WIDE_A_JS = """() => { const keep = document.querySelector('main > .keep'), page = document.querySelector('.page'); if (!keep || !page) return;
  const side = document.createElement('aside'); side.className = 'side'; side.setAttribute('aria-label', 'Keep in your head');
  const cap = document.createElement('p'); cap.className = 'cap'; cap.textContent = (keep.querySelector('strong, b')?.textContent || 'Keep in your head').trim();
  const ol = document.createElement('ol'); keep.querySelectorAll('li').forEach(li => { const n = document.createElement('li'); const s = document.createElement('span'); s.innerHTML = li.innerHTML; n.append(s); ol.append(n); });
  side.append(cap, ol); page.append(side); }"""
WIDE_B_CSS = """
@media (min-width: 1500px) {
  :root { --wide: 1400px; }
  main > .answer { max-width: 56rem; }
}
"""
META_CSS = """
.topline { display: grid !important; grid-template-columns: minmax(0, 1fr) auto; column-gap: .75rem; row-gap: .15rem; align-items: center; }
.topline > .type-mark { position: static !important; grid-column: 1; grid-row: 1; }
.topline-text { display: contents !important; }
.topline-text::before { content: none !important; }
.topline-text > .kicker { grid-column: 1; grid-row: 1; margin: 0 0 0 38px !important; align-self: center; }
.topline > .type-mark { margin-right: -28px; align-self: center; }
.topline > .tools-bar { position: static !important; grid-column: 2; grid-row: 1; }
.topline-text > .meta { display: flex !important; flex-wrap: wrap; gap: 0 1rem; grid-column: 1 / -1; grid-row: 2; margin: 0 !important; }
.topline-text > .meta > * { margin: 0 !important; }
"""
SNAP_JS = """(phone) => { const items = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const p = w.currentNode.parentElement; if (!w.currentNode.textContent.trim() || !p || p.closest('script,style,svg,dialog')) continue; if (!items.includes(p)) items.push(p); }
  const cur = items.map(p => parseFloat(getComputedStyle(p).fontSize));
  items.forEach((p, i) => { const s = cur[i]; let n = s;
    if (p.closest('.pin')) return;
    if (p.matches('p.answer') || p.closest('p.answer')) n = phone ? 22.5 : 35;
    else if (p.closest('.tile .n')) n = phone ? 22.5 : 28;
    else if (p.closest('.decision > h3, .decision h3')) n = phone ? 20 : 22.5;
    else if (p.closest('.option h4')) n = 20;
    else if (s >= 26 && p.closest('h2')) n = phone ? 20 : 28;
    else if (s >= 26) n = phone ? 20 : 28;
    else if (s >= 21) n = 22.5;
    else if (s >= 19) n = 20;
    else if (s >= 17.5) n = 18;
    else if (s >= 15) n = 16;
    else n = 14;
    if (Math.abs(n - s) > .05) p.style.fontSize = n + 'px'; }); }"""

def page(br, path, w, h, scheme='light'):
    ctx = br.new_context(viewport={'width': w, 'height': h}, color_scheme=scheme); pg = ctx.new_page(); pg.goto(path.as_uri()); pg.wait_for_timeout(600); return ctx, pg

TOP = "(s) => { const e = document.querySelector(s); return e ? Math.round(e.getBoundingClientRect().top + scrollY) : null; }"
nums = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome')
    # ---- wide screens
    for name, css, js in (('today', None, None), ('a', WIDE_A_CSS, WIDE_A_JS), ('b', WIDE_B_CSS, None)):
        for pname, path in (('decision', EX / 'decision.html'), ('compare', EX / 'compare.html')):
            ctx, pg = page(br, path, 1920, 1000)
            if css: pg.add_style_tag(content=css)
            if js: pg.evaluate(js)
            pg.wait_for_timeout(400); pg.screenshot(path=str(OUT / f'wide-{pname}-top-{name}.png'))
            nums[f'wide {pname} {name}'] = {'glance top': pg.evaluate(TOP, 'section.glance'), 'main width': pg.evaluate("Math.round(document.querySelector('main').getBoundingClientRect().width)"), 'sideways': pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')}
            if pname == 'decision':
                pg.evaluate("document.querySelectorAll('section.chapter')[1].scrollIntoView()"); pg.evaluate('scrollBy(0, -20)'); pg.wait_for_timeout(400); pg.screenshot(path=str(OUT / f'wide-decision-mid-{name}.png'))
            ctx.close()
    # ---- type scale on a page, desktop and phone
    for name, snap in (('today', False), ('new', True)):
        ctx, pg = page(br, EX / 'decision.html', 1280, 800)
        if snap: pg.evaluate(SNAP_JS, False); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / f'type-desktop-{name}.png'), full_page=True, clip={'x': 0, 'y': 0, 'width': 1280, 'height': 1600})
        nums[f'type desktop {name}'] = {'answer': pg.evaluate(TOP, 'p.answer'), 'glance': pg.evaluate(TOP, 'section.glance'), 'sizes': pg.evaluate("(() => { const s = new Set(); const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const p = w.currentNode.parentElement; if (!w.currentNode.textContent.trim() || !p || p.closest('script,style,svg,dialog,[hidden]') || !p.getBoundingClientRect().width) continue; s.add(Math.round(parseFloat(getComputedStyle(p).fontSize) * 10) / 10); } return [...s].sort((a, b) => a - b); })()")}
        ctx.close()
        ctx, pg = page(br, EX / 'decision.html', 390, 844)
        if snap: pg.evaluate(SNAP_JS, True); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / f'type-phone-{name}.png'), full_page=True, clip={'x': 0, 'y': 0, 'width': 390, 'height': 1688})
        nums[f'type phone {name}'] = {'answer': pg.evaluate(TOP, 'p.answer'), 'glance': pg.evaluate(TOP, 'section.glance')}
        ctx.close()
        ctx, pg = page(br, EX / 'status.html', 1280, 800)
        if snap: pg.evaluate(SNAP_JS, False); pg.wait_for_timeout(300)
        pg.evaluate("document.querySelectorAll('section.chapter')[0].scrollIntoView()"); pg.evaluate('scrollBy(0, -20)'); pg.wait_for_timeout(300); pg.screenshot(path=str(OUT / f'type-status-{name}.png')); ctx.close()
    # ---- meta line
    for name, css in (('today', None), ('new', META_CSS)):
        for w, h, ch in ((1280, 800, 330), (390, 844, 420)):
            ctx, pg = page(br, EX / 'decision.html', w, h)
            if css: pg.add_style_tag(content=css); pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f'meta-{w}-{name}.png'), clip={'x': 0, 'y': 0, 'width': w, 'height': ch})
            nums[f'meta {w} {name}'] = {'answer': pg.evaluate(TOP, 'p.answer'), 'meta lines': pg.evaluate("(() => { const m = [...document.querySelectorAll('.topline-text .meta > *')]; return new Set(m.map(e => Math.round(e.getBoundingClientRect().top))).size; })()")}
            ctx.close()
    br.close()
(OUT.parent / 'proto-numbers.json').write_text(json.dumps(nums, indent=1))
for k, v in nums.items(): print(k, v)
