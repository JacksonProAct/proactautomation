# Safety & compliance (trust) page. Run from build.py via exec(), so page(), phero(), SITE, CTA etc. are in scope.
# Only state what ProAct can back up. No PI insurance claim (not held yet), no NSW electrical licensing claim,
# no risk assessment / design sign-off claims, no client names. Update this page when those change.

CAP_PDF = '/ProAct-Automation-Capability-Statement.pdf'

_creds = [
    ('Legal entity', 'ProAct Automation Pty Ltd ATF ProAct Trust'),
    ('ABN', '<a class="textlink" href="https://abr.business.gov.au/ABN/View?abn=79967749932" rel="noopener">79 967 749 932</a>'),
    ('ACN', '696 964 511'),
    ('Electrical contractor licence', 'Queensland 1513222 &middot; <a class="textlink" href="https://www.electricalsafety.qld.gov.au/electrical-license-search" rel="noopener">check it on the Queensland licence search</a>'),
    ('Public and products liability', '$10 million, insured with Chubb. Certificate of currency on request.'),
    ('Based', 'Northern Gold Coast, Queensland'),
]
_cred_rows = ''.join('<div class="cred"><dt>%s</dt><dd>%s</dd></div>' % c for c in _creds)

trust_body = phero('Safety &amp; compliance', 'Safety comes first,', 'on every job.',
                   'No shutdown deadline or breakdown is worth someone getting hurt. Here&rsquo;s how we keep your people and ours safe, plus the licence, insurance and company details your safety and procurement teams ask for.',
                   'Safety &amp; compliance')
trust_body += '''<section class="safety-first">
  <div class="wrap">
    <div class="sf-panel reveal">
      <span class="kicker">Our commitment</span>
      <p class="sf-quote">Our work puts us inside switchboards, around moving machinery and on live production floors. A shortcut there can kill or seriously injure someone, so <span class="g">we don&rsquo;t take them.</span></p>
      <div class="sf-grid">
        <div><b>Stop-work authority</b><span>Anyone working for or with ProAct can stop a job they think is unsafe, and they&rsquo;ll be backed for it.</span></div>
        <div><b>Test before you touch</b><span>Isolated, locked, tagged and proven dead before anyone works on it. Every time.</span></div>
        <div><b>No live work by habit</b><span>Live electrical work only where Queensland law allows it, such as testing and fault finding, with a risk assessment and a safety observer where required.</span></div>
        <div><b>Safety functions stay on</b><span>E-stops, interlocks and safety PLC functions are never bypassed without your written approval, and are tested before handover.</span></div>
      </div>
      <p class="sf-foot">Backed by a written WHS policy and a safe work method statement (SWMS) prepared before any high-risk construction work. Both can be included in your contractor pack.</p>
    </div>
  </div>
</section>
<section class="tinted">
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">On your site</span>
        <h2 class="h2 reveal d1">How we work <span class="g">safely.</span></h2>
      </div>
      <p class="lead reveal d2">Production plants have their own rules. We work inside yours, not around them, and we plan the safety side of a job before the tools come out.</p>
    </div>
    <div class="jobs">
      <div class="job reveal"><h3>Inductions and site rules</h3><p>Site and contractor inductions done before work starts. Your permits, sign-in and PPE rules followed every visit.</p></div>
      <div class="job reveal d1"><h3>Isolation and lockout</h3><p>Equipment isolated, locked and tagged to your site procedure, and proven dead before anyone works on it.</p></div>
      <div class="job reveal d2"><h3>Safe work method statements</h3><p>A SWMS prepared before any high-risk construction work, reviewed with your site contact and signed by everyone on the job.</p></div>
      <div class="job reveal"><h3>Electrical work, tested and certified</h3><p>Electrical installation work carried out under our Queensland contractor licence, tested before it&rsquo;s energised and certified as Queensland law requires.</p></div>
      <div class="job reveal d1"><h3>Safety functions tested</h3><p>E-stops, guard interlocks, light curtains and safety PLC functions tested and recorded at commissioning, before a machine goes back to production.</p></div>
      <div class="job reveal d2"><h3>Changes kept under control</h3><p>Code changes agreed with you first, backed up before and after, and recorded so your people know exactly what changed.</p></div>
      <div class="job reveal"><h3>Incidents and near misses</h3><p>Reported to you straight away, investigated and learned from, and notified to the regulator where the law requires it.</p></div>
      <div class="job reveal d1"><h3>Fit for work</h3><p>Nobody works fatigued or affected by alcohol or drugs. Long shutdowns and breakdowns are planned with breaks, including the drive home.</p></div>
      <div class="job reveal d2"><h3>Licensed and competent</h3><p>Electrical work done by licensed electrical workers, and anyone we bring on site licensed, insured and inducted.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap split2">
    <div>
      <span class="kicker reveal">Company details</span>
      <h2 class="h2 reveal d1">The numbers for <span class="g">your vendor form.</span></h2>
      <p class="reveal d2">ProAct Automation is an Australian company based on the Northern Gold Coast, working across South East Queensland and Northern NSW. Everything below can be checked against the public registers.</p>
      <div class="cap-card reveal d2">
        <div><b>Capability statement</b><span>Two pages: services, platforms, our safety commitment, licences, insurance and contact details. Ready for your vendor file or a tender.</span></div>
        <a class="btn" href="''' + CAP_PDF + '''" download>Download PDF <span class="arr">&darr;</span></a>
      </div>
    </div>
    <dl class="creds reveal d1">''' + _cred_rows + '''</dl>
  </div>
</section>
<section class="tinted">
  <div class="wrap split2">
    <div>
      <span class="kicker reveal">Food and beverage plants</span>
      <h2 class="h2 reveal d1">Hygiene rules <span class="g">come first.</span></h2>
      <p class="reveal d2">Working on a food line isn&rsquo;t like working in a workshop. We follow your GMP, hygiene and foreign body rules as part of the job, not as an afterthought.</p>
      <ul class="ticks reveal d2">
        <li><svg><use href="#i-check"/></svg>Your GMP, hygiene and PPE requirements followed in production areas</li>
        <li><svg><use href="#i-check"/></svg>Tool and part control, so nothing is left behind on or near the line</li>
        <li><svg><use href="#i-check"/></svg>Swarf, offcuts and packaging cleaned up before the area is handed back</li>
        <li><svg><use href="#i-check"/></svg>Stainless steel and washdown-rated panels and enclosures where the area needs them</li>
        <li><svg><use href="#i-check"/></svg>Work planned around production runs, CIP and shutdown windows</li>
      </ul>
    </div>
    <div>
      <span class="kicker reveal">At handover</span>
      <h2 class="h2 reveal d1">You get <span class="g">the paperwork.</span></h2>
      <p class="reveal d2">A job isn&rsquo;t finished until the next person can pick it up without guessing.</p>
      <ul class="ticks reveal d2">
        <li><svg><use href="#i-check"/></svg>Electrical test results and certification for electrical work</li>
        <li><svg><use href="#i-check"/></svg>Drawings updated to as-built</li>
        <li><svg><use href="#i-check"/></svg>PLC, HMI and drive backups, with what changed and why</li>
        <li><svg><use href="#i-check"/></svg>A written job report for every visit</li>
        <li><svg><use href="#i-check"/></svg>Manuals and datasheets for anything new we&rsquo;ve installed</li>
      </ul>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head">
      <div>
        <span class="kicker reveal">Getting set up</span>
        <h2 class="h2 reveal d1">Adding us as <span class="g">a contractor.</span></h2>
      </div>
      <p class="lead reveal d2">Send us your vendor or contractor pack and we&rsquo;ll fill it in and send it back with the supporting documents.</p>
    </div>
    <div class="how four">
      <div class="how-card reveal"><h3>Send your pack</h3><p>Vendor form, contractor questionnaire or prequalification portal invite. Email it to info@proactautomation.com.au.</p></div>
      <div class="how-card reveal d1"><h3>We fill it in</h3><p>Company details, licence, insurance certificate of currency, WHS policy, sample SWMS and capability statement, back to you promptly.</p></div>
      <div class="how-card reveal d2"><h3>Site induction</h3><p>Booked before the first job, so day one is spent on the work, not the paperwork.</p></div>
      <div class="how-card last reveal d3"><h3>First job</h3><p>A quote, an agreed scope, and a written report at the end of it.</p></div>
    </div>
  </div>
</section>
''' + CTA

page('/safety-compliance/', 'Safety &amp; Compliance | Licence, Insurance &amp; Capability Statement | ProAct Automation',
     'Safety comes first at ProAct Automation: test before you touch, SWMS for high-risk work, stop-work authority. Plus QLD Electrical Contractor Licence 1513222, $10M public and products liability, ABN and the capability statement PDF.',
     trust_body, crumb='Safety &amp; compliance')
