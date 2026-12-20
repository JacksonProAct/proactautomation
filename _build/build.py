#!/usr/bin/env python3
"""Builds the ProAct Automation site pages from partials.

Run from the repo root:  python3 _build/build.py
Edit the partials or the page content below, then re-run and commit the output.
This folder is excluded from the live site by .assetsignore.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PART = os.path.join(ROOT, '_build', 'partials')
SITE = 'https://proactautomation.com.au'
QUOTE_FORM = 'https://book.servicem8.com/request_service_booking?strVendorUUID=0d01a85b-b006-4ba6-b01d-2421ea84b3cb#019feb6a-5a67-7d99-9526-488c46361b2b'


def part(name):
    with open(os.path.join(PART, name + '.html')) as f:
        h = f.read()
    # links and assets work from any page depth
    h = h.replace('href="#contact"', 'href="/contact/"').replace('href="#services"', 'href="/services/"')
    h = h.replace('href="#food-beverage"', 'href="/food-beverage/"').replace('href="#faq"', 'href="/faq/"')
    h = re.sub(r'src="(?!/|https?:|data:)', 'src="/', h)
    return h


BUSINESS = {
    "@type": "Electrician",
    "@id": SITE + "/#business",
    "name": "ProAct Automation",
    "legalName": "ProAct Automation Pty Ltd",
    "url": SITE + "/",
    "logo": SITE + "/proact-logo.png",
    "image": SITE + "/og-image.jpg",
    "description": "Industrial electrical and automation contractor based on the Northern Gold Coast. One licensed contractor handles both the electrical work and the PLC, HMI, SCADA and drives programming, with a focus on food and beverage production lines.",
    "slogan": "One contractor from code to switchboard.",
    "email": "info@proactautomation.com.au",
    "telephone": "+61481583220",
    "address": {"@type": "PostalAddress", "addressLocality": "Gold Coast", "addressRegion": "QLD", "addressCountry": "AU"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "06:00", "closes": "16:00"}],
    "areaServed": [
        {"@type": "City", "name": "Gold Coast"}, {"@type": "City", "name": "Brisbane"},
        {"@type": "City", "name": "Logan"}, {"@type": "City", "name": "Ipswich"},
        {"@type": "AdministrativeArea", "name": "South East Queensland"},
        {"@type": "AdministrativeArea", "name": "Northern Rivers, New South Wales"}],
    "founder": {"@type": "Person", "name": "Jackson Price", "image": SITE + "/jackson-price.webp"},
    "identifier": [
        {"@type": "PropertyValue", "propertyID": "QLD Electrical Contractor Licence", "value": "1513222"},
        {"@type": "PropertyValue", "propertyID": "ABN", "value": "79 967 749 932"}],
    "knowsAbout": ["PLC programming", "SCADA", "HMI", "Variable speed drives", "Industrial electrical", "Motor control centres",
                   "Machine vision", "Date coding", "Food and beverage manufacturing", "Siemens TIA Portal", "Rockwell Studio 5000",
                   "FactoryTalk", "Citect SCADA", "Ignition SCADA", "Beckhoff TwinCAT", "B&R Automation Studio"],
    "sameAs": ["https://www.linkedin.com/company/proactautomation"],
}

SERVICES = [
    ("new-builds", "New installs and line projects"), ("plc-upgrades", "Control system upgrades and PLC migrations"),
    ("commissioning", "Commissioning"), ("scada", "SCADA and plant data"), ("vision-inspection", "Vision and inspection systems"),
    ("optimisation", "Line optimisation"), ("industrial-electrical", "Industrial electrical contracting"),
    ("parts-supply", "Automation parts supply, including obsolete parts"), ("diagnostics", "Fault finding and diagnostics")]

NAV = [("/services/", "Services"), ("/parts/", "Parts"), ("/food-beverage/", "Food &amp; beverage"), ("/about/", "About"), ("/faq/", "FAQ"), ("/contact/", "Contact")]


DETAIL = [
    ("new-builds", "New installs &amp; projects", "From the first sketch to a line running product.",
     "New lines, machine installs, line extensions and plant modifications. Control panels, code, installation and commissioning delivered by one contractor, so the drawings and the code stay in step.",
     ["Control philosophy and functional descriptions", "Switchboards, control panels and MCCs", "PLC, HMI and drives programming", "Installation, testing and commissioning on your product", "Full handover pack: drawings, backups and manuals"]),
    ("plc-upgrades", "Control system upgrades", "Obsolete hardware, without losing how the line runs.",
     "Legacy PLCs moved to current hardware. The existing code is read and documented first, so the process knowledge built up over the years isn&rsquo;t lost in the move.",
     ["Siemens S5 and S7-300/400 to S7-1500 and TIA Portal", "Allen-Bradley PLC-5 and SLC 500 to ControlLogix and CompactLogix", "Existing code reviewed and documented before anything changes", "Cutovers planned around your shutdown windows", "Backups and as-built documentation at handover"]),
    ("commissioning", "Commissioning", "Started up properly, handed over properly.",
     "Commissioning of new and modified machines, lines and control systems, including imported machines and equipment supplied by OEMs and other integrators. The electrical and the code are checked by the same contractor, so problems get fixed on the spot instead of passed between trades.",
     ["I/O and loop checks against the drawings", "Functional and safety function testing", "Running up on product with your operators", "Imported and OEM machines connected and tested by a licensed electrical contractor", "Punch lists closed out and drawings updated to as-built"]),
    ("scada", "SCADA &amp; data", "See what your line is actually doing.",
     "New SCADA and HMI systems, or tidying up the one you&rsquo;ve got. Downtime, rate loss and alarms captured in a way operators and managers will actually use.",
     ["Ignition, FactoryTalk View and Citect SCADA", "HMI screen design that operators can read at a glance", "Downtime, OEE and production reporting", "Alarm rationalisation and historian setup", "Connecting PLCs, drives and field devices into one view"]),
    ("vision-inspection", "Vision &amp; inspection", "Catch the bad one before it leaves the building.",
     "Fill level, cap, label and date code checks tied back into the line control, with reject systems that actually reject what they should.",
     ["Fill level and cap presence checks", "Label and date code verification", "Reject systems that confirm the reject", "Results logged against batch and shift", "Integration with the PLC and SCADA"]),
    ("optimisation", "Line optimisation", "More out of the line you already own.",
     "Faster changeovers, fewer nuisance stops and better speed matching between machines, usually without buying new equipment.",
     ["Changeover and recipe handling", "Speed matching and buffering between machines", "Nuisance stops found and removed", "Start-up and run-out sequences sorted", "Before and after numbers so you can see the gain"]),
    ("industrial-electrical", "Industrial electrical", "Licensed electrical by the people who write the code.",
     "Licensed electrical contracting for production plants (QLD Electrical Contractor Licence 1513222), done by the same contractor that programs the line.",
     ["Switchboards and control panels", "Motor control and VSD installs", "Machine and line wiring", "Field instrumentation", "Testing and certification", "Plant modifications and relocations"]),
    ("parts-supply", "Automation parts supply", "Any automation part, with optional pre-programming for your application.",
     "PLCs, HMIs, drives, I/O, sensors, safety gear, networking, power supplies and spares, for current and obsolete platforms. Send us the part number and we&rsquo;ll track it down and get a competitive quote back to you quickly, with fast supply once it&rsquo;s ordered. If you want, we can also pre-program and configure it for your application before it ships, so it&rsquo;s as close to plug and play as possible when it arrives.",
     ["PLCs, HMIs, drives, I/O, sensors, safety and networking", "Current and hard-to-find obsolete parts", "Optional pre-programming for your application: PLC code, HMI projects, drive parameters, network settings", "Siemens, Allen-Bradley, Schneider, Omron and more", "Quick turnaround on quotes and supply", "Send a part number or a photo of the label", "Critical spares lists, and upgrade options for discontinued parts"]),
    ("diagnostics", "Fault finding &amp; diagnostics", "Found at the cause, not the symptom.",
     "Intermittent faults are where having the electrical and the code in one head pays off. No back and forth between &ldquo;it&rsquo;s the wiring&rdquo; and &ldquo;it&rsquo;s the program&rdquo;.",
     ["Intermittent trips and drive faults", "Comms and network problems", "Machines with no drawings or nobody left who knows the code", "Breakdown callouts, with after-hours available (rates apply)", "Root cause written up so it doesn&rsquo;t come back"])
]


def header(path):
    chev = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    mega = ''.join('<a href="%s"><b>%s</b><span>%s</span></a>' % ('/parts/' if d[0] == 'parts-supply' else '/services/#' + d[0], d[1], d[2]) for d in DETAIL) + '<a href="/food-beverage/"><b>Food &amp; beverage lines</b><span>Built around hygiene, changeovers and traceability.</span></a>'
    items = []
    for u, t in NAV:
        cur = ' aria-current="page"' if path == u else ''
        if u == '/services/':
            items.append('<div class="nav-item has-mega"><a href="%s"%s class="nl">%s%s</a>'
                         '<div class="mega" role="group" aria-label="Services"><div class="mega-grid">%s</div>'
                         '<div class="mega-foot"><span>Not sure what you need?</span><a href="/contact/">Tell us the problem &rarr;</a></div></div></div>'
                         % (u, cur, t, chev, mega))
        else:
            items.append('<a href="%s"%s class="nl">%s</a>' % (u, cur, t))
    links = ''.join(items)
    return '''<header class="nav">
  <div class="nav-inner">
    <a href="/" class="nav-logo" aria-label="ProAct Automation home">
      <img class="logo-c" src="/proact-logo-240.webp" alt="ProAct Automation" width="240" height="144">
      <img class="logo-w" src="/proact-logo-white-240.webp" alt="" width="240" height="144" aria-hidden="true">
    </a>
    <nav class="nav-links" id="navMenu" aria-label="Main">%s
      <div class="nav-mob">
        <a href="tel:+61481583220" class="btn btn-ghost"><svg><use href="#i-phone"/></svg>0481 583 220</a>
        <a href="/contact/" class="btn">Request a quote <span class="arr">&rarr;</span></a>
        <p>Mon&ndash;Fri 6am&ndash;4pm &middot; after-hours breakdowns available</p>
      </div>
    </nav>
    <a class="nav-phone" href="tel:+61481583220" aria-label="Call 0481 583 220"><svg><use href="#i-phone"/></svg><span>0481 583 220</span></a>
    <a href="/contact/" class="nav-cta">Request a quote</a>
    <button class="nav-toggle" id="navToggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="navMenu"><span></span><span></span></button>
  </div>
</header>''' % links


ICONS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-phone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></symbol>
  <symbol id="i-mail" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></symbol>
  <symbol id="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10" opacity=".25"/><path d="m8 12.5 2.6 2.5L16 9.5"/></symbol>
  <symbol id="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="10" opacity=".25"/><path d="m9 9 6 6M15 9l-6 6"/></symbol>
</svg>'''


def page(path, title, desc, body, schema_extra=(), scripts=(), crumb=None, noindex=False):
    url = SITE + path
    graph = [BUSINESS] if path == '/' else [{"@type": "Electrician", "@id": SITE + "/#business", "name": "ProAct Automation", "url": SITE + "/", "telephone": "+61481583220"}]
    page_node = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
                 "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "ProAct Automation"},
                 "about": {"@id": SITE + "/#business"}, "inLanguage": "en-AU"}
    graph.append(page_node)
    if crumb:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    graph.extend(schema_extra)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)
    js = ''.join('<script src="%s" defer></script>\n' % s for s in ('/motion.min.js', '/site.js') + tuple(scripts))
    html = '''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="UTF-8">
<script>document.documentElement.classList.add('js');</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ProAct Automation">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_AU">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{ld}
</script>
<meta name="theme-color" content="#0B111E">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/favicon.png">
<link rel="preload" as="image" href="/proact-logo-240.webp" type="image/webp">
<link rel="preload" href="/fonts/archivo-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{icons}
{header}

<main id="main">
{body}
</main>

{footer}
{js}</body>
</html>
'''.format(robots='<meta name="robots" content="noindex">\n' if noindex else '', title=title, desc=desc, url=url, site=SITE, ld=ld, icons=ICONS, header=header(path), body=body,
           footer=part('footer'), js=js)
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    import hashlib
    for a in ('styles.css', 'motion.min.js', 'site.js', 'line-demo.js', 'sphere.js', 'forms.js'):
        h = hashlib.md5(open(a, 'rb').read()).hexdigest()[:8]
        html = html.replace('"/%s"' % a, '"/%s?v=%s"' % (a, h))
    with open(out, 'w') as f:
        f.write(html)
    return path


def phero(kicker, h1, g, lead, crumb):
    return '''<section class="phero dark">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span aria-current="page">{crumb}</span></nav>
    <span class="kicker reveal">{kicker}</span>
    <h1 class="reveal d1">{h1} <span class="g">{g}</span></h1>
    <p class="lead reveal d2">{lead}</p>
    <div class="actions reveal d3"><a href="/contact/" class="btn">Request a quote <span class="arr">&rarr;</span></a><a href="tel:+61481583220" class="btn btn-ghost"><svg><use href="#i-phone"/></svg>0481 583 220</a></div>
  </div>
</section>
'''.format(kicker=kicker, h1=h1, g=g, lead=lead, crumb=crumb)


CTA = '''<section class="cta-band">
  <div class="wrap cta-inner">
    <div>
      <h2 class="reveal">Got a project, an upgrade or a line that needs work?</h2>
      <p class="reveal d1">Send the details or call. Don&rsquo;t know who to call? Call us, we&rsquo;ll figure it out.</p>
    </div>
    <div class="actions reveal d2"><a href="/contact/" class="btn btn-white">Request a quote <span class="arr">&rarr;</span></a><a href="tel:+61481583220" class="btn btn-ghost"><svg><use href="#i-phone"/></svg>0481 583 220</a></div>
  </div>
</section>
'''

# ---------------------------------------------------------------- HOME
home_services = part('services').replace('From new lines and major upgrades to support on the lines you already run, with one contractor across the electrical and the code.</p>',
    'From new lines and major upgrades to support on the lines you already run, with one contractor across the electrical and the code. <a class="textlink" href="/services/">See every service &rarr;</a></p>')
fb = part('fb')
fb_teaser = fb[:fb.index('    <div class="constraints">')] + '''    <div class="fb-foot reveal">
      <p>Hygiene, changeovers, traceability and downtime: we know what matters on a food line.</p>
      <a href="/food-beverage/" class="btn">Food &amp; beverage work <span class="arr">&rarr;</span></a>
    </div>
  </div>
</section>
'''
founder_strip = '''<section class="founder-strip">
  <div class="wrap fs-inner">
    <img class="reveal" src="/jackson-price.webp" alt="Jackson Price, founder of ProAct Automation" width="800" height="800" loading="lazy">
    <div>
      <span class="kicker reveal">Who&rsquo;s behind ProAct</span>
      <p class="fs-quote reveal d1">Electrical and automation under one roof, so nothing gets lost between <span class="g">the panel and the code.</span></p>
      <a class="textlink reveal d2" href="/about/">About ProAct Automation &rarr;</a>
    </div>
  </div>
</section>
'''
page('/', 'ProAct Automation | Industrial Electrical &amp; PLC Automation, Gold Coast &amp; Brisbane',
     'One contractor for licensed industrial electrical and PLC, SCADA and drives programming. Food and beverage specialists. Gold Coast, Brisbane, SEQ and Northern NSW. Call 0481 583 220.',
     part('hero') + part('services-home') + part('why') + part('brands-sphere') + founder_strip + part('statement').replace('<div class="wrap">', '<div class="wrap st-grid"><div>', 1).replace('</div>\n  </div>\n</section>', '</div></div>\n    <ol class="st-steps reveal d2"><li><b>Call or send the details</b><span>Photos, drawings or a part number help us move fast.</span></li><li><b>We look at it properly</b><span>A free site assessment, so we see the job first-hand.</span></li><li><b>You get a clear quote</b><span>Scope, assumptions and timing in writing, before any work starts.</span></li></ol>\n  </div>\n</section>', 1),
     scripts=('/sphere.js',),
     schema_extra=[{"@type": "Service", "name": n, "url": SITE + "/services/#" + k, "provider": {"@id": SITE + "/#business"}} for k, n in SERVICES],
     )

# ---------------------------------------------------------------- SERVICES
MORE = '''<section>
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">Specialist services</span>
        <h2 class="h2 reveal d1">More of what <span class="g">we do.</span></h2>
      </div>
      <p class="lead reveal d2">Each of these has its own page with the detail.</p>
    </div>
    <div class="enq-list two reveal"><a class="enq-card" href="/services/switchboard-upgrades/"><b>Switchboard &amp; MCC upgrades</b><span>Boards and MCCs upgraded around your shutdowns</span><em>&rarr;</em></a><a class="enq-card" href="/services/control-panels/"><b>Control panel builds</b><span>Built, tested and programmed before site</span><em>&rarr;</em></a><a class="enq-card" href="/services/machine-safety/"><b>Machine safety systems</b><span>Safety PLCs, interlocks, light curtains and e-stops</span><em>&rarr;</em></a><a class="enq-card" href="/services/electrical-drawings/"><b>Electrical CAD drawings</b><span>Schematics, layouts, single-lines and as-builts</span><em>&rarr;</em></a></div>
    <div class="head" style="margin-top:56px">
      <div>
        <span class="kicker reveal">By area</span>
        <h2 class="h2 reveal d1">Where <span class="g">we work.</span></h2>
      </div>
    </div>
    <div class="enq-list two reveal"><a class="enq-card" href="/plc-programming-gold-coast/"><b>PLC programming Gold Coast</b><span>Yatala, Coomera, Molendinar, Burleigh and the Tweed</span><em>&rarr;</em></a><a class="enq-card" href="/plc-programming-brisbane/"><b>PLC programming Brisbane</b><span>Brisbane, Logan and Ipswich</span><em>&rarr;</em></a><a class="enq-card" href="/industrial-electrician-gold-coast/"><b>Industrial electrician Gold Coast</b><span>Licensed electrical for Gold Coast plants</span><em>&rarr;</em></a><a class="enq-card" href="/industrial-electrician-brisbane/"><b>Industrial electrician Brisbane</b><span>Factory and plant electrical</span><em>&rarr;</em></a><a class="enq-card" href="/northern-nsw/"><b>Northern NSW</b><span>Tweed, Byron, Ballina, Lismore and Casino</span><em>&rarr;</em></a><a class="enq-card" href="/areas/"><b>All areas we cover</b><span>Gold Coast, Brisbane and Northern NSW</span><em>&rarr;</em></a></div>
  </div>
</section>
'''
rows = ''
for i, (k, h, tag, p, items) in enumerate(DETAIL):
    rows += '''  <article class="sdetail reveal" id="{k}">
    <div>
      <span class="snum">{n:02d}</span>
      <h2>{h}</h2>
      <p class="stag">{tag}</p>
      <p>{p}</p>
      <a class="btn" href="/contact/">Talk to us about this <span class="arr">&rarr;</span></a>
    </div>
    <ul>{li}</ul>
  </article>
'''.format(k=k, n=i + 1, h=h, tag=tag, p=p, li=''.join('<li><svg><use href="#i-check"/></svg>%s</li>' % x for x in items))
    rows = rows.replace('<a class="btn" href="/contact/">Talk to us about this', '<a class="btn" href="%s">Talk to us about this' % {'industrial-electrical': '/contact/electrical/', 'diagnostics': '/contact/support/', 'parts-supply': '/parts/'}.get(k, '/contact/project/'))
    if k == 'parts-supply':
        rows = rows.replace('<a class="btn" href="/parts/">Talk to us about this <span class="arr">&rarr;</span></a>\n    </div>\n    <ul>' + ''.join('<li><svg><use href="#i-check"/></svg>%s</li>' % x for x in items),
                            '<a class="btn" href="/parts/">See parts supply <span class="arr">&rarr;</span></a>\n    </div>\n    <ul>' + ''.join('<li><svg><use href="#i-check"/></svg>%s</li>' % x for x in items))
services_body = phero('Services', 'Industrial automation and electrical,', 'start to finish.',
                      'PLC, SCADA, drives, vision and licensed industrial electrical for production plants across the Gold Coast, Brisbane, South East Queensland and Northern NSW.', 'Services')
services_body += '''<section class="tinted">
  <div class="wrap">
    <div class="jump reveal"><span>Jump to:</span>''' + ''.join('<a href="#%s">%s</a>' % (k, h) for k, h, *_ in DETAIL) + '''</div>
''' + rows + '''    <div class="callout reveal">
      <div><b>Line down?</b><span>Monday to Friday, 6am to 4pm. After-hours breakdown callouts available (rates apply).</span></div>
      <a href="tel:+61481583220"><svg><use href="#i-phone"/></svg>0481 583 220</a>
    </div>
  </div>
</section>
''' + MORE + '''<section>
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">How a job runs</span>
        <h2 class="h2 reveal d1">Every stage, <span class="g">one contractor.</span></h2>
      </div>
      <p class="lead reveal d2">No hand-offs between an integrator and an electrician. One company carries the job from the first look to handover, with one point of contact the whole way.</p>
    </div>
''' + part('steps').replace('margin-top:56px', '') + '''  </div>
</section>
''' + CTA
page('/services/', 'Services | PLC, SCADA &amp; Industrial Electrical | ProAct Automation',
     'New installs and line projects, control system upgrades, commissioning, SCADA, vision, licensed industrial electrical, automation parts supply (including obsolete parts) and fault finding. Gold Coast, Brisbane, SEQ and Northern NSW.',
     services_body, crumb='Services',
     schema_extra=[{"@type": "Service", "@id": SITE + "/services/#" + k, "name": n, "url": SITE + "/services/#" + k, "provider": {"@id": SITE + "/#business"},
                    "areaServed": ["Gold Coast", "Brisbane", "South East Queensland", "Northern NSW"]} for k, n in SERVICES])

# ---------------------------------------------------------------- FOOD & BEV
fb_page = phero('Food &amp; beverage', 'Automation and electrical for', 'food and beverage lines.',
                'Years on high-speed FMCG lines. Filling, capping, labelling, date coding, inspection, packing and palletising, plus the process and CIP side upstream.', 'Food &amp; beverage')
fb_body = fb.replace('<h2 class="h2 reveal d1">Food and beverage <span class="g">production.</span></h2>', '<h2 class="h2 reveal d1">The whole line, <span class="g">end to end.</span></h2>')
fb_body = fb_body.replace('<span class="kicker reveal">Where we\'re strongest</span>', '<span class="kicker reveal">Where we&rsquo;re strongest</span>')
fb_page += part('linedemo') + fb_body + '''<section>
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">What we do for food and beverage plants</span>
        <h2 class="h2 reveal d1">New lines, upgrades <span class="g">and everything after.</span></h2>
      </div>
      <p class="lead reveal d2">From new lines and machine installs to upgrades and modifications on lines that are already running. If it isn&rsquo;t on this list, call anyway.</p>
    </div>
    <div class="jobs">
      <div class="job reveal"><h3>New lines and machine installs</h3><p>Fillers, cappers, labellers, conveyors and packers installed, wired, programmed and commissioned on your product.</p></div>
      <div class="job reveal d1"><h3>Line extensions and modifications</h3><p>New machines, conveyors and panels added to running lines without breaking what already works.</p></div>
      <div class="job reveal d2"><h3>Control system upgrades</h3><p>Obsolete PLCs, HMIs and drives moved to current platforms, with cutovers planned around your shutdowns.</p></div>
      <div class="job reveal"><h3>Vision and traceability</h3><p>Fill, cap, label and date code inspection with rejects that confirm, tied into batch and shift data.</p></div>
      <div class="job reveal d1"><h3>Changeovers and recipes</h3><p>Product changes handled by recipe, not by an operator with a spanner and a notebook.</p></div>
      <div class="job reveal d2"><h3>Support for the lines you run</h3><p>Breakdowns, intermittent faults and old machines with no drawings, brought back under control and documented.</p></div>
    </div>
  </div>
</section>
''' + CTA
page('/food-beverage/', 'Food &amp; Beverage Automation | Gold Coast &amp; Brisbane | ProAct Automation',
     'New lines, upgrades, PLC, vision and licensed electrical for food and beverage production lines in South East Queensland and Northern NSW. Filling, capping, labelling, inspection and palletising.',
     fb_page, crumb='Food &amp; beverage', scripts=('/line-demo.js',))

# ---------------------------------------------------------------- PARTS
MAIL_PARTS = 'mailto:parts@proactautomation.com.au?subject=Parts%20enquiry'
parts_page = '''<section class="phero dark">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span aria-current="page">Parts</span></nav>
    <span class="kicker reveal">Automation parts supply</span>
    <h1 class="reveal d1">Any automation part, <span class="g">quoted and delivered.</span></h1>
    <p class="lead reveal d2">PLCs, HMIs, drives, sensors and everything in between, current or obsolete. Tell us the part you need and we&rsquo;ll get a competitive quote back to you quickly, then get it to you. If you want, we can pre-program it for your application too.</p>
    <div class="actions reveal d3"><a href="/contact/parts/" class="btn">Request a parts quote <span class="arr">&rarr;</span></a><a href="tel:+61481583220" class="btn btn-ghost"><svg><use href="#i-phone"/></svg>0481 583 220</a></div>
    <div class="hero-meta reveal d3">
      <span><svg><use href="#i-check"/></svg>Current and obsolete parts</span>
      <span><svg><use href="#i-check"/></svg>Quick turnaround on quotes and supply</span>
      <span><svg><use href="#i-check"/></svg>Optional pre-programming for your application</span>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">What we supply</span>
        <h2 class="h2 reveal d1">If it&rsquo;s on the panel or the machine, <span class="g">we can quote it.</span></h2>
      </div>
      <p class="lead reveal d2">One supplier for the whole bill of materials, from a single replacement sensor to every part for a new panel.</p>
    </div>
    <div class="jobs">
      <div class="job reveal"><h3>PLCs and I/O</h3><p>CPUs, I/O cards, comms modules, remote I/O, racks and memory cards.</p></div>
      <div class="job reveal d1"><h3>HMIs and industrial PCs</h3><p>Operator panels, touch screens, panel PCs and SCADA hardware.</p></div>
      <div class="job reveal d2"><h3>Drives and motion</h3><p>VSDs, servo drives and motors, soft starters, encoders and gearboxes.</p></div>
      <div class="job reveal"><h3>Sensors and instrumentation</h3><p>Proximity, photoelectric and ultrasonic sensors, plus pressure, temperature, flow and level instruments.</p></div>
      <div class="job reveal d1"><h3>Safety</h3><p>Safety relays and controllers, light curtains, interlock switches, e-stops and safety PLCs.</p></div>
      <div class="job reveal d2"><h3>Networking and comms</h3><p>Industrial switches, gateways, PROFINET, EtherNet/IP and IO-Link gear, cables and connectors.</p></div>
      <div class="job reveal"><h3>Power and control</h3><p>Power supplies, contactors, overloads, circuit breakers, relays and terminals.</p></div>
      <div class="job reveal d1"><h3>Vision and identification</h3><p>Inspection cameras, barcode and code readers, lighting and mounting.</p></div>
      <div class="job reveal d2"><h3>Spares and full kits</h3><p>Critical spares for your line, or every part for a new panel or machine, supplied together.</p></div>
    </div>
  </div>
</section>
<section class="tinted">
  <div class="wrap split2">
    <div>
      <span class="kicker reveal">Obsolete and hard to find</span>
      <h2 class="h2 reveal d1">Discontinued doesn&rsquo;t mean <span class="g">unavailable.</span></h2>
      <p class="reveal d2">Old Siemens S5 and S7-300/400 hardware, Allen-Bradley PLC-5 and SLC 500, legacy drives and HMIs: plenty of lines still run on them, and when one fails you need a replacement now. We track down obsolete parts and tell you plainly what you&rsquo;re getting (new, surplus or refurbished) before you order.</p>
      <p class="reveal d2">Where a part is getting hard to find, we&rsquo;ll also give you a modern replacement option and what it would take to swap over, so you&rsquo;re not stuck next time.</p>
    </div>
    <div>
      <span class="kicker reveal">Pre-programming, if you want it</span>
      <h2 class="h2 reveal d1">Close to <span class="g">plug and play.</span></h2>
      <p class="reveal d2">Because we program these systems every day, we can set the part up for your application before it ships. It arrives ready to fit instead of needing someone on site with a laptop.</p>
      <ul class="ticks reveal d2">
        <li><svg><use href="#i-check"/></svg>PLC programs loaded and firmware matched to your system</li>
        <li><svg><use href="#i-check"/></svg>HMI projects loaded and checked</li>
        <li><svg><use href="#i-check"/></svg>Drive parameters set for your motor and application</li>
        <li><svg><use href="#i-check"/></svg>IP addresses and network settings configured</li>
        <li><svg><use href="#i-check"/></svg>Install and commissioning on site available too</li>
      </ul>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">How it works</span>
        <h2 class="h2 reveal d1">From part number <span class="g">to delivered.</span></h2>
      </div>
      <p class="lead reveal d2">No account to set up and no minimum order.</p>
    </div>
    <div class="how four">
      <div class="how-card reveal"><h3>Tell us what you need</h3><p>Send the part number, a photo of the label, or just tell us what it does and what it&rsquo;s connected to.</p></div>
      <div class="how-card reveal d1"><h3>Get a quote, fast</h3><p>Price, availability and lead time, and the condition for obsolete parts, so you can decide straight away.</p></div>
      <div class="how-card reveal d2"><h3>Pre-programmed, if you want</h3><p>We can load and configure it for your application before it leaves us.</p></div>
      <div class="how-card last reveal d3"><h3>Delivered to you</h3><p>Sent to your site, ready to fit. We can install and commission it too if you need a hand.</p></div>
    </div>
  </div>
</section>
<section class="tinted">
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">Brands</span>
        <h2 class="h2 reveal d1">The brands on <span class="g">your line.</span></h2>
      </div>
      <p class="lead reveal d2">Siemens, Allen-Bradley and Rockwell, Schneider Electric, Omron, ABB, Danfoss, Nidec Control Techniques, Beckhoff, B&amp;R, Festo, SICK, ifm, Pepperl+Fuchs, Pilz and plenty more. If it&rsquo;s not listed, ask.</p>
    </div>
    <p class="fine reveal">ProAct Automation is an independent supplier and is not an authorised distributor for every brand listed. Brand names and logos are trademarks of their respective owners.</p>
  </div>
</section>
<section id="parts-faq">
  <div class="wrap faq-grid">
    <div class="faq-side">
      <span class="kicker reveal">Parts questions</span>
      <h2 class="h2 reveal d1">Good to <span class="g">know.</span></h2>
      <p class="lead reveal d2">Got a part number in front of you? Call and read it out.</p>
      <a class="btn btn-ghost reveal d3" href="tel:+61481583220"><svg><use href="#i-phone"/></svg>0481 583 220</a>
    </div>
    <div class="reveal">
      <details open><summary>Can you get obsolete parts?</summary><p>Usually, yes. We search for new old stock, surplus and refurbished parts, and we&rsquo;ll tell you exactly which one you&rsquo;re getting before you order. If it can&rsquo;t be found, or shouldn&rsquo;t be relied on, we&rsquo;ll give you an upgrade option instead.</p></details>
      <details><summary>How quickly can you quote?</summary><p>Quickly. Send the part number or a photo of the label and we&rsquo;ll come back with price, availability and lead time as fast as we can, so a stopped line isn&rsquo;t left waiting on a quote.</p></details>
      <details><summary>Do I have to use you for the install?</summary><p>No. Supply only is fine. If you&rsquo;d like it pre-programmed, installed or commissioned, we can do that too.</p></details>
      <details><summary>What do you need from me to quote?</summary><p>The part number is best. A photo of the label, the machine it&rsquo;s on, or a description of what it does is usually enough to work it out.</p></details>
    </div>
  </div>
</section>
<section class="cta-band">
  <div class="wrap cta-inner">
    <div>
      <h2 class="reveal">Need a part? Send us the part number.</h2>
      <p class="reveal d1">Request a quote online, call, or email the part number or a photo of the label.</p>
    </div>
    <div class="actions reveal d2"><a href="/contact/parts/" class="btn btn-white">Request a parts quote <span class="arr">&rarr;</span></a><a href="tel:+61481583220" class="btn btn-ghost"><svg><use href="#i-phone"/></svg>0481 583 220</a><a href="''' + MAIL_PARTS + '''" class="btn btn-ghost"><svg><use href="#i-mail"/></svg>Email us</a></div>
  </div>
</section>
'''
page('/parts/', 'Automation Parts Supply | PLC, HMI, Drives &amp; Obsolete Parts | ProAct Automation',
     'Any automation part quoted fast at competitive prices: PLCs, HMIs, drives, sensors, safety and networking, current or obsolete. Optional pre-programming for your application. Gold Coast, Brisbane, SEQ and Northern NSW.',
     parts_page, crumb='Parts',
     schema_extra=[{"@type": "Service", "@id": SITE + "/parts/#service", "name": "Automation parts supply", "url": SITE + "/parts/",
                    "description": "Supply of current and obsolete automation parts (PLCs, HMIs, drives, I/O, sensors, safety and networking), with optional pre-programming for the customer's application.",
                    "provider": {"@id": SITE + "/#business"}, "areaServed": ["Gold Coast", "Brisbane", "South East Queensland", "Northern NSW"]}])

# ---------------------------------------------------------------- ABOUT
about = phero('About', 'One contractor for', 'both sides of the job.',
              'Licensed industrial electrical and automation from one company, from the first look to handover.', 'About')
about += part('founder') + part('why') + '''<section class="tinted">
  <div class="wrap">
    <div class="facts">
      <div class="fact reveal"><h3>Where we work</h3><p>Based on the Northern Gold Coast. Working across the Gold Coast, Brisbane, Logan, Ipswich, the rest of South East Queensland and Northern NSW.</p></div>
      <div class="fact reveal d1"><h3>Licensed and insured</h3><p>QLD Electrical Contractor Licence 1513222. $10 million public and products liability insurance. <a class="textlink" href="/safety-compliance/">Safety &amp; compliance &rarr;</a></p></div>
      <div class="fact reveal d2"><h3>Hours</h3><p>Monday to Friday, 6am to 4pm. After-hours breakdown callouts available (rates apply).</p></div>
    </div>
  </div>
</section>
''' + part('statement')
page('/about/', 'About ProAct Automation | Jackson Price | Northern Gold Coast',
     'ProAct Automation gives plants one accountable contractor for licensed industrial electrical and PLC, SCADA and drives programming. Based on the Northern Gold Coast.',
     about, crumb='About')

# ---------------------------------------------------------------- FAQ
faq_html = part('faq')
qa = re.findall(r'<summary>(.*?)</summary>\s*<p>(.*?)</p>', faq_html, re.S)
def plain(x):
    x = re.sub(r'<[^>]+>', '', x)
    return x.replace('&rsquo;', "'").replace('&amp;', '&').replace('&ldquo;', '"').replace('&rdquo;', '"').strip()
faq_schema = {"@type": "FAQPage", "@id": SITE + "/faq/#faq", "mainEntity": [
    {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in qa]}
faq_page = phero('FAQ', 'Questions plants', 'ask us.', 'Straight answers on what we do, where we work and how to get a job started.', 'FAQ')
faq_page += faq_html.replace('<section id="faq">', '<section id="faq-list">') + CTA
page('/faq/', 'FAQ | ProAct Automation | Industrial Electrical &amp; Automation',
     'Answers on electrical and PLC work from one contractor, platforms, PLC upgrades, service area, breakdown callouts, quotes and licensing.',
     faq_page, crumb='FAQ', schema_extra=[faq_schema])


# ---------------------------------------------------------------- PLATFORMS
_cats = [('PLCs and controllers', ['Siemens S7-1200, S7-1500, S7-300/400 and S5 (TIA Portal, Step 7)', 'Allen-Bradley ControlLogix, CompactLogix, PLC-5, SLC 500 and MicroLogix (Studio 5000, RSLogix)', 'Schneider Electric Modicon (EcoStruxure Control Expert, Machine Expert)', 'Beckhoff (TwinCAT)', 'B&amp;R (Automation Studio)', 'Omron']),
         ('SCADA and HMI', ['Ignition by Inductive Automation (integrator certification in progress)', 'FactoryTalk View SE and ME', 'Citect SCADA (AVEVA Plant SCADA)', 'Siemens WinCC and Comfort/Unified panels', 'PanelView Plus']),
         ('Drives and motion', ['Danfoss VLT', 'Nidec Control Techniques', 'Allen-Bradley PowerFlex', 'Siemens SINAMICS', 'ABB', 'B&amp;R ACOPOS servo']),
         ('Safety, sensors and networks', ['Pilz, Siemens F-series and GuardLogix safety', 'SICK, ifm, Pepperl+Fuchs and Omron sensing', 'PROFINET, EtherNet/IP, Modbus TCP', 'AS-Interface and IO-Link']),
         ('Line equipment', ['Krones', 'Kosme', 'Tetra Pak', 'Alfa Laval', 'Sidel'])]
_cat_html = ''.join('<div class="pcat reveal"><h3>%s</h3><ul class="ticks">%s</ul></div>' % (h, ''.join('<li><svg><use href="#i-check"/></svg>%s</li>' % x for x in items)) for h, items in _cats)
platforms_body = phero('Platforms', 'Multi-vendor,', 'by design.',
    'We work with the platform you&rsquo;ve already got. No push to rip and replace, and no lock-in to one brand.', 'Platforms')
platforms_body += part('platforms').replace('<section id="platforms">', '<section id="platform-logos">').replace('Multi-vendor by design. We work with the platform you&rsquo;ve already got, no push to rip and replace.', 'PLCs, SCADA, drives, safety, sensing and the line equipment they control.') + \
    '<section class="tinted"><div class="wrap"><div class="head"><div><span class="kicker reveal">In detail</span><h2 class="h2 reveal d1">What we program, <span class="g">install and support.</span></h2></div><p class="lead reveal d2">Not on the list? Ask. If it can be specified, it can be engineered.</p></div><div class="pcats">' + _cat_html + '</div></div></section>' + CTA
page('/platforms/', 'Platforms | Siemens, Allen-Bradley, Schneider, Ignition &amp; More | ProAct Automation',
     'PLC, SCADA, HMI, drives and safety platforms we program and support: Siemens, Allen-Bradley/Rockwell, Schneider, Beckhoff, B&amp;R, Ignition, Citect, Danfoss and more. Gold Coast, Brisbane, SEQ.',
     platforms_body, crumb='Platforms')

# ---------------------------------------------------------------- CONTACT
# ---------------------------------------------------------------- ENQUIRY PAGES
# Per-service request forms (n8n 'ProAct - Website - Enquiry Forms'): each submission becomes a ServiceM8 quote job with photos attached.
N8N_FORM = 'https://n8n.proactautomation.com.au/form/'
FORMS = {'parts': N8N_FORM + 'proact-parts-quote', 'project': N8N_FORM + 'proact-project-enquiry',
         'support': N8N_FORM + 'proact-breakdown-support', 'electrical': N8N_FORM + 'proact-electrical-work'}
ENQ = [
    ('parts', 'Parts quote', 'Get a parts quote,', 'fast.',
     'Send the part number or a photo of the label and we&rsquo;ll come back with price, availability and lead time. Need it pre-programmed for your application? Tell us that too.',
     ['The part number, or a clear photo of the label or nameplate', 'How many, and how urgently you need it', 'The machine or system it goes into', 'Whether you want it pre-programmed for your application (program, parameters, network settings)', 'Where it needs to be delivered'],
     'Send parts request', 'Parts quote request',
     'Any automation part, current or obsolete. Supply only is fine.'),
    ('project', 'Project enquiry', 'Tell us about', 'your project.',
     'New line, machine install, modification, control system upgrade, SCADA or commissioning. Give us the outline and whatever drawings or photos you have, and we&rsquo;ll come back to scope it properly.',
     ['What you&rsquo;re trying to achieve, and rough timing', 'The line, machine or system involved', 'Photos, drawings, layouts or existing code if you have them', 'Any platform preferences (Siemens, Rockwell, Ignition and so on)', 'Shutdown windows or deadlines we need to work around'],
     'Send project enquiry', 'Project enquiry',
     'New installs, modifications, upgrades, SCADA, vision and commissioning.'),
    ('support', 'Breakdowns and support', 'Breakdown or a fault that', 'keeps coming back?',
     'Send us the details and photos and we&rsquo;ll get on it, with visits planned around production. If a line has stopped right now, call 0481 583 220.',
     ['The machine and what it&rsquo;s doing, or not doing', 'Fault codes, HMI alarms or a photo of the screen', 'When it happens and how often', 'Any recent changes to the machine, the program or the product', 'Site address and access details'],
     'Send fault details', 'Fault or support request',
     'Breakdowns, intermittent faults and ongoing support. After-hours callouts available (rates apply).'),
    ('electrical', 'Electrical work', 'Book in', 'electrical work.',
     'Switchboards, MCCs, VSD installs, machine and line wiring, plant modifications and testing. Send the scope and some photos and we&rsquo;ll quote it.',
     ['What needs doing, and where on site', 'Photos of the board, panel or area', 'Drawings or single-line diagrams if you have them', 'Timing and any shutdown windows', 'Site address and access details'],
     'Send electrical request', 'Electrical work request',
     'Licensed industrial electrical, QLD Electrical Contractor Licence 1513222.'),
]
ENQ_URL = {k: '/contact/%s/' % k for k, *_ in ENQ}


FORM_ENDPOINT = 'https://n8n.proactautomation.com.au/webhook/proact-website-enquiry'
ENQ_TYPE = {'parts': 'Parts quote', 'project': 'Project enquiry', 'support': 'Breakdown / support', 'electrical': 'Electrical work'}


def _f(name, label, kind='text', req=False, ph='', opts=None, full=False, auto=''):
    r = ' required' if req else ''
    star = ' <i aria-hidden="true">*</i>' if req else ''
    cls = 'ff full' if full or kind in ('textarea', 'radio') else 'ff'
    a = ' autocomplete="%s"' % auto if auto else ''
    p = ' placeholder="%s"' % ph if ph else ''
    if kind == 'textarea':
        ctl = '<textarea id="f-%s" name="%s" rows="4"%s%s></textarea>' % (name, name, p, r)
    elif kind == 'select':
        ctl = '<select id="f-%s" name="%s"%s><option value="" selected disabled>Choose one</option>%s</select>' % (name, name, r, ''.join('<option>%s</option>' % o for o in opts))
    elif kind == 'radio':
        return '<fieldset class="%s"><legend>%s%s</legend><div class="chips">%s</div></fieldset>' % (cls, label, star, ''.join(
            '<label class="chip"><input type="radio" name="%s" value="%s"%s><span>%s</span></label>' % (name, o, r if i == 0 else '', o) for i, o in enumerate(opts)))
    else:
        ctl = '<input id="f-%s" name="%s" type="%s"%s%s%s>' % (name, name, kind, p, a, r)
    return '<div class="%s"><label for="f-%s">%s%s</label>%s</div>' % (cls, name, label, star, ctl)


CONTACT_FIELDS = (_f('name', 'Your name', req=True, auto='name') + _f('company', 'Company', req=True, auto='organization') +
                  _f('email', 'Email', 'email', True, auto='email') + _f('phone', 'Phone', 'tel', True, '0400 000 000', auto='tel') +
                  _f('site', 'Site address or suburb', req=True, full=True, auto='street-address'))
TYPE_FIELDS = {
    'parts': _f('parts', 'Part number(s) and quantity', 'textarea', True, 'One per line, e.g. 6ES7 315-2AG10-0AB0 x 1') +
             _f('brand', 'Brand', ph='e.g. Siemens, Allen-Bradley') +
             _f('urgency', 'How urgently do you need it?', 'select', True, opts=['Urgent, line is down', 'This week', 'No rush, pricing only']) +
             _f('preprogram', 'Pre-programmed for your application?', 'radio', opts=['Yes', 'No', 'Not sure']) +
             _f('notes', 'Anything else we should know?', 'textarea', ph='Machine it goes in, delivery details and so on'),
    'project': _f('project_type', 'Type of project', 'select', True, opts=['New line or machine install', 'Modification or line extension', 'Control system upgrade', 'SCADA or plant data', 'Vision or inspection', 'Commissioning', 'Control panel build', 'Machine safety', 'Electrical drawings', 'Something else']) +
               _f('platform', 'Platforms or equipment', ph='e.g. S7-1500, Ignition, Krones filler') +
               _f('details', 'What are you trying to achieve?', 'textarea', True) +
               _f('timing', 'Timing or shutdown windows', full=True),
    'electrical': _f('details', 'What needs doing?', 'textarea', True, 'Switchboard, MCC, VSD, machine wiring, modifications...') +
                  _f('timing', 'Timing or shutdown windows', full=True),
    'support': _f('urgency', 'How urgent is it?', 'radio', True, opts=['Line is down now', 'Fault keeps coming back', 'Planned support']) +
               _f('machine', 'Machine or equipment', req=True, full=True) +
               _f('details', 'What is happening?', 'textarea', True, 'Fault codes, HMI alarms, what it is or isn&rsquo;t doing') +
               _f('timing', 'When does it happen, and how often?', full=True),
}
FILE_LABEL = {'parts': 'Photos of the label or nameplate', 'project': 'Photos, drawings or files', 'electrical': 'Photos of the board, panel or area', 'support': 'Photos of the screen, fault or machine'}


def enquiry_form(k, btn):
    return '''<form class="enq-form" action="{ep}" method="post" enctype="multipart/form-data" novalidate data-thanks="/contact/thanks/">
        <input type="hidden" name="enquiry_type" value="{t}">
        <div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="fgrid">{cf}{tf}
          <div class="ff full"><span class="flabel">{fl}</span>
            <label class="drop" for="f-file-{k}"><input id="f-file-{k}" type="file" name="file" multiple accept="image/*,.pdf,.zip,.dwg,.dxf,.xlsx,.xls,.docx,.doc,.csv,.txt">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M17 8l-5-5-5 5M12 3v12"/></svg>
              <b>Add photos or files</b><span class="drop-sub">Tap to choose, or drag them here. Up to 10 files, 15MB total.</span><span class="drop-list" aria-live="polite"></span></label>
          </div>
        </div>
        <button class="btn btn-lg enq-submit" type="submit">{btn} <span class="arr">&rarr;</span></button>
        <p class="form-msg" role="alert" aria-live="assertive"></p>
        <p class="fine">Goes straight into our job system. We&rsquo;ll only use your details to reply to this request.</p>
      </form>'''.format(ep=FORM_ENDPOINT, t=ENQ_TYPE[k], k=k, cf=CONTACT_FIELDS, tf=TYPE_FIELDS[k], fl=FILE_LABEL[k], btn=btn)


def enquiry_page(k, kicker, h1, g, lead, items, btn, subj, scope):
    addr = 'parts@proactautomation.com.au' if k == 'parts' else 'info@proactautomation.com.au'
    mail = 'mailto:' + addr + '?subject=' + subj.replace(' ', '%20')
    li = ''.join('<li><svg><use href="#i-check"/></svg>%s</li>' % x for x in items)
    return '''<section class="dark contact contact-top enq-sec" id="contact">
  <div class="wrap enq-grid">
    <div class="enq-side">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/contact/">Contact</a><span>/</span><span aria-current="page">{kicker}</span></nav>
      <span class="kicker reveal">{kicker}</span>
      <h1 class="reveal d1">{h1} <span class="g">{g}</span></h1>
      <p class="lead reveal d2">{lead}</p>
      <div class="enq-tips reveal d2"><b>What helps us quote fast</b><ul class="checklist">{li}</ul></div>
      <p class="enq-or reveal">Prefer to call or email?</p>
      <div class="reach reach-sm reveal">
        <a href="tel:+61481583220"><span class="ri"><svg><use href="#i-phone"/></svg></span><span><small>Call</small><b>0481 583 220</b></span></a>
        <a href="{mail}"><span class="ri"><svg><use href="#i-mail"/></svg></span><span><small>Email</small><b>{addr}</b></span></a>
      </div>
      <p class="hours reveal">{scope} Mon to Fri, 6am to 4pm.</p>
    </div>
    <div class="quote-card form-card reveal d1">
      <h2>{btn_title}</h2>
      {form}
    </div>
  </div>
</section>
'''.format(kicker=kicker, h1=h1, g=g, lead=lead, mail=mail, addr=addr, scope=scope, li=li, btn_title=kicker, form=enquiry_form(k, btn))


for k, kicker, h1, g, lead, items, btn, subj, scope in ENQ:
    page(ENQ_URL[k], '%s | ProAct Automation | 0481 583 220' % kicker,
         '%s Gold Coast, Brisbane, SEQ and Northern NSW. Call 0481 583 220.' % re.sub(r'&[a-z]+;', "'", lead.split('. ')[0] + '.'),
         enquiry_page(k, kicker, h1, g, lead, items, btn, subj, scope), crumb=kicker, scripts=('/forms.js',))

contact = part('contact').replace('<section class="dark contact" id="contact">', '<section class="dark contact contact-top" id="contact">')
contact = contact.replace('<span class="kicker reveal">Request a quote</span>', '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span aria-current="page">Contact</span></nav>\n      <span class="kicker reveal">Request a quote</span>')
contact = contact.replace('<h2 class="reveal d1">Tell us what you need. <span class="g">We&rsquo;ll take it from there.</span></h2>', '<h1 class="reveal d1">Tell us what you need. <span class="g">We&rsquo;ll take it from there.</span></h1>')
page('/contact/', 'Contact &amp; Quotes | ProAct Automation | 0481 583 220',
     'Request a quote or call 0481 583 220. Industrial electrical and automation across the Gold Coast, Brisbane, SEQ and Northern NSW. Mon to Fri 6am to 4pm.',
     contact + part('how') + part('statement'),
     crumb='Contact')

thanks = '''<section class="dark contact contact-top" id="contact">
  <div class="wrap">
    <span class="kicker reveal">Request received</span>
    <h1 class="reveal d1">Thanks, it&rsquo;s <span class="g">with us.</span></h1>
    <p class="lead reveal d2">Your request and any photos have come straight through to our job system. We&rsquo;ll be in touch soon, usually the same business day.</p>
    <p class="lead reveal d2">If a line is down right now, don&rsquo;t wait for us to call. Ring <a href="tel:+61481583220"><b>0481 583 220</b></a>.</p>
    <div class="enq-primary reveal d3"><a class="btn btn-lg" href="/">Back to home <span class="arr">&rarr;</span></a></div>
  </div>
</section>
'''
page('/contact/thanks/', 'Thanks | ProAct Automation', 'Your request has been received by ProAct Automation.', thanks, noindex=True)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'landings.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trust.py')).read())
print('built')
