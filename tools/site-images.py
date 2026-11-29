"""Remake the pictures the public site and the README show, from the shipped examples.
usage: py -3 tools/site-images.py            (writes into docs/images/)
Run it after a release that changes how pages look, with tools/current-designs.py. It writes:
  docs/images/{playbook,ballot}-{desktop,phone}-{light,dark}.png   the first screen at 1280 x 800 and at 390 x 844 (2x)
  docs/images/hero-{light,dark}.png                                 the playbook on a desktop beside the ballot on a phone, 1600 x 900
  docs/images/examples/<kind>.webp                                  each kind's picture (its At a glance, or its first card), 480 x 300
Needs Python with Playwright (Chrome) and Pillow.
"""
import io, pathlib, importlib.util
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / 'docs/images'
spec = importlib.util.spec_from_file_location('current_designs', ROOT / 'tools/current-designs.py')
cd = importlib.util.module_from_spec(spec); spec.loader.exec_module(cd)
PAPER = {'light': (242, 245, 248), 'dark': (14, 21, 28)}

def shot(br, rel, w, h, scheme, scale=1, pick=None):
    ctx = br.new_context(viewport={'width': w, 'height': h}, color_scheme=scheme, device_scale_factor=scale)
    pg = ctx.new_page(); pg.goto((ROOT / rel).resolve().as_uri()); pg.wait_for_timeout(900)
    if pick: pg.evaluate(f"(document.querySelector({pick!r}) || document.querySelector('main')).scrollIntoView({{block: 'start'}})"); pg.evaluate('scrollBy(0, -12)'); pg.wait_for_timeout(300)
    im = Image.open(io.BytesIO(pg.screenshot())).convert('RGB'); ctx.close(); return im

def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    out = im.convert('RGBA'); out.putalpha(m); return out

def place(canvas, im, xy, r, edge):
    sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((xy[0], xy[1] + 14, xy[0] + im.width, xy[1] + im.height + 14), r, fill=(10, 20, 30, 70))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    ring = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(ring).rounded_rectangle((xy[0] - 4, xy[1] - 4, xy[0] + im.width + 3, xy[1] + im.height + 3), r + 4, fill=edge)
    canvas.alpha_composite(ring); canvas.alpha_composite(rounded(im, r), xy)

def main():
    (IMG / 'examples').mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome')
        for scheme in ('light', 'dark'):
            shots = {}
            for name in ('playbook', 'ballot'):
                rel = cd.KINDS[name]
                shots[name, 'desktop'] = shot(br, rel, 1280, 800, scheme)
                shots[name, 'phone'] = shot(br, rel, 390, 844, scheme, scale=2)
                for size in ('desktop', 'phone'): shots[name, size].save(IMG / f'{name}-{size}-{scheme}.png', optimize=True)
            hero = Image.new('RGBA', (1600, 900), PAPER[scheme] + (255,)); edge = (211, 220, 228, 255) if scheme == 'light' else (48, 61, 74, 255)
            desk = shots['playbook', 'desktop'].resize((1200, 750), Image.LANCZOS)
            phone = shots['ballot', 'phone'].resize((312, 675), Image.LANCZOS).crop((0, 0, 312, 636))
            place(hero, desk, (60, 70), 26, edge); place(hero, phone, (1222, 192), 34, edge)
            hero.convert('RGB').save(IMG / f'hero-{scheme}.png', optimize=True)
        for kind, rel in cd.KINDS.items():
            im = shot(br, rel, 800, 500, 'light', pick='section.glance, .ballot-card, section.chapter')
            im.resize((480, 300), Image.LANCZOS).save(IMG / 'examples' / f'{kind}.webp', quality=82, method=6)
        br.close()
    print('wrote', len(list(IMG.glob('*.png'))), 'site pictures and', len(list((IMG / 'examples').glob('*.webp'))), 'thumbnails')

if __name__ == '__main__':
    main()
