"""Beauty salon page (/beauty-salon-canning-town/), built with the same pieces as the area pages.

Wording rule for the website: no words starting with "ov" or "ne" unless part of a treatment name,
no emojis, and never the word "Botox".
"""
import extra_pages as x

SLUG = "beauty-salon-leytonstone"
TITLE = "Beauty Salon in Leytonstone, E11 | Glam Beauty Aesthetics"
DESC = ("Beauty salon in Leytonstone for facials, dermaplaning, peels, makeup, bridal hair "
        "and vitamin injections. Free consultation, open 7 days.")

SERVICES = ["kgf", "derm", "mv", "lipb", "gm", "hm", "bridal", "b12", "glu"]
TREATMENTS = ["microneedling-london", "bridal-hair-makeup-london", "skin-boosters-london",
              "lip-filler-london", "anti-wrinkle-injections-london", "dermal-fillers-london"]
REVIEWS = ["yushrah", "patricia", "leila"]

FAQS = [
    ("Is Glam Beauty Aesthetics a beauty salon or a clinic?",
     "Both. We offer salon treatments such as facials, dermaplaning, makeup and bridal hair, alongside "
     "aesthetic treatments such as anti-wrinkle injections, fillers and skin boosters, all in one private space."),
    ("What beauty treatments do you offer?",
     "Korean glass facials, dermaplaning, microneedling, peels, lip boosters, glam makeup, hair and makeup, "
     "bridal hair and makeup, and vitamin B12 and glutathione injections."),
    ("Where is the salon?",
     "We're at 528 High Road Leytonstone, London E11 3EE, a couple of minutes' walk from Leytonstone High Road "
     "station (Suffragette line) and around 10 minutes' walk from Leytonstone station (Central line)."),
    ("Do you do bridal hair and makeup?",
     "Yes. Bridal hair and makeup starts from £228, and you can book glam makeup or hair and makeup for "
     "parties and events too."),
] + x.AREA_SHARED_FAQS

PHOTOS = [
    ("treatment-room", 1600, "Treatment room at Glam Beauty Aesthetics beauty salon", "Treatment room"),
    ("hair-makeup-suite", 1318, "Hair and makeup suite at Glam Beauty Aesthetics", "Hair &amp; makeup suite"),
    ("treatment-room-wide", 1345, "Private treatment room at Glam Beauty Aesthetics", "Private treatment room"),
]


def photos():
    out = []
    for name, w, alt, cap in PHOTOS:
        out.append(f"""      <figure class="salon-ph">
        <picture><source type="image/webp" srcset="/images/clinic/{name}-800.webp 800w, /images/clinic/{name}-1600.webp {w}w" sizes="(max-width: 860px) 100vw, 33vw"><img src="/images/clinic/{name}-1600.jpg" width="800" height="1000" alt="{alt}" loading="lazy" decoding="async"></picture>
        <figcaption>{cap}</figcaption>
      </figure>""")
    return "\n".join(out)


def page(b, services):
    url = f"{b.SITE}/{SLUG}/"
    crumb_items = [("Home", "/"), ("Beauty salon", None)]
    biz = x.business_ld(b, "Leytonstone")
    biz["description"] = ("Beauty salon and aesthetics clinic in Leytonstone, London, offering facials, dermaplaning, "
                          "peels, makeup, bridal hair and makeup, vitamin injections and aesthetic treatments.")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url, "url": url, "name": TITLE, "description": DESC,
         "inLanguage": "en-GB", "about": {"@id": f"{b.SITE}/#business"}},
        biz,
        x.crumb_ld(b, crumb_items, url),
        x.faq_ld(FAQS),
    ]}
    s = SLUG
    return f"""{x.head(b, TITLE, DESC, url, ld)}
{b.header()}

<main id="main">
{x.crumbs(crumb_items)}

<section class="hero t-hero p-hero" aria-labelledby="page-title" data-3d data-tilt>
  <div class="orbs" aria-hidden="true">
    <i style="--d:.2;--s:120px;left:70%;top:6%"></i>
    <i style="--d:.4;--s:64px;left:-2%;top:82%" class="hide-sm"></i>
  </div>
  <div class="wrap">
    <span class="eyebrow rise">Leytonstone · E11</span>
    <h1 id="page-title" class="hero-display"><span class="line"><span>Beauty salon</span></span> <em class="line"><span>in Leytonstone.</span></em></h1>
    <p class="hero-sub rise">Facials, dermaplaning, makeup and bridal hair, alongside advanced aesthetic treatments. One calm, private salon on High Road Leytonstone, open seven days.</p>
    <div class="hero-ctas rise">
      <a class="btn btn-primary js-book" data-cta="{s}-hero" data-magnetic href="{b.BOOK}">Book an appointment {b.ARROW}</a>
      <a class="btn btn-consult" href="#contact" data-consult="{s}-hero"><span class="star" aria-hidden="true">✦</span> Free consultation</a>
    </div>
{x.chips(b)}
  </div>
</section>

<div class="proof" aria-label="At a glance">
  <div class="wrap">
    <ul>
      <li><b>From £20</b><span>Salon treatments</span></li>
      <li><b>Free</b><span>Consultation</span></li>
      <li><b>7 days</b><span>Weekends included</span></li>
      <li><b>{b.REVIEWS['rating']}</b><span>From {b.REVIEWS['count']} Google reviews</span></li>
    </ul>
  </div>
</div>

<section class="section" aria-label="About the salon">
  <div class="wrap t-grid">
    <article class="prose reveal">
<h2>Your local beauty salon</h2>
<p>Glam Beauty Aesthetics is a beauty salon and aesthetics clinic at 528 High Road Leytonstone. Whether you'd like a glowing facial before a night out, flawless makeup for an event or your full bridal look, you'll be looked after in a calm, private space by a practitioner with more than 20 years' experience in the beauty industry.</p>
<h2>Salon treatments</h2>
<ul>
<li><span><strong>Facials and skin:</strong> Korean glass facial (£50), dermaplaning (£59), multi-vitamin microneedling (£120) and the Cosmelan peel (£553). Opening price: the Korean glass facial and multi-vitamin microneedling are £35 each for the first 3 customers.</span></li>
<li><span><strong>Makeup and hair:</strong> glam makeup (£59), hair and makeup (£98) and bridal hair and makeup (from £228).</span></li>
<li><span><strong>Lips:</strong> lip booster with pink blush (£125) for hydration and a soft natural tint.</span></li>
<li><span><strong>Wellness:</strong> vitamin B12 injections (£20) and glutathione injections (£49).</span></li>
</ul>
<h2>Aesthetic treatments too</h2>
<p>Alongside salon treatments, we offer <a href="/anti-wrinkle-injections-london/">anti-wrinkle injections</a>, <a href="/lip-filler-london/">lip filler</a>, <a href="/dermal-fillers-london/">dermal fillers</a>, <a href="/skin-boosters-london/">skin boosters</a> and <a href="/pdo-thread-lift-london/">PDO thread lifts</a>, carried out by a Level 4 qualified practitioner working together with a qualified nurse.</p>
<h2>Finding us</h2>
<p>We're on High Road Leytonstone (<a href="/aesthetics-clinic-leytonstone/">see our Leytonstone clinic</a>), a couple of minutes' walk from Leytonstone High Road station on the Suffragette line and around 10 minutes from Leytonstone station on the Central line, and easy to reach from <a href="/aesthetics-clinic-stratford/">Stratford</a>, <a href="/aesthetics-clinic-leyton/">Leyton</a>, <a href="/aesthetics-clinic-walthamstow/">Walthamstow</a> and <a href="/aesthetics-clinic-wanstead/">Wanstead</a>.</p>
{x.AREA_WHY}
      <p style="margin-top:28px"><a class="btn btn-primary js-book" data-cta="{s}-body" href="{b.BOOK}" style="color:#fff">Book an appointment {b.ARROW}</a></p>
    </article>
    <aside class="t-card" id="prices" aria-labelledby="prices-title">
      <h2 id="prices-title">Salon prices</h2>
      <p>Book online in a minute, any time. Not sure which? <a href="#contact" data-consult="{s}-card">Start with a free consultation →</a></p>
      <ul class="fm-list">
{x.price_rows(b, services, SERVICES, s)}
      </ul>
      <p class="t-card-foot"><a href="/#treatments">See the full price list →</a></p>
    </aside>
  </div>
</section>

<section class="section" aria-labelledby="salon-photos-title" style="padding-top:0">
  <div class="wrap">
    <span class="eyebrow">Inside the salon</span>
    <h2 class="h2" id="salon-photos-title" style="margin-bottom:28px">Calm, private <em>and personal.</em></h2>
    <div class="salon-photos reveal">
{photos()}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="treat-title" style="padding-top:0">
  <div class="wrap">
    <span class="eyebrow">Treatments</span>
    <h2 class="h2" id="treat-title" style="margin-bottom:28px">Find your <em>treatment.</em></h2>
    <div class="related-grid reveal">
{x.treatment_cards(b, services, TREATMENTS)}
    </div>
  </div>
</section>

{x.reviews_block(b, REVIEWS)}

<section class="section" id="faq" aria-labelledby="faq-title" style="padding-top:0">
  <div class="wrap faq-grid">
    <div class="reveal">
      <span class="eyebrow">Questions</span>
      <h2 class="h2" id="faq-title">Our salon, <em>answered.</em></h2>
      <p class="lede" style="margin-bottom:28px">Anything else, call <a href="tel:{b.PHONE_INTL}" data-cta="{s}-faq-call">{b.PHONE}</a>. More answers in our <a href="/guides/">treatment guides</a>.</p>
      <a class="btn btn-primary js-book" data-cta="{s}-faq" href="{b.BOOK}">Book now</a>
    </div>
    <div class="faq reveal">
{x.faq_block(FAQS)}
    </div>
  </div>
</section>

{b.contact_section(s)}

{b.visit_section()}

{x.final_cta(b, s)}
</main>

{x.tail(b)}"""


def url(b):
    return f"{b.SITE}/{SLUG}/"


def write(b, services):
    out = b.ROOT / SLUG / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(b, services), encoding="utf-8")
    print("wrote", out.relative_to(b.ROOT))
