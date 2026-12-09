#!/usr/bin/env python3
"""Build the static site from content.json. One command: python3 build.py"""
import json, os, re, html, datetime, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(ROOT, 'content.json')))
S = C['site']
TODAY = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')

def E(s): return html.escape(str(s), quote=True)
def PH(s):
    s = E(s)
    return re.sub(r'\[PLACEHOLDER:[^\]]*\]', lambda m: '<span class="ph">'+m.group(0)+'</span>', s)
def car_html(cse):
    vs = cse.get('visuals')
    if not vs:
        return vis_html(cse, margin=True)
    slides = ''.join(
        '<figure class="car-slide"><img src="'+E(v["src"])+'" alt="'+E(v["alt"])+'" loading="lazy" decoding="async">'
        '<figcaption>'+PH(v["caption"])+'</figcaption></figure>' for v in vs)
    return ('<div class="carousel" data-carousel><div class="car-track">'+slides+'</div>'
            '<div class="car-foot"><button type="button" class="car-btn car-prev" aria-label="Previous slide">&#8592;</button>'
            '<div class="car-dots"></div>'
            '<button type="button" class="car-btn car-next" aria-label="Next slide">&#8594;</button></div></div>')

def vis_html(cse, margin=False):
    vid = cse.get('video')
    if vid:
        vtag = ('<video src="'+E(vid['src'])+'" poster="'+E(vid['poster'])+'" autoplay muted loop playsinline '
                'preload="metadata" aria-label="'+E(vid['alt'])+'" class="case-shot"></video>')
        cap = '<figcaption class="car-cap">'+PH(vid.get('caption',''))+'</figcaption>' if vid.get('caption') else ''
        inner = '<figure class="car-slide" style="width:100%">'+vtag+cap+'</figure>'
        return '<div style="margin:24px 0">'+inner+'</div>' if margin else inner
    v = cse.get('visual') or (cse.get('visuals') or [None])[0]
    if not v:
        inner = '[PLACEHOLDER: screenshot, diagram, or short muted loop (MP4/WebM under 1.5MB, poster image, lazy-loaded)]'
        style = ' style="margin:24px 0"' if margin else ''
        return '<div class="ph-visual"'+style+'>'+PH(inner)+'</div>'
    img = ('<img src="'+E(v["src"])+'" alt="'+E(v["alt"])+'" loading="lazy" '
           'decoding="async" class="case-shot">')
    return '<div style="margin:24px 0">'+img+'</div>' if margin else img

def italicize(text, word):
    idx = text.find(word)
    if idx == -1: return E(text)
    return E(text[:idx]) + '<em>' + E(word) + '</em>' + E(text[idx+len(word):])

def base(title, desc, path, body, jsonld=None):
    url = S['url'].rstrip('/') + path
    ogimg = S['url'].rstrip('/') + '/assets/img/og.png'
    j = ('<script type="application/ld+json">'+json.dumps(jsonld, ensure_ascii=False)+'</script>') if jsonld else ''
    navlinks = ''.join(f'<a href="{E(n["href"])}">{E(n["label"])}</a>' for n in C['nav'])
    navlinks += f'<a class="btn btn-primary sm" data-cta="book" href="{E(S["booking"])}">Book a call</a>'
    footer_links = f'''<span>&copy; {TODAY[:4]} {E(S['name'])}</span>
      <span><a data-cta="email" href="mailto:{E(S['email'])}">{E(S['email'])}</a> &middot; <a data-cta="linkedin" href="{E(S['linkedin'])}" rel="noopener">LinkedIn</a> &middot; <a href="{E(S['x'])}" rel="noopener">X</a> &middot; <a href="{E(S['github'])}" rel="noopener">GitHub</a></span>
      <span>Last updated {TODAY}</span>'''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{E(url)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{E(ogimg)}">
<meta property="og:url" content="{E(url)}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{E(ogimg)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/fraunces-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css">
<script>try{{var t=localStorage.getItem('theme');if(!t)t=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';document.documentElement.dataset.theme=t}}catch(e){{document.documentElement.dataset.theme='dark'}}</script>
{j}
<script defer data-domain="{E(S['analytics_domain'])}" src="https://plausible.io/js/script.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="bar">
    <a class="logo" href="/">Tushar <span>Khandelwal</span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav-menu" aria-label="Open menu"><span></span><span></span></button>
    <nav class="nav-menu" id="nav-menu" aria-label="Main">{navlinks}</nav>
    <button class="theme-btn" aria-label="Toggle dark and light theme" aria-pressed="false"><svg class="ic-sun" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="5"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg><svg class="ic-moon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M21 12.8A8.5 8.5 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer><div class="wrap">{footer_links}</div></footer>
<script src="/assets/js/main.js" defer></script>
</body>
</html>'''

def cta_row(extra=''):
    return (f'<div class="cta-row">'
            f'<a class="btn btn-primary" data-cta="book" href="{E(S["booking"])}">Book a 20-min call</a>'
            f'<a class="btn btn-ghost" data-cta="email" href="mailto:{E(S["email"])}">Email me</a>{extra}</div>')

# ---------- home ----------
def build_home():
    metric = ''.join(
        f'<div class="metric reveal"><b>{PH(m["value"])}</b><span>{PH(m["label"])}</span>'
        f'<a href="{E(m["case"])}">from {PH(m["case_label"])} &darr;</a></div>'
        for m in C['metrics'])
    help_cards = ''.join(f'<article class="card reveal"><h3>{E(h["title"])}</h3><p>{PH(h["text"])}</p></article>' for h in C['help'])
    cases = ''
    for cse in C['cases']:
        res = ''.join(f'<p><strong>{PH(r["value"])}</strong> {PH(r["label"])}</p>' for r in cse['results'])
        res_html = '<p class="lbl">Result</p>'+res if res else ''
        vis = vis_html(cse)
        cases += f'''<article class="case reveal" id="{E(cse['slug'])}">
  <div class="case-txt">
    <p class="meta">{E(cse['company'])} &middot; {E(cse['year'])}</p>
    <h3>{E(cse['title'])}</h3>
    <p class="lbl">The problem</p><p>{PH(cse['problem'])}</p>
    <p class="lbl">What I built</p><p>{PH(cse['built'])}</p>
    {res_html}
    <a class="more" href="/work/{E(cse['slug'])}/">Read the full case &rarr;</a>
  </div>
  <div class="case-vis">{vis}</div>
</article>'''
    earlier = ''.join(f'<article class="card reveal"><h3>{E(e["title"])}</h3><p class="org">{E(e["org"])} &middot; {E(e["years"])}</p><p>{PH(e["text"])}</p></article>' for e in C['earlier'])
    steps = ''.join(f'<div class="step reveal"><span class="n">{E(s["n"])}</span><h3>{E(s["title"])}</h3><p>{PH(s["text"])}</p></div>' for s in C['steps'])
    now_cards = ''
    for b in C['building_now']:
        link = b['link']
        link_html = f'<a href="{E(link)}" rel="noopener">{E(link)}</a>' if link and not link.startswith('[PLACEHOLDER') else (f'<span class="ph">{E(link)}</span>' if link.startswith('[PLACEHOLDER') else '')
        media = ''
        if b.get('video'):
            v = b['video']
            media = ('<div class="now-media"><video src="'+E(v['src'])+'" poster="'+E(v['poster'])+'" '
                     'autoplay muted loop playsinline preload="metadata" aria-label="'+E(v['alt'])+'"></video></div>')
        label = b.get('link_label') or E(link)
        link_html2 = f'<a href="{E(link)}" rel="noopener">{E(label)}</a>' if link and not link.startswith('[PLACEHOLDER') else (f'<span class="ph">{E(link)}</span>' if link.startswith('[PLACEHOLDER') else '')
        now_cards += f'<article class="now-card reveal">{media}<h3>{E(b["name"])}</h3><p>{PH(b["text"])}</p>{link_html2}</article>'
    t = C['testimonials']
    tsec = ''
    if t.get('enabled'):
        items = ''.join(f'<figure class="testimonial"><blockquote>&ldquo;{PH(i["quote"])}&rdquo;</blockquote><figcaption>{PH(i["name"])} &middot; {PH(i["role"])}</figcaption></figure>' for i in t['items'])
        tsec = f'<section id="testimonials"><div class="wrap"><p class="kicker">Testimonials</p><h2>What people say</h2><div class="testimonials">{items}</div></div></section>'
    final = f'''<section class="final" id="contact"><div class="wrap">
      <p class="kicker">Start here</p>
      <h2>Building in healthcare ops or selling across the US and India? <em>Let's talk.</em></h2>
      <p class="sec-lede">One conversation is enough to find out if I can move your bottleneck.</p>
      <div class="cta-row"><a class="btn btn-primary" data-cta="book" href="{E(S['booking'])}">Book a call</a><a class="btn btn-ghost" data-cta="email" href="mailto:{E(S['email'])}">Email me</a><a class="btn btn-ghost" data-cta="linkedin" href="{E(S['linkedin'])}" rel="noopener">LinkedIn</a></div>
      <p class="note">{PH(S['reply_note'])}</p></div></section>'''
    jsonld = {"@context": "https://schema.org", "@type": "Person", "name": S['name'],
              "jobTitle": "Director of AI/ML Product Management",
              "worksFor": {"@type": "Organization", "name": "Assured Health"},
              "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Northeastern University"},
                            {"@type": "CollegeOrUniversity", "name": "University of Pune"}],
              "sameAs": [S['linkedin']], "url": S['url'].rstrip('/') + '/',
              "image": S['url'].rstrip('/') + '/assets/img/og.png'}
    chip_html = ('<p class="status mono">'+PH(S['status_chip'])+'</p>') if S.get('status_chip') else ''
    body = f'''<div class="wrap">
  <div class="hero">
    <div class="hero-copy reveal in">
      {chip_html}
      <h1>{italicize(C['positioning_a'], C['positioning_italic_word'])}</h1>
      <p class="subline">{PH(C['subline'])}</p>
      {cta_row()}
    </div>
    <img class="hero-photo" src="/assets/img/headshot.webp" width="800" height="1000" alt="{E(S['headshot_alt'])}">
  </div>
</div>
<div class="logo-row"><div class="wrap">
  <!-- [PLACEHOLDER: replace text wordmarks with monochrome logo SVGs] -->
  <span class="lbl">Built and shipped at</span>
  <span>Assured Health</span><span>Innovaccer</span><span>Thirty Madison</span><span>MathWorks</span>
</div></div>
<section id="proof"><div class="wrap"><div class="metrics">{metric}</div></div></section>
<section id="useful"><div class="wrap">
  <p class="kicker">Where I'm useful</p>
  <h2>Three ways I plug into an early AI team</h2>
  <div class="grid3" style="margin-top:40px">{help_cards}</div>
  <p class="footline">{E(C['help_footline'])}</p>
</div></section>
<section id="work"><div class="wrap">
  <p class="kicker">Selected work</p>
  <h2>Production agents, with the numbers they earned</h2>
  <p class="sec-lede">Every figure comes from a system running in production.</p>
  <div style="margin-top:40px">{cases}</div>
  <p class="kicker" style="margin-top:48px">Earlier</p>
  <div class="earlier">{earlier}</div>
</div></section>
<section id="how"><div class="wrap">
  <p class="kicker">How we'd work together</p>
  <h2>Simple on purpose</h2>
  <div class="steps" style="margin-top:40px">{steps}</div>
</div></section>
<section id="building"><div class="wrap">
  <p class="kicker">Building and teaching now</p>
  <h2>What's on the bench</h2>
  <div class="grid3" style="margin-top:40px">{now_cards}</div>
  <p class="footline">The running list lives on <a href="/now/">/now</a>.</p>
</div></section>
{tsec}
{final}'''
    return base('Tushar Khandelwal - AI product &amp; growth partner for healthcare-ops startups'
                .replace('&amp;','&'), 'Director of AI/ML Product at Assured Health. I build and sell AI agents for US healthcare paperwork, and partner with early AI startups on growth and product.', '/', body, jsonld)

# ---------- case page ----------
def build_case(cse):
    vis = car_html(cse)
    constraints = ''.join(f'<li>{PH(x)}</li>' for x in cse['constraints'])
    results = ''.join(f'<div class="res"><b>{PH(r["value"])}</b><span>{PH(r["label"])}</span></div>' for r in cse['results'])
    meas = f'<h2>How it was measured</h2><p>{PH(cse["measured"])}</p>' if cse.get('measured') else ''
    res_sec = f'<h2>Results</h2><div class="results-list">{results}</div>' if results else ''
    diff = f'<h2>What I\'d do differently</h2><p>{PH(cse["differently"])}</p>' if cse.get('differently') else ''
    body = f'''<article class="article">
  <p class="meta">Work &middot; {E(cse['company'])} &middot; {E(cse['year'])}</p>
  <h1>{E(cse['title'])}</h1>
  <p>{PH(cse['context'])}</p>
  <h2>The problem</h2><p>{PH(cse['problem'])}</p>
  <h2>Constraints</h2><ul>{constraints}</ul>
  <h2>What I built</h2><p>{PH(cse['built'])}</p>
  {vis}
  {meas}
  {res_sec}
  {diff}
  <div class="cta-panel"><h2>Building something like this?</h2><p>Let's find out if I can move your bottleneck.</p>
  <div class="cta-row"><a class="btn btn-primary" data-cta="book" href="{E(S['booking'])}">Book a 20-min call</a><a class="btn btn-ghost" data-cta="email" href="mailto:{E(S['email'])}">Email me</a></div></div>
</article>'''
    return base(f"{cse['title']} - Tushar Khandelwal", cse['problem'][:155], f"/work/{cse['slug']}/", body)

# ---------- about ----------
def build_about():
    nar = ''.join(f'<p>{PH(p)}</p>' for p in C['about_narrative'])
    tl = ''
    for e in C['experience']:
        extra = f'<p>{PH(e["text"])}</p>' if e['text'] else ''
        tl += f'<div class="trow"><div class="dates">{E(e["dates"])}<br>{E(e["where"])}</div><div><div class="role">{E(e["role"])}</div><div class="org">{E(e["org"])}</div>{extra}</div></div>'
    tools = ''.join(f'<article class="card reveal"><h3>{E(g["title"])}</h3><p>{PH(g["text"])}</p></article>' for g in C['toolkit'])
    body = f'''<article class="article" style="max-width:900px">
  <p class="meta">About</p>
  <h1>Pune &rarr; Boston &rarr; US healthtech &rarr; back in Pune, building agents</h1>
  {nar}
  <h2 id="timeline">The timeline</h2>
  <div class="timeline">{tl}</div>
  <h2>The toolkit</h2>
  <div class="grid3" style="grid-template-columns:repeat(2,1fr);margin-top:24px">{tools}</div>

  <div class="cta-panel"><h2>Working on something adjacent?</h2><p>Always happy to talk healthcare ops, agents, or hiring builders.</p>
  <div class="cta-row"><a class="btn btn-primary" data-cta="book" href="{E(S['booking'])}">Book a 20-min call</a><a class="btn btn-ghost" data-cta="email" href="mailto:{E(S['email'])}">Email me</a></div></div>
</article>'''
    return base('About - Tushar Khandelwal', 'Pune to Boston to US healthtech and back: the full story, timeline, and toolkit of a product manager who builds and sells AI agents for healthcare ops.', '/about/', body)

# ---------- now ----------
def build_now():
    secs = ''.join(f'<div class="trow"><div class="dates">{E(s["title"])}</div><div><p style="margin-top:0">{PH(s["text"])}</p></div></div>' for s in C['now_page']['sections'])
    body = f'''<article class="article">
  <p class="meta">Now &middot; last updated <span class="ph">{E(C['now_page']['updated'])}</span></p>
  <h1>What I'm doing now</h1>
  <p>Inspired by <a href="https://nownownow.com/" rel="noopener">nownownow.com</a>: a running answer to "what are you up to?"</p>
  <div style="margin-top:32px">{secs}</div>
  <div class="cta-panel"><h2>Want the current version in person?</h2><div class="cta-row"><a class="btn btn-primary" data-cta="book" href="{E(S['booking'])}">Book a 20-min call</a></div></div>
</article>'''
    return base('Now - Tushar Khandelwal', 'What Tushar Khandelwal is building, teaching and reading right now. Updated regularly.', '/now/', body)

# ---------- writing ----------
def build_writing():
    posts = ''
    for p in C['writing']['posts']:
        posts += f'<article class="post"><span class="date"><span class="ph">{E(p["date"])}</span></span><div><h3>{PH(p["title"])}</h3><p>{PH(p["excerpt"])}</p><p style="font-size:13px">[PLACEHOLDER: publish this post, then link it here]</p></div></article>'
    body = f'''<article class="article" style="max-width:820px">
  <p class="meta">Writing</p>
  <h1>Notes from shipping agents</h1>
  <p>Short, practical notes on agents in production, RCM automation, and selling AI into healthcare ops. <a href="/writing/feed.xml">RSS feed</a>.</p>
  <div style="margin-top:32px">{posts}</div>
</article>'''
    return base('Writing - Tushar Khandelwal', 'Notes on agents in production, RCM automation, and selling AI into healthcare ops.', '/writing/', body)

# ---------- 404 ----------
def build_404():
    body = f'''<div class="article" style="text-align:center;padding-top:110px">
  <p class="kicker" style="justify-content:center">404</p>
  <h1 style="margin-bottom:16px">This page wandered off to a payer portal.</h1>
  <p class="sec-lede" style="margin:0 auto 32px">The link is broken, not the paperwork. Here are the useful doors.</p>
  <div class="cta-row" style="justify-content:center"><a class="btn btn-primary" href="/">Go home</a><a class="btn btn-ghost" data-cta="book" href="{E(S['booking'])}">Book a call</a></div>
</div>'''
    return base('Page not found - Tushar Khandelwal', 'This page does not exist. Head home or book a call.', '/404.html', body)

# ---------- write everything ----------
def write(path, content):
    full = os.path.join(ROOT, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w') as f: f.write(content)

write('/index.html', build_home())
for cse in C['cases']:
    write(f'/work/{cse["slug"]}/index.html', build_case(cse))
write('/about/index.html', build_about())
write('/now/index.html', build_now())
write('/writing/index.html', build_writing())
write('/404.html', build_404())

urls = [S['url'].rstrip('/') + u for u in ['/', '/work/browser-agent/', '/work/payer-correspondence/', '/work/voice-agent/', '/work/document-agent/', '/about/', '/now/', '/writing/']]
write('/robots.txt', f"User-agent: *\nAllow: /\nSitemap: {S['url'].rstrip('/')}/sitemap.xml\n")
write('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      ''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
write('/writing/feed.xml', f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>Tushar Khandelwal - Writing</title>
<link>{S['url'].rstrip('/')}/writing/</link>
<description>Notes on agents in production, RCM automation, and selling AI into healthcare ops.</description>
<lastBuildDate>{TODAY}</lastBuildDate>
<item>
  <title>{E(C['writing']['posts'][0]['title'])}</title>
  <link>{S['url'].rstrip('/')}/writing/</link>
  <description>{E(C['writing']['posts'][0]['excerpt'])}</description>
  <pubDate>Thu, 03 Dec 2026 00:00:00 +0530</pubDate>
</item>
</channel></rss>''')
print('built:', sorted(os.path.relpath(os.path.join(r,f),ROOT) for r,_,fs in os.walk(ROOT) for f in fs if not f.startswith('.') and 'fonts' not in r and 'img' not in r))
