# Service and area landing pages. Run from build.py via exec(), so page(), SITE, CTA etc. are in scope.
# Each page has its own copy: never clone one page and swap the suburb (thin/doorway pages get buried).

SEQ = ["Gold Coast", "Brisbane", "Logan", "Ipswich", "South East Queensland"]


def _ticks(items):
    return ''.join('<li><svg><use href="#i-check"/></svg>%s</li>' % x for x in items)


def landing(L):
    jobs = ''.join('<div class="job reveal%s"><h3>%s</h3><p>%s</p></div>' % ((' d1', ' d2', '')[i % 3 - 1] if i % 3 else '', h, p)
                   for i, (h, p) in enumerate(L['jobs']))
    faqs = ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', q, a)
                   for i, (q, a) in enumerate(L['faqs']))
    related = ''.join('<a class="enq-card" href="%s"><b>%s</b><span>%s</span><em>&rarr;</em></a>' % r for r in L['related'])
    meta = ''.join('<span><svg><use href="#i-check"/></svg>%s</span>' % m for m in L['meta'])
    lt, rt = L['split']
    body = '''<section class="phero dark">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="{parent_url}">{parent}</a><span>/</span><span aria-current="page">{crumb}</span></nav>
    <span class="kicker reveal">{kicker}</span>
    <h1 class="reveal d1">{h1} <span class="g">{g}</span></h1>
    <p class="lead reveal d2">{lead}</p>
    <div class="actions reveal d3"><a href="{cta_url}" class="btn">{cta} <span class="arr">&rarr;</span></a><a href="tel:+61481583220" class="btn btn-ghost"><svg><use href="#i-phone"/></svg>0481 583 220</a></div>
    <div class="hero-meta reveal d3">{meta}</div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">{jobs_kicker}</span>
        <h2 class="h2 reveal d1">{jobs_h2} <span class="g">{jobs_g}</span></h2>
      </div>
      <p class="lead reveal d2">{jobs_lead}</p>
    </div>
    <div class="jobs">{jobs}</div>
  </div>
</section>
<section class="tinted">
  <div class="wrap split2">
    <div>
      <span class="kicker reveal">{lk}</span>
      <h2 class="h2 reveal d1">{lh} <span class="g">{lg}</span></h2>
      {lp}
    </div>
    <div>
      <span class="kicker reveal">{rk}</span>
      <h2 class="h2 reveal d1">{rh} <span class="g">{rg}</span></h2>
      {rp}
      <ul class="ticks reveal d2">{rticks}</ul>
    </div>
  </div>
</section>
<section>
  <div class="wrap faq-grid">
    <div class="faq-side">
      <span class="kicker reveal">Questions</span>
      <h2 class="h2 reveal d1">Good to <span class="g">know.</span></h2>
      <p class="lead reveal d2">Something else you want to ask? Call and we&rsquo;ll give you a straight answer.</p>
      <a class="btn btn-ghost reveal d3" href="tel:+61481583220"><svg><use href="#i-phone"/></svg>0481 583 220</a>
    </div>
    <div class="reveal">{faqs}</div>
  </div>
</section>
<section class="tinted">
  <div class="wrap">
    <div class="head"><div><span class="kicker reveal">Related</span><h2 class="h2 reveal d1">Often <span class="g">done together.</span></h2></div></div>
    <div class="enq-list three reveal">{related}</div>
  </div>
</section>
<section class="cta-band">
  <div class="wrap cta-inner">
    <div>
      <h2 class="reveal">{band_h}</h2>
      <p class="reveal d1">{band_p}</p>
    </div>
    <div class="actions reveal d2"><a href="{cta_url}" class="btn btn-white">{cta} <span class="arr">&rarr;</span></a><a href="tel:+61481583220" class="btn btn-ghost"><svg><use href="#i-phone"/></svg>0481 583 220</a></div>
  </div>
</section>
'''.format(jobs=jobs, faqs=faqs, related=related, meta=meta,
           lk=lt[0], lh=lt[1], lg=lt[2], lp=''.join('<p class="reveal d2">%s</p>' % p for p in lt[3]),
           rk=rt[0], rh=rt[1], rg=rt[2], rp=''.join('<p class="reveal d2">%s</p>' % p for p in rt[3]), rticks=_ticks(rt[4]),
           **{k: L[k] for k in ('parent', 'parent_url', 'crumb', 'kicker', 'h1', 'g', 'lead', 'cta', 'cta_url', 'jobs_kicker', 'jobs_h2', 'jobs_g', 'jobs_lead', 'band_h', 'band_p')})
    url = SITE + L['path']
    schema = [
        {"@type": "Service", "@id": url + "#service", "name": L['service'], "url": url, "description": plain(L['lead']),
         "provider": {"@id": SITE + "/#business"}, "areaServed": L.get('area', SEQ + ["Northern NSW"])},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in L['faqs']]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": plain(L['parent']), "item": SITE + L['parent_url']},
            {"@type": "ListItem", "position": 3, "name": plain(L['crumb']), "item": url}]},
    ]
    page(L['path'], L['title'], L['desc'], body, schema_extra=schema)


SVC = ('Services', '/services/')
AREAS = ('Areas we cover', '/areas/')

LANDINGS = [
# ------------------------------------------------------------ SWITCHBOARDS
dict(path='/services/switchboard-upgrades/', parent=SVC[0], parent_url=SVC[1], crumb='Switchboard &amp; MCC upgrades',
     title='Industrial Switchboard &amp; MCC Upgrades | Gold Coast &amp; Brisbane | ProAct Automation',
     desc='Industrial switchboard, distribution board and MCC upgrades for production plants across the Gold Coast, Brisbane and SEQ. Planned around shutdowns. Licensed QLD electrical contractor 1513222.',
     service='Industrial switchboard and MCC upgrades',
     kicker='Switchboard &amp; MCC upgrades', h1='Switchboard upgrades', g='planned around production.',
     lead='Old main switchboards, distribution boards and motor control centres replaced or upgraded for production plants. Surveyed, scoped and cut over in your shutdown window, with the controls side handled by the same contractor.',
     cta='Request an electrical quote', cta_url='/contact/electrical/',
     meta=['Licensed QLD electrical contractor 1513222', 'Cutovers planned around shutdowns', 'Electrical and controls from one contractor'],
     jobs_kicker='What we upgrade', jobs_h2='Boards that have', jobs_g='run out of room or time.',
     jobs_lead='Plants grow one machine at a time, and the switchboard is usually the last thing anyone thinks about until it&rsquo;s full, hot or unsafe.',
     jobs=[('Main switchboards', 'Replacement or upgrade of ageing main boards, with protection reviewed and capacity for what&rsquo;s coming next.'),
           ('Distribution boards', 'New and upgraded distribution boards for production areas, workshops and new lines.'),
           ('Motor control centres', 'MCC refurbishments, new starter buckets, and MCC replacement when the old one is past saving.'),
           ('VSD and soft starter retrofits', 'DOL starters replaced with VSDs or soft starters, installed and set up for the load.'),
           ('Capacity for new equipment', 'Extra circuits, submains and space for the next machine, before it arrives on site.'),
           ('Labelling and documentation', 'Boards labelled properly and drawings updated, so the next fault takes minutes, not hours.')],
     split=(('How the cutover works', 'Minimal downtime,', 'no surprises.',
             ['We survey the existing board, trace what it actually feeds and agree the scope and shutdown plan with you before anything is ordered.',
              'Where we can, new gear is pre-built and tested off site, so the time the plant is down is spent connecting, not building. Every circuit is tested and verified before the line restarts.']),
            ('Why it matters', 'The controls side', 'is covered too.',
             ['Many switchboard jobs touch the control system: interlocks, drive control signals, PLC inputs and HMI alarms. Because we program those too, nothing is left for another contractor to sort out after you restart.'],
             ['Site survey and load review', 'Pre-built and tested off site where possible', 'Testing and verification before restart', 'Drawings updated to as-built', 'PLC and drive connections checked on the same visit'])),
     faqs=[('Can you upgrade a switchboard without shutting the whole plant down?', 'Often, yes. We plan the work in stages or around existing shutdowns, pre-build what we can off site and keep critical loads running wherever it&rsquo;s safe to do so.'),
           ('Do you do residential or small commercial switchboards?', 'Our focus is industrial and production sites. For homes and small shops you&rsquo;ll get a better price from a residential electrician.'),
           ('Will you update the drawings?', 'Yes. Drawings are updated to as-built and the board is labelled before we hand it over.'),
           ('Are you licensed?', 'Yes. ProAct Automation holds QLD Electrical Contractor Licence 1513222 and carries $10M public liability insurance.')],
     related=[('/services/control-panels/', 'Control panel builds', 'New panels built and tested before they reach site'),
              ('/industrial-electrician-gold-coast/', 'Industrial electrician Gold Coast', 'Electrical work for plants on the Coast'),
              ('/contact/electrical/', 'Request an electrical quote', 'Send the scope and some photos')],
     band_h='Board full, hot or out of date?', band_p='Send us photos of the board and what you need it to do, and we&rsquo;ll come back with a plan and a quote.'),
# ------------------------------------------------------------ MACHINE SAFETY
dict(path='/services/machine-safety/', parent=SVC[0], parent_url=SVC[1], crumb='Machine safety systems',
     title='Machine Safety Systems | Safety PLCs, Interlocks &amp; Light Curtains | ProAct Automation',
     desc='Machine safety systems installed, programmed and tested: safety PLCs and relays, light curtains, guard interlocks and e-stop circuits. Gold Coast, Brisbane and SEQ production plants.',
     service='Machine safety systems: installation, programming and testing',
     kicker='Machine safety systems', h1='Safety systems that protect people', g='without stopping production.',
     lead='Safety PLCs, safety relays, light curtains, guard interlocks and e-stop circuits installed, programmed and tested on production machines. Done so the guarding does its job and operators stop finding ways around it.',
     cta='Discuss a safety project', cta_url='/contact/project/',
     meta=['Safety PLCs and safety relays', 'Wiring and programming by one contractor', 'Safety functions tested and documented'],
     jobs_kicker='What we work on', jobs_h2='From one e-stop', jobs_g='to a whole line.',
     jobs_lead='Most of this work comes from a new machine, a modification, or a safety audit that has turned up gaps.',
     jobs=[('Safety PLCs and controllers', 'Siemens F-CPUs, Allen-Bradley GuardLogix, Pilz and similar, wired and programmed.'),
           ('Safety relays', 'E-stop, guard door and two-hand control circuits built on safety relays, done properly.'),
           ('Light curtains and scanners', 'Muting for product flow, mounting at the right distance, and integration with the line control.'),
           ('Guard door interlocks', 'Coded and locking interlock switches, so a guard can&rsquo;t be defeated with a spare tongue.'),
           ('E-stop circuits across a line', 'E-stops zoned sensibly, so one stop doesn&rsquo;t take out the whole plant unless it should.'),
           ('Upgrades after an audit', 'Gaps from a safety audit or incident closed out and the changes documented.')],
     split=(('Done properly', 'Safety that works', 'with the line.',
             ['Safety that stops production for no reason gets bypassed. We set up muting, zoning and restart sequences so the machine is safe and still runs at rate.',
              'Because the same contractor does the wiring and the code, the safety circuit and the PLC logic are designed to work together instead of fighting each other.']),
            ('At handover', 'Tested, then', 'written down.',
             ['Every safety function is tested on the machine before handover, and you get the results along with updated drawings and a program backup.'],
             ['Each safety function tested on the machine', 'Results recorded and handed over', 'Safety program backed up and documented', 'Drawings updated to as-built', 'Operators shown how the system behaves'])),
     faqs=[('Do you do machine risk assessments?', 'We install, program and test machine safety systems. If you need a formal risk assessment or a safety function design signed off, we can work alongside your safety engineer or a specialist and build what they specify.'),
           ('Can you add safety to an old machine?', 'Usually, yes. Older machines can often be brought up to date with interlocks, light curtains or a safety relay or safety PLC, without replacing the machine.'),
           ('Which safety platforms do you work with?', 'Siemens F-series safety PLCs, Allen-Bradley GuardLogix and Compact GuardLogix, Pilz and other common safety relays and controllers.'),
           ('Will it slow the line down?', 'It shouldn&rsquo;t. Good muting, zoning and restart logic keep people safe without unnecessary stops.')],
     related=[('/services/control-panels/', 'Control panel builds', 'Safety circuits built into new panels'),
              ('/plc-programming-gold-coast/', 'PLC programming Gold Coast', 'Safety PLC code alongside the line program'),
              ('/contact/project/', 'Start a project enquiry', 'Tell us about the machine')],
     band_h='Machine needs better guarding?', band_p='Tell us about the machine and what&rsquo;s been found, and we&rsquo;ll come back with options.'),
# ------------------------------------------------------------ CONTROL PANELS
dict(path='/services/control-panels/', parent=SVC[0], parent_url=SVC[1], crumb='Control panel builds',
     title='Control Panel Builds | PLC &amp; Machine Control Panels | Gold Coast &amp; Brisbane | ProAct Automation',
     desc='PLC and machine control panels built, tested and programmed before they reach site. Stainless and washdown panels for food plants. Gold Coast, Brisbane and SEQ.',
     service='PLC and machine control panel builds',
     kicker='Control panel builds', h1='Control panels built, tested', g='and programmed before site.',
     lead='PLC, machine and process control panels built to suit your plant, then tested and loaded with the program before they leave us. It arrives ready to connect, not ready to start debugging.',
     cta='Request a panel quote', cta_url='/contact/project/',
     meta=['Built, tested and programmed off site', 'Stainless and washdown options', 'Installed and commissioned on site too'],
     jobs_kicker='Panels we build', jobs_h2='From a small machine panel', jobs_g='to a full line.',
     jobs_lead='Every panel comes with drawings and a program that match each other, because the same contractor does both.',
     jobs=[('PLC control panels', 'New PLC panels for machines, lines and process systems, any major platform.'),
           ('Machine control panels', 'Replacement panels for machines with tired, unsafe or undocumented controls.'),
           ('VSD and motor control panels', 'Drive panels and motor starters for conveyors, pumps, fans and mixers.'),
           ('Stainless and washdown panels', 'Stainless enclosures and hygienic cable entries for food and beverage areas.'),
           ('Remote I/O and junction boxes', 'Field panels to cut the cabling back to the main panel.'),
           ('Panel replacements and rebuilds', 'Old panels rebuilt to current standards, with the existing logic carried across.')],
     split=(('Before it leaves us', 'Tested on the bench,', 'not on your line.',
             ['Each panel is point-to-point checked, powered up and I/O tested before delivery. Where possible the program is loaded and run against the panel too, so site time is spent connecting field wiring, not hunting faults.']),
            ('What you get', 'A panel that comes', 'with its paperwork.',
             ['You get the drawings, the program and the panel, and they all match.'],
             ['Electrical CAD drawings and panel layout', 'Bill of materials with part numbers', 'PLC and HMI program backed up', 'Test records', 'Installation and commissioning on site available'])),
     faqs=[('Can you build to our drawings or our standard?', 'Yes. We can build to your drawings, your site standard and preferred brands, or draw it up for you in CAD from scratch.'),
           ('Do you supply the parts?', 'Yes. We supply every component for the panel, and we can also supply spares. See our parts supply page.'),
           ('Can you install and commission the panel too?', 'Yes. We install, wire and commission it on site, so one contractor is responsible from build to running.'),
           ('Do you build stainless panels for food areas?', 'Yes. Stainless enclosures with suitable IP ratings and hygienic glands are available for washdown areas.')],
     related=[('/parts/', 'Automation parts supply', 'Every component, current or obsolete'),
              ('/services/machine-safety/', 'Machine safety systems', 'Safety circuits built into the panel'),
              ('/services/switchboard-upgrades/', 'Switchboard &amp; MCC upgrades', 'Power to feed the new panel')],
     band_h='Need a new panel?', band_p='Send us your drawings, photos of the old panel, or just what the machine needs to do.'),
# ------------------------------------------------------------ CAD DRAWINGS
dict(path='/services/electrical-drawings/', parent=SVC[0], parent_url=SVC[1], crumb='Electrical CAD drawings',
     title='Electrical CAD Drawings &amp; Schematics | Control Panels &amp; As-Builts | ProAct Automation',
     desc='Electrical CAD drawings for industrial plants: control panel schematics, panel layouts, single-line diagrams and as-built drawings for machines with none. Gold Coast, Brisbane and SEQ.',
     service='Electrical CAD drawings and schematics',
     kicker='Electrical CAD drawings', h1='Drawings that match', g='what&rsquo;s actually in the panel.',
     lead='Electrical schematics, panel layouts, single-line diagrams and as-built drawings for industrial plants. Drawn by a licensed electrical contractor who also writes the PLC code, so the drawings, the wiring and the program all line up.',
     cta='Request a drawing quote', cta_url='/contact/project/',
     meta=['Schematics, layouts and single-lines', 'As-builts for machines with no drawings', 'Drawn by the people who wire and program it'],
     jobs_kicker='What we draw', jobs_h2='From one panel', jobs_g='to a whole line.',
     jobs_lead='Good drawings cut fault-finding time from hours to minutes. Missing or wrong ones are one of the most common problems we find on site.',
     jobs=[('Control panel schematics', 'Full schematics for new panels, with I/O lists that match the PLC program.'),
           ('Panel layouts', 'Enclosure and backplate layouts, ready to build from.'),
           ('Single-line diagrams', 'Switchboard and MCC single-lines for upgrades, compliance and records.'),
           ('As-built drawings', 'Existing machines and panels traced and drawn up, often for the first time.'),
           ('Drawing updates', 'Old drawings brought up to date after years of changes nobody recorded.'),
           ('I/O and cable schedules', 'I/O lists, cable schedules and terminal schedules for installs and commissioning.')],
     split=(('Machines with no drawings', 'Traced, then', 'drawn up properly.',
             ['Imported machines, old lines and panels that have been changed for years often have no usable drawings. We trace what&rsquo;s actually there, check it against the PLC program, and draw it up so your maintenance team can work on it with confidence.']),
            ('Part of the job', 'Drawings that stay', 'up to date.',
             ['On every panel build, upgrade or modification we do, the drawings are updated to as-built before we hand over.'],
             ['Schematics checked against the PLC I/O', 'Consistent tag and wire numbering', 'PDF plus editable CAD files', 'Updated to as-built at handover', 'Done alongside panel builds or on their own'])),
     faqs=[('Can you draw up a machine that has no drawings?', 'Yes. We trace the panel and field wiring, check it against the PLC program, and produce a full set of drawings.'),
           ('What format do we get?', 'PDF for everyday use, plus the editable CAD files so your drawings aren&rsquo;t locked to one contractor.'),
           ('Can you just do drawings, without other work?', 'Yes. Drawings can be a job on their own, or part of a panel build, upgrade or modification.'),
           ('Do you update drawings after you change something?', 'Always. Drawings are updated to as-built before we hand over any job.')],
     related=[('/services/control-panels/', 'Control panel builds', 'Drawn, built and tested'),
              ('/services/switchboard-upgrades/', 'Switchboard &amp; MCC upgrades', 'Single-lines updated as part of the job'),
              ('/contact/project/', 'Start a project enquiry', 'Send photos of the panel')],
     band_h='Machine with no drawings, or drawings nobody trusts?', band_p='Send us some photos of the panel and we&rsquo;ll quote drawing it up.'),
# ------------------------------------------------------------ PLC GOLD COAST
dict(path='/plc-programming-gold-coast/', parent=AREAS[0], parent_url=AREAS[1], crumb='PLC programming Gold Coast',
     title='PLC Programming Gold Coast | Siemens, Allen-Bradley &amp; HMI | ProAct Automation',
     desc='PLC and HMI programming on the Gold Coast: new machines, line changes, PLC upgrades and fault finding. Siemens, Allen-Bradley, Schneider, Beckhoff, B&amp;R. Based on the Northern Gold Coast.',
     service='PLC and HMI programming', area=['Gold Coast', 'Yatala', 'Coomera', 'Molendinar', 'Burleigh Heads', 'Tweed Heads'],
     kicker='PLC programming, Gold Coast', h1='PLC programming', g='on the Gold Coast.',
     lead='PLC and HMI programming for Gold Coast manufacturers, from Yatala and Coomera down to Molendinar, Burleigh and the Tweed. New machines, line changes, upgrades and the code nobody left on site understands.',
     cta='Start a project enquiry', cta_url='/contact/project/',
     meta=['Based on the Northern Gold Coast', 'Siemens, Allen-Bradley, Schneider, Beckhoff, B&amp;R', 'Licensed electrical too, so one contractor'],
     jobs_kicker='Typical Gold Coast work', jobs_h2='What we program', jobs_g='for local plants.',
     jobs_lead='The Gold Coast has a lot of food, beverage, packaging and building products manufacturing, and most of it runs on a PLC somebody has to look after.',
     jobs=[('New machines and lines', 'Code written, tested and commissioned on product, with an HMI operators can read at a glance.'),
           ('Changes to existing lines', 'New products, new formats and new equipment added to the code you already have.'),
           ('PLC upgrades', 'S5, S7-300/400, PLC-5 and SLC 500 moved to current hardware without losing how the line runs.'),
           ('HMI and SCADA screens', 'Screens rebuilt so alarms make sense and operators can fix the common stops themselves.'),
           ('Fault finding in the code', 'Intermittent stops traced through the code and the wiring, not one or the other.'),
           ('Imported and OEM machines', 'Imported machines integrated with your line and checked by a licensed electrical contractor.')],
     split=(('Why local matters', 'Close enough', 'to be there.',
             ['We&rsquo;re based on the Northern Gold Coast, so the Yatala, Stapylton and Coomera industrial areas are a short drive away. Site visits, commissioning and the follow-up visits that always come after a big change are easy to fit in.']),
            ('One contractor', 'The code and the wiring,', 'together.',
             ['Most PLC programmers aren&rsquo;t electricians, and most electricians don&rsquo;t write code. We do both, so there&rsquo;s no waiting for a second trade when a change needs both.'],
             ['Siemens TIA Portal and Step 7', 'Rockwell Studio 5000 and RSLogix', 'Schneider, Beckhoff TwinCAT and B&amp;R', 'Ignition, FactoryTalk View and Citect', 'Backups and comments in every program'])),
     faqs=[('Where on the Gold Coast do you work?', 'All of it, from Yatala, Stapylton and Coomera through Molendinar, Nerang, Burleigh and down to the Tweed. We&rsquo;re based on the Northern Gold Coast.'),
           ('Can you work on code another integrator wrote?', 'Yes. We read and document the existing program first, then make the changes, so you&rsquo;re not locked in to the original integrator.'),
           ('Do you do the electrical work as well?', 'Yes. ProAct Automation is a licensed QLD electrical contractor (1513222), so wiring, panels and code are done by one contractor.'),
           ('Can you come out for a breakdown?', 'Yes, during business hours, with after-hours callouts available (rates apply). If a line is down, call 0481 583 220.')],
     related=[('/industrial-electrician-gold-coast/', 'Industrial electrician Gold Coast', 'Licensed electrical for Gold Coast plants'),
              ('/plc-programming-brisbane/', 'PLC programming Brisbane', 'The same service north of the Logan'),
              ('/food-beverage/', 'Food &amp; beverage lines', 'Fillers, cappers, labellers and vision')],
     band_h='Got a PLC job on the Coast?', band_p='Tell us about the machine or line and we&rsquo;ll come back to scope it.'),
# ------------------------------------------------------------ PLC BRISBANE
dict(path='/plc-programming-brisbane/', parent=AREAS[0], parent_url=AREAS[1], crumb='PLC programming Brisbane',
     title='PLC Programming Brisbane | PLC, HMI &amp; SCADA | ProAct Automation',
     desc='PLC, HMI and SCADA programming for Brisbane, Logan and Ipswich manufacturers. New lines, PLC migrations, Ignition SCADA and fault finding. Licensed electrical contractor too.',
     service='PLC, HMI and SCADA programming', area=['Brisbane', 'Logan', 'Ipswich', 'Acacia Ridge', 'Rocklea', 'Eagle Farm', 'Carole Park', 'Crestmead'],
     kicker='PLC programming, Brisbane', h1='PLC and SCADA programming', g='for Brisbane plants.',
     lead='PLC, HMI and SCADA work for manufacturers across Brisbane, Logan and Ipswich, including the industrial areas at Acacia Ridge, Rocklea, Eagle Farm, Crestmead and Carole Park. New lines, migrations off obsolete hardware, and plant data people actually use.',
     cta='Start a project enquiry', cta_url='/contact/project/',
     meta=['Brisbane, Logan and Ipswich', 'PLC migrations and SCADA', 'Electrical and code from one contractor'],
     jobs_kicker='Typical Brisbane work', jobs_h2='Bigger plants,', jobs_g='bigger systems.',
     jobs_lead='Brisbane sites tend to have more lines, more history and more data to pull together, so a lot of the work is upgrades and SCADA.',
     jobs=[('PLC migrations', 'Plant-wide moves off S5, S7-300/400, PLC-5 and SLC 500, staged around production.'),
           ('SCADA and plant data', 'Ignition, FactoryTalk View and Citect, with downtime and OEE reporting.'),
           ('New lines and expansions', 'Control for new lines, written to match the standards already on site.'),
           ('Network and comms', 'PROFINET, EtherNet/IP and Modbus networks sorted out and documented.'),
           ('Code clean-up', 'Years of patches tidied up and commented, so your own team can follow it.'),
           ('Commissioning support', 'Extra hands for integrators and OEMs during commissioning and start-up.')],
     split=(('How we run upgrades', 'Staged, so the plant', 'keeps running.',
             ['Big migrations are broken into stages that fit your shutdowns. The old code is read and documented before anything changes, and every stage is tested before the next one starts.']),
            ('Why one contractor', 'No gaps', 'between trades.',
             ['When the code and the wiring are done by the same contractor, there&rsquo;s no waiting on a second trade and no finger pointing when something doesn&rsquo;t work first time.'],
             ['Existing code documented before changes', 'Cutovers planned around shutdowns', 'Ignition integrator certification in progress', 'Licensed QLD electrical contractor 1513222', 'Backups and as-built drawings at handover'])),
     faqs=[('Do you cover Brisbane from the Gold Coast?', 'Yes. Brisbane, Logan and Ipswich are all regular areas for us, and the Logan Motorway corridor is an easy run from our base on the Northern Gold Coast.'),
           ('Which SCADA platforms do you use?', 'Ignition, FactoryTalk View and Citect, plus HMIs from Siemens, Rockwell and others. Our Ignition integrator certification is in progress.'),
           ('Can you migrate a whole plant off old PLCs?', 'Yes. We plan it in stages around your shutdowns, so lines are moved one at a time without a long outage.'),
           ('Do you work with our maintenance team?', 'Yes. We often work alongside in-house electricians and engineers, and we leave the code commented and documented so they can support it.')],
     related=[('/plc-programming-gold-coast/', 'PLC programming Gold Coast', 'The same service on the Coast'),
              ('/industrial-electrician-brisbane/', 'Industrial electrician Brisbane', 'Licensed electrical for Brisbane plants'),
              ('/services/#plc-upgrades', 'Control system upgrades', 'How we move off obsolete hardware')],
     band_h='Got a PLC or SCADA job in Brisbane?', band_p='Tell us what you&rsquo;re working with and what you need it to do.'),
# ------------------------------------------------------------ ELECTRICIAN GOLD COAST
dict(path='/industrial-electrician-gold-coast/', parent=AREAS[0], parent_url=AREAS[1], crumb='Industrial electrician Gold Coast',
     title='Industrial Electrician Gold Coast | Factories &amp; Production Plants | ProAct Automation',
     desc='Licensed industrial electrician for Gold Coast factories and production plants: machine wiring, switchboards, VSDs, control panels and plant modifications. QLD electrical contractor 1513222.',
     service='Industrial electrical contracting', area=['Gold Coast', 'Yatala', 'Stapylton', 'Coomera', 'Molendinar', 'Nerang', 'Burleigh Heads'],
     kicker='Industrial electrician, Gold Coast', h1='Industrial electrical', g='for Gold Coast plants.',
     lead='Licensed industrial electrical work for factories and production plants on the Gold Coast. Machine and line wiring, switchboards, VSDs, control panels and plant modifications, by a contractor who also programs the machines.',
     cta='Request an electrical quote', cta_url='/contact/electrical/',
     meta=['QLD Electrical Contractor Licence 1513222', '$10M public liability', 'Also programs the PLCs'],
     jobs_kicker='What we do on site', jobs_h2='Electrical work', jobs_g='for production, not houses.',
     jobs_lead='We work in factories, food plants and processing sites, not homes, so the jobs below are the everyday ones.',
     jobs=[('Machine and line wiring', 'New machines wired in, lines extended and equipment relocated.'),
           ('Switchboards and MCCs', 'Board upgrades and MCC work, planned around your shutdowns.'),
           ('VSD and motor installs', 'Drives and motors installed, wired and set up for the load.'),
           ('Control panels', 'Panels built, installed and connected to the field.'),
           ('Field instrumentation', 'Sensors, instruments and cabling to the PLC, tested end to end.'),
           ('Plant modifications', 'Layout changes, new equipment and decommissioning of the old.')],
     split=(('What&rsquo;s different', 'An electrician who', 'reads the code.',
             ['A lot of electrical faults on a production line turn out to be control faults, and the other way round. Because we work on both, a new machine or a modification is wired and programmed by the same contractor, and faults get found at the cause.']),
            ('Credentials', 'Licensed', 'and insured.',
             ['Everything we do is backed by the paperwork plants and head contractors ask for.'],
             ['QLD Electrical Contractor Licence 1513222', '$10M public and products liability (Chubb)', 'SWMS for every job', 'Testing and certification on completion', 'After-hours callouts available (rates apply)'])),
     faqs=[('Do you do domestic electrical work?', 'No. We focus on industrial and production sites. For homes you&rsquo;ll get a better result from a residential electrician.'),
           ('Which parts of the Gold Coast do you cover?', 'All of it, including the Yatala, Stapylton, Coomera, Molendinar, Nerang and Burleigh industrial areas.'),
           ('Can you work around our production schedule?', 'Yes. We plan work around shutdowns, weekends and shift changes so production loses as little time as possible.'),
           ('Do you provide compliance paperwork?', 'Yes. Work is tested and certified on completion, and SWMS are provided before we start.')],
     related=[('/services/switchboard-upgrades/', 'Switchboard &amp; MCC upgrades', 'Boards that have run out of room'),
              ('/plc-programming-gold-coast/', 'PLC programming Gold Coast', 'The controls side, same contractor'),
              ('/contact/electrical/', 'Request an electrical quote', 'Send the scope and photos')],
     band_h='Need an industrial electrician on the Coast?', band_p='Send us the scope and a few photos and we&rsquo;ll quote it.'),
# ------------------------------------------------------------ ELECTRICIAN BRISBANE
dict(path='/industrial-electrician-brisbane/', parent=AREAS[0], parent_url=AREAS[1], crumb='Industrial electrician Brisbane',
     title='Industrial Electrician Brisbane | Factory &amp; Plant Electrical | ProAct Automation',
     desc='Industrial electrical contractor for Brisbane, Logan and Ipswich factories: machine installs, MCCs, VSDs, control panels and plant modifications, plus PLC programming. Licence 1513222.',
     service='Industrial electrical contracting', area=['Brisbane', 'Logan', 'Ipswich', 'Acacia Ridge', 'Rocklea', 'Eagle Farm', 'Crestmead', 'Carole Park'],
     kicker='Industrial electrician, Brisbane', h1='Industrial electrical', g='for Brisbane manufacturers.',
     lead='Licensed electrical contracting for factories and plants across Brisbane, Logan and Ipswich. Machine installs, MCCs, VSDs, control panels and plant modifications, with the PLC and HMI work handled in house.',
     cta='Request an electrical quote', cta_url='/contact/electrical/',
     meta=['Brisbane, Logan and Ipswich', 'Licensed QLD electrical contractor 1513222', 'PLC and HMI work in house'],
     jobs_kicker='What we do', jobs_h2='Plant electrical,', jobs_g='start to finish.',
     jobs_lead='Most Brisbane jobs are part of something bigger: a new line, an upgrade or a relocation. We cover the electrical and the controls so it&rsquo;s one contract.',
     jobs=[('New equipment installs', 'Machines and lines installed, wired and connected to the control system.'),
           ('MCC and switchboard work', 'Upgrades, extensions and replacements, staged around production.'),
           ('Drives and motors', 'VSD retrofits and replacements, set up and tuned for the load.'),
           ('Relocations and decommissioning', 'Equipment moved or removed safely, with the controls updated to suit.'),
           ('Panels and field wiring', 'New panels, remote I/O and field cabling, tested end to end.'),
           ('Contractor support', 'Licensed electrical for OEMs and integrators installing equipment on Brisbane sites.')],
     split=(('For OEMs and integrators', 'Need a licensed', 'electrical partner?',
             ['Interstate and overseas machine builders often need a local licensed contractor to connect and test their equipment. We can do the electrical install and test, and we understand the controls well enough to help commission it.']),
            ('Credentials', 'The paperwork', 'sites ask for.',
             ['Head contractors and plant engineering teams get what they need to approve us on site.'],
             ['QLD Electrical Contractor Licence 1513222', '$10M public and products liability (Chubb)', 'SWMS for every job', 'Testing and certification on completion', 'Drawings updated to as-built'])),
     faqs=[('Do you travel to Brisbane from the Gold Coast?', 'Yes, regularly. Brisbane, Logan and Ipswich are all part of our normal service area.'),
           ('Can you connect an imported machine?', 'Yes. We install, connect and test imported and OEM equipment as a licensed electrical contractor, and help with commissioning.'),
           ('Do you take on large projects?', 'Yes. New installs, line projects and upgrades are our main work, not just breakdowns.'),
           ('Do you do the PLC work as well?', 'Yes. PLC, HMI and SCADA programming is done in house, so you deal with one contractor.')],
     related=[('/plc-programming-brisbane/', 'PLC programming Brisbane', 'The controls side, same contractor'),
              ('/services/control-panels/', 'Control panel builds', 'Panels tested before they reach site'),
              ('/contact/electrical/', 'Request an electrical quote', 'Send the scope and photos')],
     band_h='Need industrial electrical in Brisbane?', band_p='Send the scope and some photos, and we&rsquo;ll come back with a quote.'),
# ------------------------------------------------------------ NORTHERN NSW
dict(path='/northern-nsw/', parent=AREAS[0], parent_url=AREAS[1], crumb='Northern NSW',
     title='Industrial Automation Northern NSW | PLC Programming Tweed, Ballina &amp; Lismore | ProAct Automation',
     desc='PLC, HMI and SCADA programming, commissioning and automation parts supply for manufacturers in the Tweed, Byron, Ballina and Lismore areas. Just over the border from our Gold Coast base.',
     service='Industrial automation and PLC programming', area=['Tweed Heads', 'Murwillumbah', 'Byron Bay', 'Ballina', 'Lismore', 'Casino', 'Northern Rivers, New South Wales'],
     kicker='Northern NSW', h1='Automation for Northern Rivers', g='manufacturers.',
     lead='PLC, HMI and SCADA programming, commissioning and automation parts supply for food, beverage and manufacturing sites across the Tweed, Byron, Ballina, Lismore and Casino. Just over the border from our Gold Coast base.',
     cta='Start a project enquiry', cta_url='/contact/project/',
     meta=['Tweed, Byron, Ballina, Lismore, Casino', 'PLC, HMI and SCADA', 'Parts supply delivered'],
     jobs_kicker='What we do in the Northern Rivers', jobs_h2='Big-city automation,', jobs_g='without the drive from Sydney.',
     jobs_lead='The Northern Rivers has dairies, breweries, food processors and manufacturers that would otherwise wait for a specialist from Brisbane or further.',
     jobs=[('PLC and HMI programming', 'New code, changes to existing lines and HMI screens operators can use.'),
           ('Control system upgrades', 'Obsolete PLCs and HMIs moved to current hardware, staged around production.'),
           ('SCADA and plant data', 'Downtime and production data from Ignition, FactoryTalk or Citect.'),
           ('Commissioning', 'New and imported machines commissioned and run up on product.'),
           ('Vision and inspection', 'Fill, cap, label and date code checks with reliable reject systems.'),
           ('Automation parts', 'Current and obsolete parts quoted fast and delivered, pre-programmed if you want.')],
     split=(('Why us', 'Close to', 'the border.',
             ['We&rsquo;re based on the Northern Gold Coast, so the Tweed is a short drive and the rest of the Northern Rivers is an easy day trip. That makes site visits and follow-ups practical instead of a big travel bill.']),
            ('Food and beverage', 'We know', 'these lines.',
             ['Most of our work is on food and beverage production: fillers, cappers, labellers, date coders, vision systems and the conveyors in between.'],
             ['Fillers, cappers and labellers', 'Date coding and vision inspection', 'Recipe and changeover handling', 'Hygienic and washdown areas', 'Siemens, Rockwell, Schneider, Beckhoff and B&amp;R'])),
     faqs=[('Do you travel into Northern NSW?', 'Yes. The Tweed, Byron, Ballina, Lismore and Casino areas are all within reach of our base on the Northern Gold Coast.'),
           ('Can you supply parts to NSW sites?', 'Yes. We quote and deliver automation parts anywhere in the region, and can pre-program them for your application.'),
           ('Which industries do you work with?', 'Mostly food and beverage, including dairy, brewing, bottling and food processing, plus general manufacturing.'),
           ('Can you help an OEM commission a machine?', 'Yes. We regularly support machine builders and integrators with commissioning and start-up.')],
     related=[('/plc-programming-gold-coast/', 'PLC programming Gold Coast', 'Our home patch'),
              ('/food-beverage/', 'Food &amp; beverage lines', 'See the line demo'),
              ('/parts/', 'Automation parts supply', 'Any part, current or obsolete')],
     band_h='Automation job in the Northern Rivers?', band_p='Tell us about the line or machine, and we&rsquo;ll come back to scope it.'),
]

for L in LANDINGS:
    landing(L)

# ------------------------------------------------------------ AREAS HUB
_area_cards = [('/plc-programming-gold-coast/', 'PLC programming Gold Coast', 'Yatala, Coomera, Molendinar, Burleigh and the Tweed'),
               ('/industrial-electrician-gold-coast/', 'Industrial electrician Gold Coast', 'Licensed electrical for Gold Coast plants'),
               ('/plc-programming-brisbane/', 'PLC programming Brisbane', 'Brisbane, Logan and Ipswich'),
               ('/industrial-electrician-brisbane/', 'Industrial electrician Brisbane', 'Factory and plant electrical'),
               ('/northern-nsw/', 'Northern NSW', 'Tweed, Byron, Ballina, Lismore and Casino')]
areas_body = phero('Areas we cover', 'Gold Coast, Brisbane', 'and Northern NSW.',
                   'Based on the Northern Gold Coast, we work across South East Queensland and the Northern Rivers. Pick your area to see what we do there.', 'Areas we cover')
areas_body += '''<section>
  <div class="wrap">
    <div class="enq-list reveal">%s</div>
  </div>
</section>
''' % ''.join('<a class="enq-card" href="%s"><b>%s</b><span>%s</span><em>&rarr;</em></a>' % c for c in _area_cards) + CTA
page('/areas/', 'Areas We Cover | Gold Coast, Brisbane &amp; Northern NSW | ProAct Automation',
     'Industrial electrical and automation across the Gold Coast, Brisbane, Logan, Ipswich and Northern NSW, from our base on the Northern Gold Coast.',
     areas_body, crumb='Areas we cover')

LANDING_PATHS = [L['path'] for L in LANDINGS] + ['/areas/']
