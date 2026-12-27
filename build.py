"""Builds the website into site/. Run: python3 build.py

All page text lives in this file. Products come from data/products.json, which
tools/import_products.py writes. site/*.html is generated: do not edit it by hand.
"""
import json, os, pathlib
from html import escape
from urllib.parse import quote
ROOT = pathlib.Path(__file__).parent
S = ROOT/'site'
# '' on a real domain. GitHub Pages demo sites live under /<repo-name>, and the workflow sets this for them.
BASE = os.environ.get('BASE_PATH', '').rstrip('/')
# Named on the Privacy page. Change it to 'Cloudflare' when the website moves there.
HOST = 'GitHub Pages'

# Details from the owner. While one is None, the page shows a "To confirm" box.
WHATSAPP = None   # digits with country code, business number only
EMAIL = None
INSTAGRAM = None  # handle without @
MEANING = None    # what the name means
JEWELLERY = None  # type of jewellery and materials
FOUNDER = None    # a few lines and the city
BUSINESS = None   # registered business name and public address
UPDATED = None    # date on the Privacy page

ITEMS = json.loads((ROOT/'data/products.json').read_text(encoding='utf-8'))

def tbc(t): return f'<span class="tbc">To confirm: {t}</span>'

BOX = '''<svg viewBox="0 0 640 560" role="img" aria-label="An open, empty jewellery box with a card that says Launching soon">
<defs><linearGradient id="m" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff4f2"/><stop offset="1" stop-color="#f7b9c6"/></linearGradient>
<linearGradient id="f" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#14808a"/><stop offset="1" stop-color="#0a4a50"/></linearGradient>
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffd3db"/><stop offset="1" stop-color="#e98ba3"/></linearGradient></defs>
<path d="M-40 0H210L640 560H20Z" fill="#c21d5f" opacity=".55"/>
<path d="M-600 455H1400V900H-600Z" fill="#7d0838"/>
<path d="M75 520H572L700 545Q690 560 640 560H130Z" fill="#55031f"/>
<path d="M150 42H490Q512 42 514 64L534 300H106L126 64Q128 42 150 42Z" fill="url(#f)"/>
<path d="M150 42H490Q512 42 514 64L515 72H125L126 64Q128 42 150 42Z" fill="#2ba3ab"/>
<path d="M160 74H480Q490 74 491 84L508 292H132L149 84Q150 74 160 74Z" fill="#ffb8c5"/>
<path d="M182 98H458Q466 98 467 106L480 292H160L173 106Q174 98 182 98Z" fill="url(#m)"/>
<path d="M232 98H290L212 292H160L161 280ZM312 98H330L254 292H234Z" fill="#fff" opacity=".6"/>
<path d="M106 300H534L584 402H56Z" fill="#0a4a50"/>
<path d="M126 306H514L556 394H84Z" fill="#c75f7c"/>
<g fill="url(#r)"><rect x="124" y="308" width="392" height="25" rx="12"/><rect x="109" y="336" width="422" height="28" rx="14"/><rect x="92" y="367" width="456" height="31" rx="15"/></g>
<g stroke="#fff" stroke-opacity=".55" stroke-width="3" stroke-linecap="round"><path d="M142 313H498M130 341H510M114 373H526"/></g>
<path d="M230 392 252 240H414L436 392Z" fill="#8f2f4e" opacity=".45"/>
<path d="M214 388 232 226H408L426 388Z" fill="#fff"/><path d="M408 226 426 388 440 380 418 230Z" fill="#e8c9d0"/>
<text x="320" y="300" text-anchor="middle" font-family="Yeseva,Georgia,serif" font-size="29" fill="#a50f4c">Launching</text>
<text x="320" y="336" text-anchor="middle" font-family="Yeseva,Georgia,serif" font-size="29" fill="#a50f4c">soon</text>
<path d="M56 400H584L570 506Q568 522 552 522H88Q72 522 70 506Z" fill="url(#f)"/>
<path d="M56 400H584L582 413H58Z" fill="#2ba3ab"/>
<path d="M88 432H552L544 502H96Z" fill="none" stroke="#2ba3ab" stroke-width="2.5"/>
<rect x="294" y="392" width="52" height="58" rx="9" fill="#ffb62e"/><path d="M294 401q0-9 9-9h34q9 0 9 9v4h-52Z" fill="#ffe09a"/><path d="M335 392h2q9 0 9 9v40q0 9-9 9h-2Z" fill="#d98a06"/>
<circle cx="320" cy="420" r="6" fill="#6b3d00"/><path d="M317 421h6l2 15h-10Z" fill="#6b3d00"/></svg>'''

FIELDS = [('#a50f4c','#7d0838'),('#0c5a60','#083f44'),('#ffb62e','#e2930a'),('#ffc4cf','#f39ab0'),('#a50f4c','#7d0838'),('#0c5a60','#083f44')]
def frame(i):
    a, b = FIELDS[i-1]
    return f'''<svg viewBox="0 0 300 340" role="img" aria-label="Empty cushion where photo {i} will go"><path d="M0 0H300V340H0Z" fill="{a}"/><path d="M0 235H300V340H0Z" fill="{b}"/>
<path d="M62 252Q150 300 262 252L300 284V304Q160 330 70 276Z" fill="#000" opacity=".22"/>
<path d="M58 118Q150 134 242 118Q256 116 252 132Q240 188 254 246Q258 262 242 260Q150 244 58 260Q42 262 46 246Q60 188 48 132Q44 116 58 118Z" fill="#fff3f3"/>
<path d="M254 246Q258 262 242 260Q150 244 58 260Q42 262 46 246Q150 214 228 128L252 126Q240 188 254 246Z" fill="#eec3cb"/>
<path d="M96 160Q150 172 204 160M96 218Q150 206 204 218" fill="none" stroke="#d596a5" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="150" cy="189" r="6" fill="#c97389"/></svg>'''
def pics(n, cls=''):
    return f'<ul class="pics {cls}">' + ''.join(f'<li>{frame(i)}<h3>Photo {i} to come</h3>' + ('' if cls else f'<p>{tbc("name, material and size")}</p>') + '</li>' for i in range(1, n+1)) + '</ul>'

def told(value, missing): return escape(value) if value else tbc(missing)
def link(url, text): return f'<a href="{escape(url)}">{escape(text)}</a>'
def page_of(item): return f'item-{item["slug"]}.html'
def card(item):
    photo = item['photos'][0] if item['photos'] else None
    pic = f'<img src="photos/{escape(photo["file"])}" width="{photo["w"]}" height="{photo["h"]}" alt="{escape(item["name"])}" loading="lazy">' if photo else f'<div class="nopic">{tbc("photo")}</div>'
    line = f'<p>{escape(item["material"])}</p>' if item['material'] else ''
    return f'<li><a href="{page_of(item)}">{pic}<h3>{escape(item["name"])}</h3></a>{line}</li>'
def cards(items, cls=''): return f'<ul class="pics {cls}">' + ''.join(map(card, items)) + '</ul>'
GROUPS = {}
for it in ITEMS: GROUPS.setdefault(it['category'] or 'More pieces', []).append(it)

def collection():
    if not ITEMS: return f'<section class="band blush"><div class="in">{pics(6)}</div></section>'
    if len(GROUPS) == 1: return f'<section class="band blush"><div class="in">{cards(ITEMS)}</div></section>'
    jump = '<nav class="jump" aria-label="Types of jewellery">' + ''.join(f'<a href="#type-{i}">{escape(g)}</a>' for i, g in enumerate(GROUPS, 1)) + '</nav>'
    return '<section class="band blush"><div class="in">' + jump + ''.join(f'<div class="group" id="type-{i}"><h2>{escape(g)}</h2>{cards(v)}</div>' for i, (g, v) in enumerate(GROUPS.items(), 1)) + '</div></section>'

def item_page(item):
    name = escape(item['name'])
    shots = ''.join(f'<img src="photos/{escape(p["file"])}" width="{p["w"]}" height="{p["h"]}" alt="{name}{f", photo {i}" if i > 1 else ""}"{" loading=lazy" if i > 1 else ""}>' for i, p in enumerate(item['photos'], 1)) or f'<div class="nopic">{tbc("photo")}</div>'
    facts = [('Material', item['material'] or None), ('Size', item['size'] or None), ('Weight', item['weight']), ('Colour', item['colour']), ('Item code', item['sku'])]
    rows = ''.join(f'<div><dt>{k}</dt><dd>{told(v, k.lower())}</dd></div>' for k, v in facts if v != '')
    about = ''.join(f'<p>{escape(p)}</p>' for p in item['description'].splitlines() if p.strip()) or f'<p>{tbc("description")}</p>'
    # A question, not an order: opens WhatsApp once the business number is set.
    url = f'https://wa.me/{WHATSAPP}?text=' + quote(f'Hello NISHAMISH, I have a question about {item["name"]} ({item["sku"]}).') if WHATSAPP else 'contact.html'
    ask = f'<a class="btn" href="{escape(url)}">Ask {"on WhatsApp " if WHATSAPP else ""}about this piece</a>'
    return f'''<section class="band item"><div class="in two"><div class="shots">{shots}</div><div class="stack"><p><a href="collection.html">Back to the collection</a></p><h1>{name}</h1>{about}<dl>{rows}</dl>
<p>This piece is not on sale on this website.</p>{ask}</div></div></section>'''

def top(h, p): return f'<section class="band top"><div class="in"><h1>{h}</h1><p>{p}</p></div></section>'

PAGES = {
'index': ('Home', 'NISHAMISH is a new jewellery brand from India, launching soon.', f'''
<section class="hero"><div class="in"><div class="copy"><h1>NISHAMISH jewellery is launching soon</h1>
<p>We are a new jewellery brand from India, and our first collection is being prepared. You will be able to see it on this website.</p>
<a class="btn" href="contact.html">Contact us</a></div>{BOX}</div></section>
<section class="band blush"><div class="in"><div class="head"><h2>The first collection</h2><a href="collection.html">Go to the collection</a></div>{cards(ITEMS[:3],"three") if ITEMS else pics(3,"three")}</div></section>
<section class="band"><div class="in two"><h2>A new name in jewellery</h2><div class="stack"><p>NISHAMISH is just getting started. Read about the brand and what this website is for.</p><p><a href="about.html">About NISHAMISH</a></p></div></div></section>
<section class="band teal"><div class="in two"><h2>Have a question?</h2><div class="stack"><p>Ask us about the brand or the first collection.</p><a class="btn" href="contact.html">Contact us</a></div></div></section>'''),
'collection': ('Collection', 'The first NISHAMISH jewellery collection, launching soon.', (top('The first collection','Choose a piece to see its photos and details.') if ITEMS else top('Our first collection is on its way','Photos and details of each piece will appear on this page when they are ready.')) + collection() + f'''
<section class="band"><div class="in two"><h2>Not on sale yet</h2><div class="stack"><p>This page is only a preview of the collection. You cannot place an order on this website.</p><p><a href="contact.html">Ask us a question</a></p></div></div></section>'''),
'about': ('About', 'About NISHAMISH, a new jewellery brand from India.', top('About NISHAMISH','NISHAMISH is a new jewellery brand from India. We are preparing to launch our first collection.') + f'''
<section class="band"><div class="in"><dl>
<div><dt>Our name</dt><dd>{told(MEANING, "what NISHAMISH means and why it was chosen")}</dd></div>
<div><dt>Our jewellery</dt><dd>{told(JEWELLERY, "type of jewellery and materials")}</dd></div>
<div><dt>Who we are</dt><dd>{told(FOUNDER, "a few lines from the founder, and the city")}</dd></div></dl></div></section>
<section class="band teal"><div class="in two"><h2>What this website is for</h2><p>For now, it is a place to learn about the brand, see the collection as it is added, and find our contact details.</p></div></section>'''),
'contact': ('Contact', 'How to contact NISHAMISH.', top('Contact us','Have a question about NISHAMISH? Use any of the details below.') + f'''
<section class="band blush"><div class="in"><dl>
<div><dt>WhatsApp</dt><dd>{link("https://wa.me/"+WHATSAPP, "+"+WHATSAPP) if WHATSAPP else tbc("business WhatsApp number")}</dd></div>
<div><dt>Email</dt><dd>{link("mailto:"+EMAIL, EMAIL) if EMAIL else tbc("business email address")}</dd></div>
<div><dt>Instagram</dt><dd>{link("https://www.instagram.com/"+INSTAGRAM, "@"+INSTAGRAM) if INSTAGRAM else tbc("Instagram handle")}</dd></div></dl></div></section>
<section class="band"><div class="in two"><h2>Before you write</h2><p>We have not launched yet, so we are not taking orders on this website. Please never send card details, passwords or OTPs in a message.</p></div></section>'''),
'privacy': ('Privacy', 'How NISHAMISH handles personal information.', top('Privacy',f'This page explains what happens to your information when you visit this website or contact us. Last updated: {told(UPDATED, "launch date")}') + f'''
<section class="band"><div class="in"><dl>
<div><dt>Visiting the website</dt><dd>This website has no accounts, forms, payments, advertising or analytics. We do not use cookies to track you.</dd></div>
<div><dt>Hosting</dt><dd>The website is hosted by {HOST}. Like any web host, it processes technical information such as your IP address and browser type to deliver the website and keep it secure.</dd></div>
<div><dt>Contacting us</dt><dd>If you message us on WhatsApp, email or Instagram, we receive your contact details and what you write. We use them to reply to you. Those services also have their own privacy policies.</dd></div>
<div><dt>Sharing</dt><dd>We do not sell your information. We share it only if the law requires it.</dd></div>
<div><dt>Your choices</dt><dd>You can ask us what information we hold about you, or ask us to correct or delete it. Write to {link("mailto:"+EMAIL, EMAIL) if EMAIL else tbc("privacy contact email")}</dd></div>
<div><dt>Who is responsible</dt><dd>{told(BUSINESS, "registered business name and address")}</dd></div>
<div><dt>Changes</dt><dd>If the website starts to collect more information, we will update this page.</dd></div></dl></div></section>'''),
}
DRAFT = '<div class="draft"><p class="in">Draft for review. Dashed boxes are details still to confirm. Colours, fonts and drawings are temporary.</p></div>'
def nav(cur): return '<header><div class="in"><a class="brand" href="index.html">NISHAMISH</a><nav aria-label="Main">' + ''.join(f'<a href="{k}.html"{" aria-current=page" if k==cur else ""}>{PAGES[k][0]}</a>' for k in ('collection','about','contact')) + '</nav></div></header>'
FOOT = '<footer><div class="in"><p>NISHAMISH. Launching soon.</p><nav aria-label="Footer">' + ''.join(f'<a href="{k}.html">{v[0]}</a>' for k, v in PAGES.items()) + '</nav></div></footer>'
def doc(title, desc, body, css, extra=''):
    return f'<!DOCTYPE html>\n<html lang="en-IN"><head><meta charset="utf-8"><title>{title}</title>{extra}<meta name="description" content="{desc}"><meta name="viewport" content="width=device-width,initial-scale=1">{css}</head><body>\n{body}\n</body></html>\n'
LINK = '<link rel="stylesheet" href="style.css"><link rel="icon" href="favicon.svg" type="image/svg+xml">'
NOINDEX = '<meta name="robots" content="noindex">'  # remove at launch

SITE = 'https://nishamish.com/'
def share(title, desc, page):  # preview shown when a link is shared on WhatsApp and similar apps
    return f'<link rel="canonical" href="{SITE}{page}"><meta property="og:url" content="{SITE}{page}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:image" content="{SITE}share.png"><meta name="twitter:card" content="summary_large_image">'

for old in S.glob('item-*.html'): old.unlink()
for it in ITEMS:
    t, d = f'{escape(it["name"])} | NISHAMISH', f'{escape(it["name"])} from the first NISHAMISH collection.'
    (S/page_of(it)).write_text(doc(t, d, f'{DRAFT}{nav("collection")}<main>{item_page(it)}</main>{FOOT}', LINK, NOINDEX + share(t, d, page_of(it))), encoding='utf-8')
for k, (n, d, b) in PAGES.items():
    t = 'NISHAMISH | Jewellery, launching soon' if k == 'index' else f'{n} | NISHAMISH'
    (S/f'{k}.html').write_text(doc(t, d, f'{DRAFT}{nav(k)}<main>{b}</main>{FOOT}', LINK, NOINDEX + share(t, d, '' if k == 'index' else f'{k}.html')), encoding='utf-8')
(S/'404.html').write_text(doc('Page not found | NISHAMISH', 'Page not found', (nav('')+'<main>'+top('Page not found','This page does not exist. <a href="index.html">Go to the home page</a>')+'</main>'+FOOT).replace('href="', f'href="{BASE}/'), LINK.replace('href="', f'href="{BASE}/'), NOINDEX))
(S/'_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n')
# The sitemap helps search engines, so it exists only after launch, when NOINDEX is empty.
(S/'sitemap.xml').unlink(missing_ok=True)
if not NOINDEX:
    urls = [''] + [f'{k}.html' for k in PAGES if k != 'index'] + [page_of(it) for it in ITEMS]
    (S/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in urls) + '</urlset>\n')
