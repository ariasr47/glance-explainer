"""Type-scale specimen boards (today and proposed) and a phone chapter pair, for the canvas."""
import pathlib, importlib.util
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; OUT = HERE / 'shots'
spec = importlib.util.spec_from_file_location('proto', HERE / 'proto.py')
SNAP_JS = (HERE / 'proto.py').read_text(encoding='utf-8').split('SNAP_JS = """')[1].split('"""')[0]
EX = pathlib.Path('C:/Dev/html-explainer-skill/skills/glance-explainer/examples')
TODAY = [(35.1, 'Chapter headings'), (34, 'Stat numbers (also 32.5, 30 and 27.8 as tiles narrow)'), (33, 'The answer'), (28.1, 'A decision heading'), (24, 'The recap heading'),
         (22.5, 'Small headings, option names'), (21.1, 'The glance heading'), (20, 'Runbook step numbers'), (18, 'Body text, the title'), (17, 'Runbook row titles'),
         (16.6, 'Some lists'), (16.5, 'Numbered lists, checklist rows'), (16, 'Take, remember, most lists'), (15.5, 'Some lists'), (15.2, 'Fold labels, commands'),
         (15, 'The "Before this" line'), (14.7, 'Checks, table cells'), (14.6, 'Small lists'), (14.5, 'Tour captions'), (14, 'Kicker, meta, labels'), (12.6, 'Tour captions, small'), (10.8, 'Pin numbers on tour pictures')]
NEW = [(35, 'The answer', 'on a phone 22.5'), (28, 'Chapter headings, stat numbers', 'on a phone 20'), (22.5, 'Card headings: glance, recap, decision, ask', ''), (20, 'Option names, step numbers, small headings', ''),
       (18, 'Body text, the title', ''), (16, 'Take, remember, lists, folds, commands, "Before this"', ''), (14, 'Kicker, meta, labels, captions', 'nothing a reader must read is smaller')]
HEAD = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lexend:wght@500;600;700&family=Atkinson+Hyperlegible+Next:wght@400;500;700&display=swap"><style>body{margin:0;background:#f2f5f8;color:#16222e;font-family:"Atkinson Hyperlegible Next","Segoe UI",sans-serif}.w{box-sizing:border-box;width:1280px;padding:36px 48px}h1{margin:0 0 6px;font:600 28px/1.25 Lexend,sans-serif}.sub{margin:0 0 22px;font-size:18px;color:#4a5a6a}.r{display:grid;grid-template-columns:90px minmax(0,1fr) 420px;align-items:baseline;column-gap:20px;padding:5px 0;border-top:1px solid #d3dce4}.px{font:600 16px/1.3 Lexend,sans-serif;color:#4a5a6a}.s{font-family:Lexend,sans-serif;font-weight:600;line-height:1.15;white-space:nowrap;overflow:hidden}.u{font-size:16px;color:#4a5a6a}.b{font-family:"Atkinson Hyperlegible Next",sans-serif;font-weight:400}</style>'
def rows(items, new=False):
    out = ''
    for it in items:
        px, role = it[0], it[1]; note = it[2] if new else ''
        cls = 's' if px >= 20 else 's b'
        out += f'<div class="r"><span class="px">{px:g} px</span><span class="{cls}" style="font-size:{px}px">Three rulings for 2.4</span><span class="u">{role}{" · " + note if note else ""}</span></div>'
    return out
with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome')
    for name, title, sub, items, new in (('today', 'Today: 22 sizes on a desktop', 'Measured on 14 shipped pages at 2.5.0. A chapter heading is larger than the answer.', TODAY, False),
                                         ('new', 'Proposed: 7 sizes', 'The answer is the largest. Every size has one job, and the floor is 14 px.', NEW, True)):
        ctx = br.new_context(viewport={'width': 1280, 'height': 980}); pg = ctx.new_page()
        pg.set_content(f'<!doctype html><html lang="en"><head>{HEAD}</head><body><div class="w"><h1>{title}</h1><p class="sub">{sub}</p>{rows(items, new)}</div></body></html>'); pg.wait_for_timeout(900)
        h = pg.evaluate('document.querySelector(".w").getBoundingClientRect().height'); print(name, 'height', h)
        pg.screenshot(path=str(OUT / f'specimen-{name}.png'), clip={'x': 0, 'y': 0, 'width': 1280, 'height': 980}); ctx.close()
    for name, snap in (('today', False), ('new', True)):
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); pg = ctx.new_page(); pg.goto((EX / 'decision.html').as_uri()); pg.wait_for_timeout(600)
        if snap: pg.evaluate(SNAP_JS, True); pg.wait_for_timeout(300)
        pg.evaluate("document.querySelectorAll('section.chapter')[1].scrollIntoView()"); pg.evaluate('scrollBy(0, -16)'); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / f'type-phone-ch-{name}.png')); ctx.close()
    br.close()
