# Rebuilds index.html (the published site) from src/anchor.html and the links in site.config.
# Usage: python3 build.py
import re, pathlib, shutil
here = pathlib.Path(__file__).resolve().parent
draft = here.parent/'anchor-demo.html'  # the working copy, when this folder sits next to it
if draft.exists():
    (here/'src').mkdir(exist_ok=True); shutil.copyfile(draft, here/'src'/'anchor.html')
    shutil.copytree(here.parent/'audio', here/'audio', dirs_exist_ok=True)
cfg = dict(line.split('=',1) for line in (here/'site.config').read_text().split('\n') if '=' in line and not line.startswith('#'))
site = cfg.get('SITE_URL','').strip().rstrip('/') or 'https://YOUR-NAME.github.io/YOUR-REPO'
hook = cfg.get('WAITLIST_URL','').strip()
src = (here/'src'/'anchor.html').read_text(encoding='utf-8')
head, body = src.split('<div id="app">',1)
head = re.sub(r'<!DOCTYPE html>\s*|<meta charset="utf-8">\s*|<meta name="viewport"[^>]*>\s*|<title>.*?</title>\s*|<meta name="claude:[^>]*>\s*','',head)
body = '<div id="app">'+body
assert "const WAITLIST_URL='';" in body, 'waitlist line not found'
body = body.replace("const WAITLIST_URL='';", f"const WAITLIST_URL='{hook}';",1)
desc = "Anchor is your future self on your screen. It notices the moment you drift from your goal and hands you the way back, with the next step already done. Join the waitlist."
title = "Anchor · Your future self keeps you on track"
ld = '{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Anchor","applicationCategory":"ProductivityApplication","operatingSystem":"Web, macOS, Windows","description":"%s","url":"%s/","offers":{"@type":"Offer","price":"0","priceCurrency":"USD","availability":"https://schema.org/PreOrder"}}' % (desc, site)
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{site}/">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#081530">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Anchor">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{site}/">
<meta property="og:image" content="{site}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
<style>:root{{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}html{{scroll-padding-top:env(safe-area-inset-top,0px)}}body{{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif}}img{{max-width:100%}}[hidden]:not([hidden=until-found i]){{display:none!important}}</style>
{head.strip()}
</head>
<body>
{body.strip()}
</body>
</html>
'''
(here/'index.html').write_text(page, encoding='utf-8')
(here/'robots.txt').write_text(f"User-agent: *\nAllow: /\n\nSitemap: {site}/sitemap.xml\n")
(here/'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{site}/</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>\n</urlset>\n')
print('built', site, 'waitlist', 'connected' if hook else 'NOT connected (sign-ups stay on the visitor device)')
