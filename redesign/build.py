#!/usr/bin/env python3
"""Build the redesigned Nereus LLC site into redesign/dist.

Same words as the original one-page site; new layout and photos. The Nereus logo is kept.

    python3 -I redesign/build.py [--base /prefix]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "kit"))
import kit
from kit import e, icon, img, u, page

kit.CONFIG.update({
    "name": "Nereus", "legal": "Nereus LLC", "domain": "https://nereusllc.com",
    "out": os.path.join(HERE, "dist"), "static": os.path.join(HERE, "static"),
    "brand_sub": "LLC", "favicon": "/img/favicon.png", "email": "info@nereusllc.com",
    "nav": [("About", "/#about"), ("Products", "/#products"), ("Contact", "/#contact")],
    "cta": ("Send Email", "mailto:info@nereusllc.com"), "topbar": False, "search": False,
    "footer_about": "A United States-based commodity trading company specializing in plywood, aluminum, bronze, and copper.",
    "footer_cols": [("Quick Links", [("About", "/#about"), ("Products", "/#products"), ("Contact", "/#contact")]),
                    ("Contact", [("info@nereusllc.com", "mailto:info@nereusllc.com"), ("a.tsudikman@nereusllc.com", "mailto:a.tsudikman@nereusllc.com"), ("United States", None)])],
    "footer_note": "International Commodity Trading", "foot_big": "Nereus LLC",
    "home_title": "Nereus LLC", "title_name": "Nereus LLC", "og_image": "og-image.png",
    "theme_css": """:root{--ink:#06233f;--ink-2:#0b3157;--ink-3:#174470;--paper:#f1f3f5;--paper-2:#e4e8ec;--line:#d3d9df;
--accent:#c27a3a;--accent-ink:#8f5420;--accent-soft:#f6e6d6;--accent-light:#e8b07c;--sea:#3d6f99;--glow:rgba(194,122,58,.28)}
.hero h1{max-width:12ch}
@font-face{font-family:"Playfair Nereus";src:url(../fonts/playfair-nereus.woff2) format("woff2");font-weight:700;font-display:swap}
.nereus-mark{display:inline-flex;align-items:baseline;gap:.6rem;color:var(--ink)}
.nereus-mark b{font-family:"Playfair Nereus","Playfair Display",Georgia,serif;font-size:1.6rem;font-weight:700;letter-spacing:.03em}
.nereus-mark small{font-size:.8rem;letter-spacing:.2em;opacity:.55}
.site-footer .nereus-mark{color:#fff}""",
})
kit.setup(sys.argv)
kit.CONFIG["email"] = ""  # no phone/email list in the generic footer column; the Contact column above lists both addresses
# The original header and footer show a text wordmark, not an image: "NEREUS" in Playfair Display Bold, then "LLC".
kit.CONFIG["brand_text"] = False
kit.CONFIG["logo_html"] = '<span class="nereus-mark"><b>NEREUS</b><small>LLC</small></span>'

PRODUCTS = [
    ("plywood", "Plywood", "Premium-grade plywood sourced from trusted mills — available in birch, hardwood, and marine-grade varieties for construction and manufacturing."),
    ("aluminum", "Aluminum", "High-quality aluminum sheets, coils, and extrusions for aerospace, automotive, and industrial applications. Multiple alloy grades available."),
    ("bronze", "Bronze", "Durable bronze alloys in ingots, bars, and custom forms — ideal for marine hardware, bearings, and decorative architectural elements."),
    ("copper", "Copper", "Pure copper cathodes, pipes, sheets, and wire rod. Sourced from certified producers for electrical, plumbing, and industrial use."),
]
POINTS = [("globe", "Global Reach", "Serving markets worldwide"), ("badge", "Quality Assured", "Rigorous quality control"),
          ("truck", "Reliable Logistics", "On-time delivery, every time"), ("users", "Trusted Partners", "Long-standing relationships")]

prods = "".join(f'''<article class="svc rv"><figure>{img(p, t + " — Nereus LLC", "(max-width: 600px) 100vw, (max-width: 1080px) 50vw, 25vw")}</figure>
<div class="body"><span class="idx">{n + 1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></article>''' for n, (p, t, d) in enumerate(PRODUCTS))
points = "".join(f'<div>{icon(i)} <span><b style="display:block">{e(t)}</b><span style="font-weight:400;color:var(--muted)">{e(d)}</span></span></div>' for i, t, d in POINTS)

body = f'''<section class="hero">{img("hero", "Global shipping port at golden hour", eager=True)}<div class="wrap">
  <span class="label">Trusted Global Trading Partner</span>
  <h1>Raw Materials, <em>Refined Service</em></h1>
  <p class="lead">Nereus LLC specializes in the international trading of plywood, aluminum, bronze, and copper — delivering quality materials to businesses across the globe.</p>
  <div class="btn-row"><a class="btn" href="#products">Explore Products {icon("arrow")}</a><a class="btn ghost" href="#about">Learn More</a></div>
</div></section>

<section class="section" id="about"><div class="wrap split">
  <div class="photo tall rv">{img("about", "Plywood and timber stock in a warehouse", "(max-width: 860px) 100vw, 50vw")}</div>
  <div class="rv"><span class="label">About Nereus LLC</span><h2>Building Bridges in Global Trade</h2>
    <p class="lead">Based in the United States, Nereus LLC is a commodity trading company specializing in plywood, aluminum, bronze, and copper. We connect producers and manufacturers across continents, ensuring consistent quality and competitive pricing.</p>
    <p>With deep expertise in raw materials sourcing and international logistics, we serve as a dependable link in the global supply chain. Our commitment to transparency and reliability has earned us the trust of partners worldwide.</p></div>
</div>
<div class="wrap"><div class="pillars">{points}</div></div></section>

<section class="section alt" id="products"><div class="wrap">
  <div class="section-head"><div><span class="label">What We Trade</span><h2>Our Core Products</h2></div>
  <p>We specialize in four key commodities — sourced globally and delivered with uncompromising standards of quality.</p></div>
  <div class="grid g4">{prods}</div>
</div></section>

<section class="section dark" id="contact"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="label">Get in Touch</span><h2 style="color:#fff">Let's Discuss Your Needs</h2>
    <p class="lead" style="color:#cbd6e1">Whether you're sourcing materials for a large-scale project or exploring new supply partnerships, we're ready to help. Reach out and our team will respond promptly.</p>
    <ul class="meta-list" style="margin-top:2rem">
      <li><span>Headquarters</span><span>United States</span></li>
      <li><span>General Inquiries</span><span><a href="mailto:info@nereusllc.com">info@nereusllc.com</a></span></li>
      <li><span>Direct Contact</span><span><a href="mailto:a.tsudikman@nereusllc.com">a.tsudikman@nereusllc.com</a></span></li>
    </ul></div>
  <div class="cta rv" style="flex-direction:column;align-items:flex-start"><div><h2>Prefer a quick note?</h2><p>Email us directly and we'll get back to you within 24 hours.</p></div>
    <a class="btn" href="mailto:info@nereusllc.com">Send Email {icon("mail")}</a></div>
</div></section>'''

page("", "Nereus LLC", "Nereus LLC specializes in the international trading of plywood, aluminum, bronze, and copper — delivering quality materials to businesses across the globe.", body, active="")
kit.finish()
