import json,os
os.chdir(os.path.join(os.path.dirname(__file__),'..','public'))
D="https://cartoniq.in"
def head(file,title,desc,key,extra="",img=None):
    global CUR
    CUR=key
    url=f"{D}/{file if file!='index.html' else ''}"
    img=img or f"{D}/assets/brand/cartoniq-og-image.jpg"
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<base href="/"><title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#F4EEDF">
<link rel="canonical" href="{url}"><link rel="icon" href="assets/brand/favicon.png"><link rel="apple-touch-icon" href="assets/brand/favicon-192.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="CartonIQ"><meta property="og:locale" content="en_IN"><meta property="og:url" content="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{img}">
<link rel="preload" href="assets/fonts/bricolage-grotesque-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/main.css"><noscript><style>.rv{{opacity:1;transform:none}}</style></noscript>{extra}</head>
<body data-page="{key}">{header_html(key)}<main id="main">'''
def tail(): return '</main>'+footer_html()+'<script src="js/icons.js"></script><script src="js/main.js"></script></body></html>'
def sec(h,body,cls="",style=""): return f'<section class="{cls}" style="{style}"><div class="wrap">{h}{body}</div></section>'
def sh(eb,h2): return f'<div class="sechead rv"><span class="eyebrow">{eb}</span><h2>{h2}</h2></div>'
I=lambda n:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'
ICONS=json.loads(open('js/icons.js').read()[len('window.ICONS='):-1])
why=[("wifi-off","Offline-first","The core tools in our apps work without an internet connection."),("feather","Lightweight","Focused apps with no account to create and nothing to wait for."),("wrench","Useful everyday tools","Built for real jobs: pricing a box, hiding a message, getting on with the day."),("shield-check","Privacy-conscious","Your data stays on your phone. Where ads or services need the network, the app says so.")]
whyh=''.join(f'<div class="card rv"><span class="num">0{i+1}</span>{I(n)}<h3>{t}</h3><p style="opacity:.85">{d}</p></div>' for i,(n,t,d) in enumerate(why))
SITE=json.load(open('data/site.json'))
APPS=json.load(open('data/apps.json'))['apps']
UPDATES=json.load(open('data/updates.json'))['updates']
import html as H, re, datetime
def esc(x): return H.escape(str(x if x is not None else ""),quote=True)
def ico(n,c=""): return f'<svg class="{c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(n,"")}</svg>'
visible=[a for a in APPS if a['status']!='hidden']
NAV=[("index.html","Home","home"),("apps.html","Our Apps","apps"),("about.html","About","about"),("updates.html","Updates","updates"),("contact.html","Contact","contact")]
def header_html(key):
    cur='apps' if key=='app' else 'contact' if key=='enquiry' else key
    AC=' aria-current="page"'
    links=''.join(f'<a href="{h}"{AC if k==cur else ""}>{t}</a>' for h,t,k in NAV)
    return f'<a class="skip" href="#main">Skip to content</a><header class="hdr"><div class="wrap"><a class="logo" href="index.html" aria-label="CartonIQ home"><img src="assets/brand/cartoniq-logo-160.webp" width="46" height="46" alt="CartonIQ cat-C logo"><span>Carton<b>IQ</b></span></a><button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span></button><nav class="nav" id="nav" aria-label="Main">{links}<a class="cta" href="enquiry.html">Hire me</a></nav></div></header>'
def footer_html():
    ex=''.join(f'<a href="{h}">{t}</a>' for h,t,k in NAV)
    ap=''.join(f'<a href="apps/{esc(a["slug"])}/">{esc(a["name"])}</a>' for a in visible)
    so=''.join(f'<a href="{esc(x["url"])}" rel="noopener" target="_blank">{esc(x["name"])}</a>' for x in SITE.get('social',[]))
    return f'<footer class="ftr"><div class="wrap"><div class="big" aria-hidden="true">CartonIQ</div><div class="cols"><div><h4 aria-level="2">CartonIQ</h4><p>{esc(SITE["tagline"])}</p><p style="opacity:.7">{esc(SITE["location"])}</p></div><div><h4 aria-level="2">Explore</h4>{ex}<a href="enquiry.html">Project enquiry</a></div><div><h4 aria-level="2">Apps</h4>{ap}</div><div><h4 aria-level="2">Connect</h4><a href="mailto:{esc(SITE["email"])}">{esc(SITE["email"])}</a><a href="{esc(SITE["github"])}" rel="noopener" target="_blank">GitHub</a><a href="privacy.html">Privacy Policy</a>{so}</div></div><small>&copy; <span data-year>{datetime.date.today().year}</span> CartonIQ. All rights reserved. Google Play is a trademark of Google LLC.</small></div></footer>'
def play_btn(a,cls=""):
    if a['status']=='published' and a.get('playUrl'): return f'<a class="btn {cls}" href="{esc(a["playUrl"])}" target="_blank" rel="noopener">{ico("play")} Get it on Google Play</a>'
    if a['status']=='upcoming': return '<span class="chip">Coming soon</span>'
    return ''
def status_chip(a): return {'published':'<span class="chip live">On Google Play</span>','upcoming':'<span class="chip">Coming soon</span>','announcement':'<span class="chip">Announcement</span>'}.get(a['status'],'')
def app_card(a):
    dark=a.get('theme')!='light'
    price=f' <span class="chip">{esc(a["price"])}</span>' if a.get('price') else ''
    bens=''.join(f'<li class="chip" style="text-transform:none;letter-spacing:0;font-family:var(--body)">{esc(b)}</li>' for b in a.get('benefits',[])[:3])
    th=''.join(f'<img src="{esc(x["src"].replace("/gallery/","/gallery/thumbs/"))}" alt="" loading="lazy" width="84" height="150">' for x in a.get('screenshots',[])[:4])
    return f'<article class="app-card rv" style="--app-bg:{"#0E0E0E" if dark else a["accent"]};--app-fg:#fff"><div class="hero-img" style="aspect-ratio:{esc(a.get("heroRatio") or "1024/500")}"><img src="{esc(a.get("hero") or a["icon"])}" alt="{esc(a["name"])} app banner" loading="lazy"></div><div class="body"><div class="app-head"><img src="{esc(a["icon"])}" alt="{esc(a["name"])} icon" width="72" height="72"><div><h3>{esc(a["name"])}</h3>{status_chip(a)}{price}</div></div><div style="display:grid;gap:1rem;align-content:start"><p style="font-size:1.25rem;font-weight:700">{esc(a["tagline"])}</p><p style="opacity:.95">{esc(a["short"])}</p><div class="row"><a class="btn light" href="apps/{esc(a["slug"])}/">View details {ico("arrow-right")}</a>{play_btn(a,"ghost")}</div></div><div style="display:grid;gap:1rem;align-content:start"><ul class="row" style="list-style:none;padding:0;gap:.5rem">{bens}</ul><div class="thumbs" aria-hidden="true">{th}</div></div></div></article>'
def home_apps(): return f'<div class="showcase">{"".join(app_card(a) for a in visible)}</div>'
def apps_list():
    out=''
    for st,label in [("published","On Google Play"),("upcoming","Coming soon"),("announcement","Announcements")]:
        l=[a for a in visible if a['status']==st]
        if l: out+=f'<h2 class="rv" style="font-size:clamp(1.6rem,4vw,2.4rem);margin:2rem 0 1.5rem">{label}</h2><div class="showcase">{"".join(app_card(a) for a in l)}</div>'
    return out or '<p class="empty">No apps to show yet.</p>'
def updates_list(limit=99):
    l=sorted(UPDATES,key=lambda u:u['date'],reverse=True)[:limit]
    if not l: return '<p class="empty">No updates yet.</p>'
    rows=''
    for i,u in enumerate(l):
        ap=next((a for a in APPS if a['slug']==u.get('app')),None)
        rows+=f'<details class="rv"{" open" if i==0 else ""}><summary><span><span class="d">{esc(u["date"])}{" · "+esc(ap["name"]) if ap else ""}</span>{esc(u["title"])}</span></summary><div class="in"><p>{esc(u["body"])}</p></div></details>'
    return f'<div class="acc">{rows}</div>'
def more_apps(cur):
    others=[a for a in visible if a['slug']!=cur['slug']]
    cards=''.join(f'<div class="card light-card rv"><img src="{esc(a["icon"])}" alt="{esc(a["name"])} icon" width="64" height="64" loading="lazy" style="border-radius:16px"><h3>{esc(a["name"])}</h3><p>{esc(a["tagline"])}</p><a class="btn" href="apps/{esc(a["slug"])}/">View {esc(a["name"])} {ico("arrow-right")}</a></div>' for a in others)
    return f'<section><div class="wrap"><div class="sechead"><span class="eyebrow">More from CartonIQ</span><h2>Other <span class="brush">apps</span></h2></div><div class="cards c4">{cards}</div><div class="row" style="margin-top:2rem"><a class="btn" href="apps.html">All apps</a><a class="btn" href="index.html">CartonIQ home</a></div></div></section>'
def app_detail(a):
    shots=a.get('screenshots',[])
    g=''
    if shots:
        gb=''.join(f'<button data-i="{i}" aria-label="Open image {i+1}: {esc(s["alt"])}"><img src="{esc(s["src"].replace("/gallery/","/gallery/mid/"))}" alt="{esc(s["alt"])}" loading="lazy" width="560" height="996"></button>' for i,s in enumerate(shots))
        g=f'<section><div class="wrap"><div class="sechead"><span class="eyebrow">Gallery</span><h2>See it in <span class="brush">action</span></h2></div></div><div class="wrap"><div class="gallery" tabindex="0" aria-label="{esc(a["name"])} screenshots">{gb}</div></div></section>'
    price=f'<span class="chip">{esc(a["price"])}</span>' if a.get('price') else ''
    pb=play_btn(a,"primary")
    ben=''.join(f'<div class="card light-card rv"><span class="num">0{i+1}</span><h3 aria-level="2">{esc(b)}</h3></div>' for i,b in enumerate(a.get('benefits',[])))
    feat=''.join(f'<li>{esc(f)}</li>' for f in a.get('features',[]))
    steps=''.join(f'<li class="rv"><h3>{esc(x["title"])}</h3><p style="margin-top:.4rem">{esc(x["text"])}</p></li>' for x in a.get('howItWorks',[]))
    notes=''.join(f'<p class="note">{esc(n)}</p>' for n in a.get('notes',[]))
    tech=''.join(f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k,v in a.get('technical',{}).items())
    links=''.join(f'<a class="btn" href="{esc(l["url"])}" target="_blank" rel="noopener">{esc(l["label"])}</a>' for l in a.get('links',[]))
    return f'''<section class="apphero"><div class="wrap grid"><div><span class="eyebrow">{esc(a["category"])}</span><div class="row" style="margin-top:1.2rem"><img class="ico" src="{esc(a["icon"])}" alt="{esc(a["name"])} icon" width="96" height="96">{status_chip(a)}{price}</div><h1>{esc(a["name"])}</h1><p class="lead" style="font-weight:600;color:var(--ink)">{esc(a["tagline"])}</p><p class="lead" style="margin:1rem 0 1.8rem">{esc(a["description"])}</p><div class="row">{pb}<a class="btn" href="#features">All features</a>{('<a class="btn" href="'+esc(a["privacy"])+'" target="_blank" rel="noopener">Privacy Policy</a>') if a.get("privacy") else ""}</div></div><div class="frame rv" style="aspect-ratio:{esc(a.get("heroRatio") or "1024/500")}"><img src="{esc(a["hero"])}" alt="{esc(a["name"])} app banner" style="width:100%;height:100%;object-fit:cover"></div></div></section>
<section style="background:var(--cream2)"><div class="wrap"><div class="cards c4">{ben}</div></div></section>
<section id="features"><div class="wrap"><div class="sechead"><span class="eyebrow">Features</span><h2>What <span class="brush">{esc(a["name"])}</span> does</h2></div><ul class="feat">{feat}</ul></div></section>
<section style="background:var(--cream2)"><div class="wrap"><div class="sechead"><span class="eyebrow">How it works</span><h2>Four <span class="brush">steps</span></h2></div><ol class="steps" style="padding:0">{steps}</ol>{notes}</div></section>
{g}
<section style="background:var(--cream2)"><div class="wrap"><div class="sechead"><span class="eyebrow">Technical</span><h2>The <span class="brush">details</span></h2></div><dl class="tech">{tech}</dl><div class="row" style="margin-top:2rem">{play_btn(a,"primary")}{links}<a class="btn" href="apps.html">All apps</a></div></div></section>
{more_apps(a)}
<div class="lb" role="dialog" aria-modal="true" aria-label="Screenshot viewer"><button aria-label="Close">&times;</button></div>'''

pages={}
pages['index.html']=head('index.html','CartonIQ | Independent Android developer and app studio','CartonIQ builds useful, lightweight, privacy-conscious Android apps. Explore the apps, read the latest updates, or hire an Android developer.','home','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":[{"@type":"Organization","@id":D+"/#org","name":"CartonIQ","url":D+"/","logo":D+"/assets/brand/cartoniq-logo.png","email":SITE["email"],"founder":{"@type":"Person","name":"Mohd Arsh"},"address":{"@type":"PostalAddress","addressLocality":"New Delhi","addressCountry":"IN"},"sameAs":[SITE["github"]]},{"@type":"WebSite","@id":D+"/#site","url":D+"/","name":"CartonIQ","publisher":{"@id":D+"/#org"}}]},ensure_ascii=False)+'</script>')+f'''
<section class="hero"><svg class="doodle" style="left:1.5%;bottom:3%;width:56px" viewBox="0 0 64 64" aria-hidden="true"><path d="M32 6l6 18 18 2-14 12 5 18-15-10-15 10 5-18L8 26l18-2z"/></svg><svg class="doodle c" style="left:46%;bottom:4%;width:120px" viewBox="0 0 120 30" aria-hidden="true"><path d="M4 18c10-16 18-16 28 0s18 16 28 0 18-16 28 0 14 10 28 0"/></svg><span class="dots" style="right:-60px;bottom:-40px"></span><div class="wrap grid"><div><span class="eyebrow">Independent Android developer</span><h1>Carton<span class="brush">IQ</span></h1><p class="lead" style="margin-bottom:2rem">Useful, lightweight, privacy-conscious Android apps, designed and built by one developer. Explore the apps below.</p><div class="row"><a class="btn primary" href="apps.html">Explore our apps {I("arrow-right")}</a><a class="btn" href="about.html">About CartonIQ</a></div></div><div class="mascot"><svg class="badge" viewBox="0 0 160 160" role="img" aria-label="Android apps, made in New Delhi"><defs><path id="bc" d="M80 80m-58 0a58 58 0 1 1 116 0a58 58 0 1 1-116 0"/></defs><circle cx="80" cy="80" r="77" fill="#0E0E0E"/><text font-family="SpaceMono,monospace" font-size="13" font-weight="700" fill="#F4EEDF"><textPath href="#bc" textLength="352" lengthAdjust="spacing">ANDROID APPS • MADE IN NEW DELHI • </textPath></text><circle cx="80" cy="80" r="33" fill="#12D6EE"/><text x="80" y="91" text-anchor="middle" font-family="Bricolage,sans-serif" font-weight="800" font-size="32" fill="#0E0E0E">IQ</text></svg><span class="blob-slot"></span><img src="assets/brand/cartoniq-logo-512.webp" alt="CartonIQ cat-C mascot peeking over the letter C" width="430" height="430"></div></div></section>
<div class="tapewrap" aria-hidden="true"><div class="tape"><div>{"".join("<span>Offline-first</span><i>/</i><span>Lightweight</span><i>/</i><span>Everyday tools</span><i>/</i><span>Privacy-conscious</span><i>/</i>"*4)}</div></div></div>
'''+sec(sh('Our apps','Apps <span class="brush">built to be used</span>'),'<div id="home-apps">'+home_apps()+'</div><div class="row rv" style="margin-top:2.5rem"><a class="btn dark" href="apps.html">All apps '+I("arrow-right")+'</a></div>','',"")+f'''
<section class="why"><span class="peek-slot"></span><div class="wrap">{sh('Why CartonIQ','Small apps, <span class="brush">honest</span> engineering')}<div class="cards c4">{whyh}</div></div></section>
'''+sec(sh('About','One developer, <span class="brush">full attention</span>'),'<div class="split"><p class="lead rv">CartonIQ is an independent Android developer based in New Delhi. Every app is designed, written, tested and published by one person, so the details get real care. Apps are written in Kotlin with Jetpack Compose, and built right from a phone.</p><div class="paper rv"><div class="tags"><span>Kotlin</span><span>Jetpack Compose</span><span>Material 3</span><span>Room</span><span>Android Keystore</span></div><div class="row" style="margin-top:1.4rem"><a class="btn" href="about.html">Read more</a><a class="btn" data-github target="_blank" rel="noopener">GitHub</a></div></div></div>')+sec(sh('Latest updates','What’s <span class="brush">new</span>'),'<div id="updates-list">'+updates_list(3)+'</div><div class="row" style="margin-top:1.5rem"><a class="btn" href="updates.html">All updates</a></div>','',"background:var(--cream2)")+sec('','<div class="paper rv" style="text-align:center;padding:clamp(2rem,6vw,4rem)"><span class="sticker">Open for projects</span><span class="eyebrow">Contact / Hire me</span><h2 style="margin:1rem 0">Have an app in mind?</h2><p class="lead" style="margin:0 auto 1.8rem">Tell me what you need. I build Android apps from idea to Google Play.</p><div class="row" style="justify-content:center"><a class="btn primary" href="enquiry.html">Start a project enquiry</a><a class="btn" data-email></a></div></div>')+tail()
pages['apps.html']=head('apps.html','Our Apps | CartonIQ','All CartonIQ Android apps: CorruGo box costing, StealthText, PDF Atelier offline PDF editor, SilentSignal sound data transfer and ArshX offline AI.','apps')+f'''<section style="padding-bottom:1rem"><div class="wrap"><span class="eyebrow">Our apps</span><h1 style="font-size:clamp(3rem,11vw,7.5rem);margin:1rem 0">Made by <span class="brush">CartonIQ</span></h1><p class="lead">Every app here is built and maintained by one developer. More are on the way.</p></div></section><section style="padding-top:2rem"><div class="wrap"><div id="apps-list">{apps_list()}</div></div></section>'''+tail()
pages['app.html']=head('app.html','App | CartonIQ','Android app by CartonIQ.','app','<meta name="robots" content="noindex">')+'<div id="app-root"></div>'+tail()
pages['about.html']=head('about.html','About CartonIQ | Independent Android developer','CartonIQ is an independent Android developer in New Delhi building offline-first, lightweight, privacy-conscious apps with Kotlin and Jetpack Compose.','about')+sec('<span class="eyebrow">About</span><h1 style="font-size:clamp(3rem,11vw,7.5rem);margin:1rem 0 2rem">The cat behind <span class="brush">the C</span></h1>','<div class="split"><div><p class="lead">CartonIQ is an independent Android developer studio based in New Delhi. It makes practical apps that do one job well: price a box, hide a message, get on with the day.</p><p style="margin-top:1.2rem;max-width:38rem">The apps are designed, written, tested and published by a single developer, from idea to Google Play. They are written in Kotlin with Jetpack Compose, and the development workflow itself runs on an Android phone.</p></div><div class="mascot rv" style="max-width:380px;margin:auto"><img src="assets/brand/cartoniq-logo-512.webp" alt="CartonIQ cat-C mascot" width="380" height="380"></div></div>')+f'<section class="why"><span class="peek-slot"></span><div class="wrap">{sh("Philosophy","How I <span class=\'brush\'>build</span>")}<div class="cards c4">{whyh}</div></div></section>'+sec(sh('Technology','The <span class="brush">toolbox</span>'),'<div class="paper rv"><div class="tags"><span>Kotlin</span><span>Jetpack Compose</span><span>Material 3</span><span>Room database</span><span>Android Keystore</span><span>Google Play Billing</span><span>Google AdMob</span></div><div class="row" style="margin-top:1.6rem"><a class="btn" data-github target="_blank" rel="noopener">GitHub</a><a class="btn primary" href="enquiry.html">Hire me</a></div></div>')+tail()
pages['updates.html']=head('updates.html','Updates | CartonIQ','News and release announcements from CartonIQ.','updates')+sec('<span class="eyebrow">Updates</span><h1 style="font-size:clamp(3rem,11vw,7.5rem);margin:1rem 0 2.5rem">Latest <span class="brush">news</span></h1>','<div id="updates-list">'+updates_list()+'</div>')+tail()
pages['contact.html']=head('contact.html','Contact and Hire Me | CartonIQ','Contact CartonIQ for Android app development, or send a project enquiry.','contact')+sec('<span class="eyebrow">Contact / Hire me</span><h1 style="font-size:clamp(3rem,11vw,7.5rem);margin:1rem 0 2rem">Let’s <span class="brush">talk</span></h1>',f'<div class="cards c3"><div class="card light-card rv">{I("mail")}<h3 aria-level="2">Email</h3><p>For business, support and project work.</p><a class="btn" data-email style="word-break:break-all"></a></div><div class="card light-card rv">{I("send")}<h3 aria-level="2">Project enquiry</h3><p>Describe your idea, platform, budget and timeline.</p><a class="btn primary" href="enquiry.html">Open the form</a></div><div class="card light-card rv">{I("external-link")}<h3 aria-level="2">GitHub</h3><p>Browse the public work.</p><a class="btn" data-github target="_blank" rel="noopener">github.com/CartonIQ</a></div></div>')+tail()
opts=lambda l:''.join(f'<option>{x}</option>' for x in l)
pages['enquiry.html']=head('enquiry.html','Project Enquiry | CartonIQ','Send a project enquiry to CartonIQ: tell me about your Android app idea, features, budget and timeline.','enquiry')+sec('<span class="eyebrow">Project enquiry</span><h1 style="font-size:clamp(3rem,10vw,6.5rem);margin:1rem 0 1rem">Tell me about <span class="brush">your app</span></h1><p class="lead" style="margin-bottom:2rem">Fill this in and your email app opens with everything ready to send.</p>',f'''<div class="split" style="align-items:start"><form id="enq" class="form paper" action="mailto:{SITE["email"]}" method="post" enctype="text/plain"><div class="two"><label>Name<input name="name" required autocomplete="name"></label><label>Email<input name="email" type="email" required autocomplete="email"></label></div><div class="two"><label>Project type<select name="type" required>{opts(["New Android app","Update an existing app","UI / UX design","Bug fixes and maintenance","Not sure yet"])}</select></label><label>Platform<select name="platform">{opts(["Android","Android + web","Other (explain below)"])}</select></label></div><label>Detailed requirements<textarea name="req" required placeholder="What should the app do, and who is it for?"></textarea></label><label>Expected features<textarea name="features" placeholder="List the key features, one per line"></textarea></label><div class="two"><label>Budget<input name="budget" placeholder="e.g. ₹50,000 or a range"></label><label>Timeline<input name="timeline" placeholder="e.g. 6 weeks"></label></div><label>Reference files or links<input name="files" placeholder="Links to designs or documents (or attach files in your email)"></label><button class="btn primary" type="submit">{I("send")} Prepare my enquiry</button><div id="enq-status" class="status" role="status"></div><span id="enq-copy" hidden></span></form><aside><div class="paper rv"><h3 aria-level="2">Direct contact</h3><p style="margin:.6rem 0 1rem">Prefer to write it yourself?</p><a class="btn" data-email style="word-break:break-all"></a></div></aside></div>''')+tail()
def fill(h):
    h=re.sub(r'<a ([^>]*?)data-email([^>]*)></a>',lambda m:f'<a {m[1]}data-email{m[2]} href="mailto:{SITE["email"]}">{SITE["email"]}</a>',h)
    return re.sub(r'<a ([^>]*?)data-github([^>]*)>',lambda m:f'<a {m[1]}data-github{m[2]} href="{SITE["github"]}">',h)
pages['privacy.html']=head('privacy.html','Privacy Policy | CartonIQ','Privacy policies for CartonIQ Android apps.','privacy')+sec('<span class="eyebrow">Privacy</span><h1 style="font-size:clamp(3rem,11vw,7.5rem);margin:1rem 0 2rem">Privacy <span class="brush">Policy</span></h1>','<div class="paper rv"><p class="lead">Each CartonIQ app has its own privacy policy. Choose your app below.</p><ul style="margin-top:1.2rem;line-height:2">'+''.join(f'<li><a href="{esc(a.get("privacy","#"))}" target="_blank" rel="noopener">{esc(a["name"])} Privacy Policy</a></li>' for a in visible if a.get('privacy'))+'</ul></div>')+tail()
for f,h in pages.items(): open(f,'w').write(fill(h))
open('robots.txt','w').write(f"User-agent: *\nAllow: /\nSitemap: {D}/sitemap.xml\n")
apps=[a['slug'] for a in json.load(open('data/apps.json'))['apps'] if a['status']!='hidden']
urls=[f"{D}/"]+[f"{D}/{p}" for p in ['apps.html','about.html','updates.html','contact.html','enquiry.html','privacy.html']]+[f"{D}/apps/{s}/" for s in apps]
import datetime as _dt
_lm=_dt.date.today().isoformat()
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{_lm}</lastmod></url>\n' for u in urls).replace('&','&amp;')+'</urlset>\n')
print('pages',list(pages))

# ---------- static per-app pages (SEO) + 404 ----------
cat={'Business tools':'BusinessApplication','Privacy and security':'SecurityApplication','Productivity':'BusinessApplication','Communication':'CommunicationApplication','AI and productivity':'UtilitiesApplication','Utilities':'UtilitiesApplication'}
def num(p):
    m=re.search(r'[\d,.]+',p or '');return float(m.group().replace(',','')) if m and '₹' in (p or '') else 0
for a in APPS:
    if a['status']=='hidden': continue
    sl=a['slug']; os.makedirs(f'apps/{sl}',exist_ok=True)
    url=f"{D}/apps/{sl}/"
    title=a.get('seoTitle') or f"{a['name']} for Android | CartonIQ"
    desc=a.get('seoDesc') or a['short']
    pr=num(a.get('price')); pr=int(pr) if pr==int(pr) else pr
    ld={"@context":"https://schema.org","@graph":[
      {"@type":"MobileApplication","@id":url+"#app","name":a['name'],"operatingSystem":"Android","applicationCategory":cat.get(a['category'],'UtilitiesApplication'),"description":desc,"url":url,"image":f"{D}/{a['icon']}","screenshot":[f"{D}/{s['src']}" for s in a.get('screenshots',[])],"featureList":a.get('features',[]),"downloadUrl":a.get('playUrl',''),"installUrl":a.get('playUrl',''),"offers":{"@type":"Offer","price":str(pr),"priceCurrency":"INR","availability":"https://schema.org/InStock"},"author":{"@type":"Person","name":"Mohd Arsh"},"publisher":{"@type":"Organization","name":"CartonIQ","url":D+"/"}},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":D+"/"},{"@type":"ListItem","position":2,"name":"Our Apps","item":D+"/apps.html"},{"@type":"ListItem","position":3,"name":a['name'],"item":url}]}]}
    if a.get('release',{}).get('minAndroid'): ld["@graph"][0]["softwareRequirements"]=a['release']['minAndroid']
    ld=json.dumps(ld,ensure_ascii=False)
    hd=head(f'apps/{sl}/',title,desc,'app',f'<script type="application/ld+json">{ld}</script>',img=f"{D}/{a['hero']}").replace('<body data-page="app">',f'<body data-page="app" data-app="{sl}">')
    open(f'apps/{sl}/index.html','w').write(hd+f'<div id="app-root" data-static="1">{app_detail(a)}</div>'+tail())
open('404.html','w').write(head('404.html','Page not found | CartonIQ','This page could not be found.','404','<meta name="robots" content="noindex">')+'<section><div class="wrap"><span class="eyebrow">404</span><h1 style="font-size:clamp(3rem,12vw,8rem);margin:1rem 0">Lost <span class="brush">cat</span></h1><p class="lead" style="margin-bottom:2rem">That page does not exist. Let\'s get you back to the apps.</p><div class="row"><a class="btn primary" href="apps.html">Our apps</a><a class="btn" href="index.html">Home</a></div></div></section>'+tail())
print('app pages:',[a['slug'] for a in visible])
