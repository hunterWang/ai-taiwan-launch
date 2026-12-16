#!/usr/bin/env python3
"""i18n: generate /en/ homepage + tool pages from data/tools.json (single source).
Chinese pages stay hand-written; English pages are generated. Add a tool:
append to data/tools.json (zh+en tagline/chips), run this script."""
import json, pathlib
ROOT=pathlib.Path(__file__).parent.parent
tools=json.loads((ROOT/'data/tools.json').read_text())
GTM='''<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-K4RXNVWJ');</script>
<!-- End Google Tag Manager -->'''
CSS='/style.css?v=202612162211'
def head(title,desc,url,zh_url):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{GTM}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#f2f2f7">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#000000">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="zh-Hant-TW" href="{zh_url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AI Taiwan Launch">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://ai-taiwan-launch.pages.dev/assets/og-default.svg">
<link rel="stylesheet" href="{CSS}">
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-K4RXNVWJ" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<a class="skip" href="#main">Skip to content</a>
<div class="wrap">
<header>
  <a class="logo" href="/en/">AI <span>Taiwan Launch</span></a>
  <nav><a href="/en/">Home</a><a href="/scenarios/">Worked examples</a><a href="/submit/">For makers</a></nav><span class="lang-switch"><a href="{zh_url.replace('https://ai-taiwan-launch.pages.dev','')}">中文</a><span class="on">EN</span></span>
</header>
'''
FOOT='''<footer>AI Taiwan Launch · New AI tools, introduced to Taiwan users in Traditional Chinese. <a href="/submit/">Launch your tool in Taiwan — US$29</a></footer>
</div>
</body>
</html>
'''
def card(t):
    chips=''.join(f'<span class="chip">{c}</span>' for c in t['chips_en'])
    return f'''<a class="card" href="/en/tools/{t['slug']}/">
<span class="card-logo"><img src="/assets/logos/{t['slug']}.svg" alt="{t['name']} logo" width="72" height="72" loading="lazy"></span>
<h3>{t['name']}</h3><p class="tagline">{t['tagline_en']}</p>
<span class="chips">{chips}</span></a>'''
# homepage
uses=[('Make slides','syaxis','Syaxis'),('Make a product demo','arcdemo','ArcDemo'),('Make game assets','spriteai','SpriteAI.io'),
('Edit video','dark-studio','Dark Studio'),('Translate English meetings','smooth-ai','Smooth AI'),('Make product shots','visocanvas','VisoCanvas')]
use_html=''.join(f'<a class="use" href="/en/tools/{s}/">{label}<span>{name}</span></a>' for label,s,name in uses)
home=head('AI Taiwan Launch — New AI tools, introduced to Taiwan',
 'A Traditional Chinese directory of newly launched indie AI tools, organized by use case. Makers: launch in Taiwan for US$29.',
 'https://ai-taiwan-launch.pages.dev/en/','https://ai-taiwan-launch.pages.dev/')
promo=[t for t in tools if t['slug'] in ('smooth-ai','arcdemo')]
home+=f'''<h1 id="main" tabindex="-1">New AI tools from around the world,<br>introduced to Taiwan.</h1>
<p class="lede">We show Taiwan users what each tool can do for them — usage, pricing and Chinese support, in Traditional Chinese. <a href="/submit/">Makers: launch here for US$29 →</a></p>
<h2>What do you want to do?</h2>
<div class="uses">{use_html}</div>
<h2>Promoted this week</h2>
<div class="grid promo-grid">{''.join(card(t) for t in promo)}
<div class="card promo-slot"><span class="featured-label">Spot open</span><h3>Your tool here</h3>
<p class="tagline">US$29 permanent listing in Taiwan. This homepage spot: US$29/week add-on.</p>
<p><a class="btn" href="/submit/">For makers</a></p></div></div>
<h2>All tools</h2>
<div class="grid" id="tool-grid">
{''.join(card(t) for t in tools)}
</div>
'''+FOOT
(ROOT/'en').mkdir(exist_ok=True); (ROOT/'en/index.html').write_text(home)
# tool pages
for t in tools:
    chips=''.join(f'<span class="chip">{c}</span>' for c in t['chips_en'])
    zh='Chinese support noted on the Chinese page.' if 'zh' in t['flags'] else 'English interface; Chinese support status is noted on the Chinese page.'
    page=head(f"{t['name']} — AI Taiwan Launch",t['tagline_en'],
      f"https://ai-taiwan-launch.pages.dev/en/tools/{t['slug']}/",
      f"https://ai-taiwan-launch.pages.dev/tools/{t['slug']}/")
    page+=f'''<p class="breadcrumb"><a href="/en/">Home</a> / {t['category_en']}</p>
<span class="card-logo"><img src="/assets/logos/{t['slug']}.svg" alt="{t['name']} logo" width="72" height="72"></span>
<h1 id="main" tabindex="-1">{t['name']}</h1>
<p class="lede">{t['tagline_en']}</p>
<p><span class="chips">{chips}</span></p>
<p>{zh} Taiwan users see the full Traditional Chinese page: what it does, pricing, Chinese support, and who it's for.</p>
<p class="cta-row"><a class="btn" href="{t['official']}">Visit {t['name']}</a> <a class="btn ghost" href="/tools/{t['slug']}/">中文頁面</a></p>
<section class="next-steps"><h2>Is this your tool?</h2>
<p>Launch it in Taiwan: permanent Traditional Chinese listing for US$29, homepage promotion US$29/week add-on.</p>
<p class="cta-row"><a class="btn ghost" href="/submit/">For makers →</a></p></section>
'''+FOOT
    d=ROOT/'en/tools'/t['slug']; d.mkdir(parents=True,exist_ok=True); (d/'index.html').write_text(page)
print('generated',len(tools),'tool pages + homepage')
