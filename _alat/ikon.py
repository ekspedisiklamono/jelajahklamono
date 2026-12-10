#!/usr/bin/env python3
"""Icon files for browsers, phones and search engines, drawn from the logo in app.js (logoSVG).

Google shows a site's icon in search results only from a real file it can crawl (not a data: URI),
and uses the Organization logo from structured data. Run this again only when the logo changes:

    python3 _alat/ikon.py
"""
import io, os, re
from PIL import Image
from playwright.sync_api import sync_playwright

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
logo = re.search(r"function logoSVG\(\) \{[\s\S]*?return '([^']*)';", open(os.path.join(R, 'assets/js/app.js')).read()).group(1)
svg = logo.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', '')
penuh = svg.replace('rx="9"', 'rx="0"', 1)  # square corners: iOS and Android mask the icon themselves

open(os.path.join(R, 'favicon.svg'), 'w').write(svg + '\n')


def png(sumber, ukuran):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': ukuran, 'height': ukuran})
        pg.set_content(f'<html><body style="margin:0;background:transparent"><div style="width:{ukuran}px;height:{ukuran}px">{sumber}</div></body></html>')
        data = pg.screenshot(omit_background=True)
        b.close()
    return Image.open(io.BytesIO(data)).convert('RGBA')


besar = png(svg, 512)
besar.save(os.path.join(R, 'logo-512.png'))
png(penuh, 512).save(os.path.join(R, 'icon-512.png'))
png(penuh, 192).save(os.path.join(R, 'icon-192.png'))
png(penuh, 180).save(os.path.join(R, 'apple-touch-icon.png'))
png(svg, 96).save(os.path.join(R, 'favicon-96.png'))
besar.save(os.path.join(R, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])

assert Image.open(os.path.join(R, 'favicon.ico')).size[0] in (16, 32, 48)
print('ikon dibuat: favicon.svg, favicon.ico, favicon-96.png, apple-touch-icon.png, icon-192.png, icon-512.png, logo-512.png')
