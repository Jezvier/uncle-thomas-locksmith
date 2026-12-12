#!/usr/bin/env python3
"""
Uncle Thomas Locksmith — static site generator.

HOW TO USE
  python3 _build/build.py

It regenerates every .html page, sitemap.xml, robots.txt, llms.txt,
site.webmanifest, script.js and _headers in the repo root from:
  _build/config.py   business facts, prices, domain, reviews, photos (edit here first)
  _build/content.py  page text for home, services, prices, about
  _build/areas.py    town pages
  _build/brands.py   digital lock brand pages
  _build/cars.py     car brand pages
  _build/guides.py   guide articles
  _build/zh.py       Chinese pages
  _build/styles.css  the stylesheet (inlined into every page for speed)

Do NOT hand-edit the generated .html files — edits are overwritten on the
next build. (Folders starting with "_" are not published by GitHub Pages.)
Requires Python 3 and Pillow (pip install pillow) only if you add photos.
"""
import hashlib, json, os, re, sys, html
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import config as C
import content, areas, guides, brands, cars, zh, icons, pages_extra
from og import og_image

TODAY = date.today().isoformat()
PAGES = []          # (path, priority) for sitemap
TITLES = {}         # path -> <title>, used for llms.txt links
CSS = ""            # minified stylesheet, inlined into every page


def esc(s):
    return html.escape(s, quote=True)


def abs_url(path):
    return C.SITE + "/" + path if path else C.SITE + "/"


def rel_prefix(path):
    depth = path.count("/")
    return "../" * depth if depth else ""


def fill(s, prefix):
    """Replace ~/ tokens with the page's relative prefix and {PLACEHOLDERS}."""
    s = s.replace('"~/"', '"%s"' % (prefix or "./"))
    s = s.replace("~/", prefix)
    for k, v in C.TOKENS.items():
        s = s.replace("{" + k + "}", v)
    return s


# ---------- UI strings (English / Chinese) ----------
T = {
 "en": dict(topbar_long=f"24/7 Emergency Locksmith · Islandwide Singapore · Since {C.FOUNDED}",
            topbar_short=f"24/7 · Islandwide · Since {C.FOUNDED}",
            call=f"Call {C.PHONE}", wa="WhatsApp Us", call_now="Call Now", wa_short="WhatsApp",
            skip="Skip to content", menu_open="Open menu", home="Home", services="Services", more="More",
            prices="Prices", areas="Areas we serve", guides="Guides", about="About Uncle Thomas",
            hotline="24/7 hotline", email="Email", hours="Hours", hours_v="24 hours, 7 days, incl. public holidays",
            coverage="Coverage", coverage_v="Islandwide Singapore", google="Find us on Google",
            f_services="Services", f_areas="Areas", f_guides="Guides", all_areas="All areas →",
            cta_title="Need a Locksmith Right Now?",
            cta_lead="Call or WhatsApp Uncle Thomas — 24/7, islandwide. We usually arrive in {ARRIVAL}.",
            bottom="Singapore · 24/7 Emergency Locksmith", wa_link=C.WA_LINK, other_lang="中文"),
 "zh": dict(topbar_long=f"24小时紧急开锁 · 全岛服务 · 自{C.FOUNDED}年",
            topbar_short=f"24小时 · 全岛 · 自{C.FOUNDED}年",
            call=f"致电 {C.PHONE}", wa="WhatsApp", call_now="立即致电", wa_short="WhatsApp",
            skip="跳到内容", menu_open="打开菜单", home="首页", services="服务", more="更多",
            prices="价格", areas="服务地区（英文）", guides="指南（英文）", about="关于 Uncle Thomas",
            hotline="24小时热线", email="电邮", hours="营业时间", hours_v="全天24小时，全年无休（包括公共假期）",
            coverage="服务范围", coverage_v="新加坡全岛", google="在 Google 上找到我们",
            f_services="服务", f_areas="地区（英文）", f_guides="指南（英文）", all_areas="所有地区 →",
            cta_title="现在需要开锁吗？",
            cta_lead="致电或 WhatsApp Uncle Thomas，24小时全岛上门，通常25–30分钟内到达。",
            bottom="新加坡 · 24小时上门开锁", wa_link=C.WA_LINK_ZH, other_lang="English"),
}


# ---------- shared schema pieces ----------
BUSINESS_ID = C.SITE + "/#business"
PERSON_ID = C.SITE + "/about/#uncle-thomas"
ALL_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def business_node(full=False):
    node = {
        "@type": "Locksmith",
        "@id": BUSINESS_ID,
        "name": C.NAME,
        "url": C.SITE + "/",
        "telephone": C.PHONE_E164,
        "image": C.SITE + "/assets/img/logo-badge-v5-640.jpg",
        "logo": C.SITE + "/assets/img/logo-badge-v5-640.jpg",
        "priceRange": C.PRICE_RANGE,
        "address": {"@type": "PostalAddress", "addressLocality": "Singapore", "addressCountry": "SG"},
        "areaServed": {"@type": "Country", "name": "Singapore"},
        "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ALL_DAYS,
                                      "opens": "00:00", "closes": "23:59"},
    }
    if C.UEN:
        node["taxID"] = C.UEN
    if getattr(C, "LEGAL_NAME", None):
        node["legalName"] = C.LEGAL_NAME
    if getattr(C, "ALT_NAMES", None):
        node["alternateName"] = C.ALT_NAMES
    # Identity details on EVERY page (17 Nov 2026 schema review: inner pages carried a 14-property
    # stub that conflicted with the homepage's full node). The long lists (towns, offer catalogue,
    # photos) stay on the homepage only.
    node.update({
        "description": C.DESCRIPTION,
        "foundingDate": str(C.FOUNDED),
        # Named inline so the reference resolves on every page (full Person node lives on /about/).
        "founder": {"@type": "Person", "@id": PERSON_ID, "name": "Uncle Thomas", "url": C.SITE + "/about/"},
        "sameAs": C.SAME_AS,
        "hasMap": C.GOOGLE_MAPS_URL,
        "contactPoint": {"@type": "ContactPoint", "telephone": C.PHONE_E164, "contactType": "customer service",
                         "areaServed": "SG", "availableLanguage": C.LANGUAGES},
    })
    if full:
        node.update({
            "description": C.DESCRIPTION,
            "slogan": C.SLOGAN,
            "foundingDate": str(C.FOUNDED),
            "founder": {"@id": PERSON_ID},
            "knowsAbout": ["Emergency lockout", "Digital lock opening", "Digital lock installation",
                           "Safe opening", "Safesmithing", "Car lockout", "HDB door and gate locks",
                           "Letterbox locks", "Commercial locks"],
            "areaServed": [{"@type": "Country", "name": "Singapore"}] +
                          [{"@type": "Place", "name": t["name"] + ", Singapore"} for t in areas.TOWNS],
            "hasOfferCatalog": offer_catalog(),
            "contactPoint": {"@type": "ContactPoint", "telephone": C.PHONE_E164, "contactType": "customer service",
                             "areaServed": "SG", "availableLanguage": C.LANGUAGES,
                             "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ALL_DAYS,
                                                "opens": "00:00", "closes": "23:59"}},
            "sameAs": C.SAME_AS,
            "hasMap": C.GOOGLE_MAPS_URL,
            "paymentAccepted": C.PAYMENT,
            "knowsLanguage": C.LANGUAGES,
        })
        if C.EMAIL:
            node["email"] = C.EMAIL
        seen, imgs = set(), []
        for k in C.PHOTOS:
            for o in photos_schema(k):
                if o["contentUrl"] not in seen:
                    seen.add(o["contentUrl"]); imgs.append(o)
        if imgs:
            node["photo"] = imgs
    return node


def offer_catalog():
    items = []
    for label, path, price, note in C.PRICES:
        o = {"@type": "Offer", "itemOffered": {"@type": "Service", "name": label}}
        if path:
            o["itemOffered"]["url"] = C.SITE + "/" + path
        if isinstance(price, int):
            o["priceSpecification"] = {"@type": "PriceSpecification", "minPrice": price, "priceCurrency": "SGD"}
        items.append(o)
    return {"@type": "OfferCatalog", "name": "Locksmith services", "itemListElement": items}


def person_node():
    node = {
        "@type": "Person", "@id": PERSON_ID, "name": "Uncle Thomas",
        "jobTitle": "Master Locksmith & Safesmith",
        "alternateName": "Shifu",
        "description": "Singapore locksmith since 1998, known in the trade as \"Shifu\". In 1999 he attended a locksmith convention in Los Angeles and took the ALOA (Associated Locksmiths of America) Fundamentals of Locksmithing course and SAVTA (Safe and Vault Technicians Association) classes in opening safe combination locks and in servicing and troubleshooting problem locks; trained in safe manipulation of Group 2M combination locks; in 2000 was one of the first locksmiths in Singapore to open BMWs and Volkswagen Beetles, using tools he made himself; has opened safes on ships and in Thailand, Malaysia, China and Hong Kong, and developed his own methods for opening digital locks. Has worked for commercial offices, pawnshops, banks and government ministries.",
        "knowsAbout": ["Locksmithing", "Safesmithing", "Safe opening", "Safe combination change", "Digital locks", "Smart locks", "Car key fob cloning"],
        "worksFor": {"@id": BUSINESS_ID},
        "url": C.SITE + "/about/",
        "image": (photo_schema("about_headshot") or photo_schema("about_portrait") or {}).get("contentUrl", C.SITE + "/assets/img/logo-badge-v5-640.jpg"),
    }
    return node


def breadcrumb_node(crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": abs_url(p)} for i, (n, p) in enumerate(crumbs)]}


def faq_node(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s)
    for k, v in C.TOKENS.items():
        s = s.replace("{" + k + "}", v)
    return html.unescape(re.sub(r"\s+", " ", s)).strip()


# ---------- photos ----------
PHOTO_DIR = os.path.join(ROOT, "assets", "photos")
PHOTO_OUT = os.path.join(ROOT, "assets", "img", "photos")
_photo_cache = {}


def _entries(key):
    """PHOTOS[key] may be one (file, alt, caption) tuple or a list of them."""
    v = C.PHOTOS.get(key)
    if not v:
        return []
    return v if isinstance(v, list) else [v]


def _prepare(fname, alt, caption):
    """Make 400/800px WebP + 800px JPG versions of one photo. Returns dict or None."""
    if not fname:
        return None
    if fname in _photo_cache:
        return dict(_photo_cache[fname], alt=alt, caption=caption)
    src = os.path.join(PHOTO_DIR, fname)
    if not os.path.exists(src):
        print(f"  ! Photo not found: assets/photos/{fname} (hidden)")
        return None
    try:
        from PIL import Image, ImageOps
    except ImportError:
        sys.exit("Pillow is needed for photos: pip install pillow")
    os.makedirs(PHOTO_OUT, exist_ok=True)
    stem = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(fname)[0].lower()).strip("-")
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    outs = {}
    for w in (400, 800):
        h = round(im.height * w / im.width)
        r = im.resize((w, h), Image.LANCZOS)
        r.save(os.path.join(PHOTO_OUT, f"{stem}-{w}.webp"), quality=78, method=6)
        outs[w] = h
    im.resize((800, outs[800]), Image.LANCZOS).save(os.path.join(PHOTO_OUT, f"{stem}-800.jpg"), quality=80, optimize=True, progressive=True)
    import hashlib
    ver = hashlib.md5(open(src, "rb").read()).hexdigest()[:8]   # cache-buster: assets are cached for a year
    _photo_cache[fname] = dict(stem=stem, w=800, h=outs[800], ver=ver)
    return dict(_photo_cache[fname], alt=alt, caption=caption)


def _photos(key):
    return [p for p in (_prepare(*e) for e in _entries(key)) if p]


def _figure(p, eager, cls, sizes):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    base, q = f'~/assets/img/photos/{p["stem"]}', f'?v={p["ver"]}'
    return (f'<figure class="{cls}"><picture><source type="image/webp" srcset="{base}-400.webp{q} 400w, {base}-800.webp{q} 800w" '
            f'sizes="{sizes}"><img src="{base}-800.jpg{q}" alt="{esc(p["alt"])}" width="{p["w"]}" '
            f'height="{p["h"]}" {load}></picture><figcaption>{esc(p["caption"])}</figcaption></figure>')


def photo(key, eager=False, cls="photo"):
    """One <figure>, or a 2-column grid of figures when the slot holds a list.
    Hidden FILL comment if the slot is empty."""
    ps = _photos(key)
    if not ps:
        alt = (_entries(key) or [(None, key, "")])[0][1]
        return f'<!-- FILL: real photo for slot "{key}" ({alt}). Add it in _build/config.py → PHOTOS. -->'
    if len(ps) == 1 and not isinstance(C.PHOTOS.get(key), list):
        return _figure(ps[0], eager, cls, "(min-width: 860px) 780px, 100vw")
    figs = "".join(_figure(p, eager and i == 0, "photo", "(min-width: 860px) 390px, 50vw") for i, p in enumerate(ps))
    return f'<div class="photo-grid">{figs}</div>'


def _image_object(p):
    return {"@type": "ImageObject", "contentUrl": f'{C.SITE}/assets/img/photos/{p["stem"]}-800.jpg',
            "caption": p["caption"], "description": p["alt"], "width": p["w"], "height": p["h"]}


def photo_schema(key):
    """ImageObject for the first photo in a slot (or None)."""
    ps = _photos(key)
    return _image_object(ps[0]) if ps else None


def photos_schema(key):
    """ImageObjects for every photo in a slot."""
    return [_image_object(p) for p in _photos(key)]


# ---------- HTML building blocks ----------
WA_ICON = icons.svg("chat", cls="bi")
PHONE_ICON = icons.svg("phone", cls="bi bi-phone")


def cta_buttons(size="btn-lg", center=False, wa_text=None, lang="en", pos="hero"):
    t = T[lang]
    wa_text = wa_text or t["wa"]
    return (f'<div class="cta-row{" center" if center else ""}">'
            f'<a href="tel:{C.PHONE_E164}" class="btn btn-call {size}" data-pos="{pos}">{PHONE_ICON} {t["call"]}</a>'
            f'<a href="{t["wa_link"]}" class="btn btn-wa {size}" target="_blank" rel="noopener" data-pos="{pos}">{WA_ICON} {wa_text}</a></div>')


def faq_html(faqs, title="Frequently Asked Questions"):
    out = [f'<h2 class="section-title">{title}</h2><div style="margin-top:28px">']
    for q, a in faqs:
        out.append(f'<details class="faq"><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>')
    out.append("</div>")
    return "".join(out)


def cta_band(title=None, lead=None, lang="en"):
    t = T[lang]
    return (f'<section class="section cta-band"><div class="container narrow">'
            f'<h2 class="section-title">{title or t["cta_title"]}</h2><p class="section-lead">{lead or t["cta_lead"]}</p>'
            f'{cta_buttons(wa_text=None, lang=lang, pos="cta_band")}</div>'
            f'<img class="cta-mascot" src="~/assets/img/mascot-v5-480.webp" srcset="~/assets/img/mascot-v5-240.webp 240w, ~/assets/img/mascot-v5-480.webp 480w" sizes="240px" alt="" width="240" height="228" loading="lazy"></section>')


def breadcrumb_html(crumbs):
    items = []
    for i, (n, p) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            items.append(f'<li><a href="~/{p}">{esc(n)}</a></li>')
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


FACE_IMG = ('<picture><source srcset="~/assets/img/uncle-thomas-face-v3-{s}.webp 1x, ~/assets/img/uncle-thomas-face-v3-{s2}.webp 2x" type="image/webp">'
            '<img class="{cls}" src="~/assets/img/uncle-thomas-face-v3-{s}.jpg" width="{px}" height="{px}" alt="Uncle Thomas"{extra}></picture>')


def face_img(px=56, cls="trust-face", eager=False):
    """Round photo of Uncle Thomas (crops of the owner-confirmed portrait)."""
    s = 112 if px <= 56 else 160
    return FACE_IMG.format(s=s, s2=s * 2, px=px, cls=cls, extra=' fetchpriority="high"' if eager else ' decoding="async"')


def rating_chip(lang="en"):
    """Google rating pill, same numbers as the homepage (refreshed nightly from Google)."""
    if not (C.GOOGLE_RATING and C.GOOGLE_REVIEW_COUNT):
        return ""
    r = float(C.GOOGLE_RATING)
    pct = max(0, min(100, r / 5 * 100))
    label = (f"Google <strong>{r:.1f}</strong> · {int(C.GOOGLE_REVIEW_COUNT)} 条评价" if lang == "zh"
             else f"<strong>{r:.1f}</strong> on Google · {int(C.GOOGLE_REVIEW_COUNT)} reviews")
    return (f'<a class="g-rating" href="{C.GOOGLE_PROFILE}" target="_blank" rel="noopener">'
            f'<span class="stars" style="--pct:{pct:.0f}%" aria-hidden="true">★★★★★</span><span>{label}</span></a>')


def hero_trust(lang="en"):
    """Face + name + Google rating, shown in the first screen of every inner page."""
    who = f"Uncle Thomas · 自{C.FOUNDED}年" if lang == "zh" else f"Uncle Thomas · since {C.FOUNDED}"
    return (f'<div class="hero-trust">{face_img()}<div class="hero-trust-txt">'
            f'<span class="trust-name">{who}</span>{rating_chip(lang)}</div></div>')


def page_hero(crumbs, h1, sub, badges=None, lang="en"):
    b = ""
    if badges:
        b = '<ul class="badges">' + "".join(f"<li>{x}</li>" for x in badges) + "</ul>"
    return (f'<section class="page-hero"><div class="container">{breadcrumb_html(crumbs)}'
            f'<h1>{h1}</h1>{hero_trust(lang)}<p class="hero-sub">{sub}</p>{cta_buttons(lang=lang)}{b}</div></section>')


NAV = {"en": [("Services", "services/"), ("Prices", "prices/"), ("Areas", "areas/"), ("Guides", "guides/"), ("About", "about/"), ("Contact", "contact/")],
       "zh": [("首页", "zh/"), ("紧急开锁", "zh/emergency-locksmith/"), ("价格", "zh/prices/"), ("关于", "about/")]}


def loc(p, lang):
    """On Chinese pages, link to the Chinese version of a page when one exists."""
    return "zh/" + p if lang == "zh" and (p in zh.ZH_PAGES or p == "emergency-locksmith/") else p


def header_html(path, lang="en", alt_path=None):
    t = T[lang]
    nav = []
    for label, p in NAV[lang]:
        cur = ' aria-current="page"' if path == p or (path.startswith(p) and p not in ("", "zh/")) else ""
        nav.append(f'<a href="~/{p}"{cur}>{label}</a>')
    svc = "".join(f'<li><a href="~/{loc(s["path"], lang)}">{zh.ZH_NAMES.get(s["path"], s["short"]) if lang == "zh" else s["short"]}</a></li>' for s in content.SERVICES)
    switch = f' · <a class="lang-switch" href="~/{alt_path}" hreflang="{"zh-SG" if lang == "en" else "en-SG"}">{t["other_lang"]}</a>' if alt_path is not None else ""
    home = "~/zh/" if lang == "zh" else "~/"
    zh_items = ('<li><a href="~/zh/">中文首页</a></li><li><a href="~/zh/emergency-locksmith/">紧急开锁</a></li>'
                if lang == "zh" else "")
    return f'''<a class="skip" href="#main">{t["skip"]}</a>
<div class="topbar"><span class="long">{t["topbar_long"]}</span><span class="short">{t["topbar_short"]}</span>{switch}</div>
<header class="header">
  <div class="container header-inner">
    <a href="{home}" class="brand" aria-label="{C.NAME} — {t["home"]}">
      <picture><source srcset="~/assets/img/logo-head-v5-60.webp 1x, ~/assets/img/logo-head-v5-120.webp 2x, ~/assets/img/logo-head-v5-180.webp 3x" type="image/webp"><img src="~/assets/img/logo-head-v5-120.png" alt="{C.NAME} logo" width="60" height="60"></picture>
      <span class="brand-text"><strong>Uncle Thomas</strong><small>Locksmith · Since {C.FOUNDED}</small></span>
    </a>
    <nav class="nav" aria-label="Main">{"".join(nav)}</nav>
    <a href="tel:{C.PHONE_E164}" class="btn btn-call header-call" data-pos="header">{PHONE_ICON} {C.PHONE}</a>
    <button class="menu-btn" aria-expanded="false" aria-controls="mobile-menu" aria-label="{t["menu_open"]}">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
  </div>
  <nav class="mobile-menu" id="mobile-menu" aria-label="Mobile">
    <ul>
      <li><a href="~/">{"English home" if lang == "zh" else t["home"]}</a></li>{zh_items}
      <li class="sub">{t["services"]}</li>{svc}
      <li class="sub">{t["more"]}</li>
      <li><a href="~/{loc("prices/", lang)}">{t["prices"]}</a></li>
      <li><a href="~/areas/">{t["areas"]}</a></li>
      <li><a href="~/guides/">{t["guides"]}</a></li>
      <li><a href="~/about/">{t["about"]}</a></li>
      <li><a href="~/contact/">{"联系我们" if lang == "zh" else "Contact"}</a></li>
      {'<li><a href="~/zh/" hreflang="zh-SG">中文 (Chinese)</a></li>' if lang == "en" else ""}
    </ul>
  </nav>
</header>'''


def footer_html(lang="en"):
    t = T[lang]
    svc = "".join(f'<li><a href="~/{loc(s["path"], lang)}">{zh.ZH_NAMES.get(s["path"], s["short"]) if lang == "zh" else s["short"]}</a></li>' for s in content.SERVICES)
    towns = "".join(f'<li><a href="~/areas/{a["slug"]}/">Locksmith {a["name"]}</a></li>' for a in areas.TOWNS[:8])
    gd = "".join(f'<li><a href="~/guides/{g["slug"]}/">{g["short"]}</a></li>' for g in guides.GUIDES[:6])
    email = (f'<li><span class="lbl">{t["email"]}:</span> <!--email_off--><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><!--/email_off--></li>'
             if C.EMAIL else "<!-- FILL: business email in _build/config.py -->")
    uen = f' · {getattr(C, "LEGAL_NAME", C.NAME)} (UEN {C.UEN})' if C.UEN else "<!-- FILL: ACRA UEN in _build/config.py -->"
    return f'''<footer class="footer">
  <div class="container footer-grid">
    <div>
      <div class="footer-brand"><img src="~/assets/img/logo-head-v5-120.webp" srcset="~/assets/img/logo-head-v5-60.webp 1x, ~/assets/img/logo-head-v5-120.webp 2x, ~/assets/img/logo-head-v5-180.webp 3x" alt="" width="48" height="48" loading="lazy"><div><strong>{C.NAME}</strong><br>{C.SLOGAN}</div></div>
      <ul class="contact-list">
        <li><span class="lbl">{t["hotline"]}:</span> <a href="tel:{C.PHONE_E164}" data-pos="footer">{C.PHONE}</a></li>
        <li><span class="lbl">WhatsApp:</span> <a href="{t["wa_link"]}" target="_blank" rel="noopener" data-pos="footer">{C.PHONE}</a></li>
        {email}
        <li><span class="lbl">{t["hours"]}:</span> {t["hours_v"]}</li>
        <li><span class="lbl">{t["coverage"]}:</span> {t["coverage_v"]}</li>
        <li><a href="{C.GOOGLE_PROFILE}" target="_blank" rel="noopener" class="g-link">{icons.svg("star", cls="bi bi-star", fill=True)} {t["google"]}</a></li>
        <li><a href="{C.GOOGLE_REVIEW_URL}" target="_blank" rel="noopener">{"给我们留下 Google 评价" if lang == "zh" else "Leave us a Google review"}</a></li>
        <li><a href="{C.FACEBOOK_URL}" target="_blank" rel="noopener me">{"Facebook 专页" if lang == "zh" else "Facebook Page"}</a></li>
      </ul>
    </div>
    <details class="m-fold fgroup" open><summary><h2>{t["f_services"]}</h2></summary><ul>{svc}<li><a href="~/hdb-main-door-lock-replacement/">{"组屋大门锁（英文）" if lang == "zh" else "HDB main door locks"}</a></li><li><a href="~/hdb-gate-lock-replacement/">{"组屋铁门锁（英文）" if lang == "zh" else "HDB gate locks"}</a></li><li><a href="~/hdb-gate-digital-lock/">{"组屋铁门电子锁（英文）" if lang == "zh" else "Digital lock for HDB gate"}</a></li><li><a href="~/{loc("prices/", lang)}">{t["prices"]}</a></li></ul></details>
    <details class="m-fold fgroup" open><summary><h2>{t["f_areas"]}</h2></summary><ul>{towns}<li><a href="~/areas/">{t["all_areas"]}</a></li></ul></details>
    <details class="m-fold fgroup" open><summary><h2>{t["f_guides"]}</h2></summary><ul>{gd}<li><a href="~/guides/">{"所有指南 →" if lang == "zh" else "All guides →"}</a></li><li><a href="~/about/">{t["about"]}</a></li><li><a href="~/contact/">{"联系我们" if lang == "zh" else "Contact"}</a></li><li><a href="~/privacy/">{"隐私政策（英文）" if lang == "zh" else "Privacy"}</a></li><li><a href="~/zh/" hreflang="zh-SG">中文</a></li></ul></details>
  </div>
  <script>if(matchMedia("(max-width:639px)").matches)document.querySelectorAll("details.m-fold").forEach(function(d){{d.removeAttribute("open")}})</script>
  <div class="footer-bottom"><div class="container">© <span data-year>{date.today().year}</span> {C.NAME}{uen} · {t["bottom"]}</div></div>
</footer>
<div class="mobile-bar">
  <a href="tel:{C.PHONE_E164}" class="mobile-btn mobile-call" data-pos="mobile_bar">{PHONE_ICON} {t["call_now"]}</a>
  <a href="{t["wa_link"]}" class="mobile-btn mobile-wa" target="_blank" rel="noopener" data-pos="mobile_bar">{WA_ICON} {t["wa_short"]}</a>
</div>'''


def analytics_head():
    if not C.GA4_ID:
        return "<!-- FILL: Google Analytics 4 ID (GA4_ID in _build/config.py). Analytics is off until set. -->"
    gid = C.GA4_ID
    # gtag is defined immediately (events queue in dataLayer) but the library
    # loads ~1.5s after the page has finished loading, so it never slows LCP.
    # Owner opt-out: open any page once with ?notrack=1 and that browser is never
    # counted (?notrack=0 undoes it). Uses GA's own ga-disable flag and skips the library.
    return (f"<script>var _nt;try{{if(/[?&]notrack=1/.test(location.search))localStorage.setItem('ut_nt','1');"
            f"if(/[?&]notrack=0/.test(location.search))localStorage.removeItem('ut_nt');_nt=localStorage.getItem('ut_nt')==='1'}}catch(e){{}}"
            f"if(_nt)window['ga-disable-{gid}']=true;"
            f"window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}"
            f"gtag('js',new Date());gtag('config','{gid}');"
            f"if(!_nt)addEventListener('load',function(){{setTimeout(function(){{var s=document.createElement('script');"
            f"s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id={gid}';document.head.appendChild(s)}},1500)}});</script>")


def label_tables(body):
    """Info tables stack into cards on phones; each cell gets its column name as a label."""
    def one(m):
        tbl = m.group(0)
        heads = [strip_tags(h) for h in re.findall(r"<th[^>]*>(.*?)</th>", tbl, re.S)]
        def row(r):
            i = iter(heads)
            return re.sub(r"<td>", lambda _: f'<td data-label="{esc(next(i, ""))}">', r.group(0))
        return re.sub(r"<tr>(?:(?!</tr>).)*<td>.*?</tr>", row, tbl, flags=re.S)
    return re.sub(r'<table class="price-table info-table">.*?</table>', one, body, flags=re.S)


def render(path, title, desc, body, schema_nodes, og_type="website", preload_img=None, priority="0.7",
           lang="en", alternates=None):
    """alternates: {"en-SG": path, "zh-SG": path} for pages that have a translation."""
    assert len(title) <= 65, f"Title too long ({len(title)}): {title}"
    assert len(desc) <= 160, f"Description too long ({len(desc)}) on {path}"
    body = label_tables(body)
    prefix = rel_prefix(path)
    url = abs_url(path)
    graph = {"@context": "https://schema.org", "@graph": schema_nodes}
    pre = f'\n<link rel="preload" as="image" href="~/{preload_img}" type="image/webp" fetchpriority="high">' if preload_img else ""
    hreflang, alt_path = "", None
    if alternates:
        hreflang = "".join(f'\n<link rel="alternate" hreflang="{k}" href="{abs_url(v)}">' for k, v in alternates.items())
        hreflang += f'\n<link rel="alternate" hreflang="x-default" href="{abs_url(alternates["en-SG"])}">'
        alt_path = alternates["zh-SG"] if lang == "en" else alternates["en-SG"]
    html_lang = "zh-SG" if lang == "zh" else "en-SG"
    og_locale = "zh_SG" if lang == "zh" else "en_SG"
    css = CSS.replace("url('assets/", "url('~/assets/")
    doc = f'''<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">{hreflang}
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#021b3a">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{C.NAME}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C.SITE}/{og_image(path)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{C.SITE}/{og_image(path)}">
<meta name="geo.region" content="SG">
<meta name="geo.placename" content="Singapore">
<link rel="icon" href="~/assets/img/favicon-v5.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="~/assets/img/favicon-v5-32.png">
<link rel="icon" type="image/png" sizes="96x96" href="~/assets/img/favicon-v5-96.png">
<link rel="apple-touch-icon" href="~/assets/img/apple-touch-icon-v5.png">
<link rel="manifest" href="~/site.webmanifest">
<link rel="preload" href="~/assets/fonts/poppins-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="~/assets/fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>{pre}
<style>{css}</style>
{analytics_head()}
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False, separators=(",", ":"))}</script>
</head>
<body>
{header_html(path, lang, alt_path)}
<main id="main">
{body}
</main>
{footer_html(lang)}
<script src="~/script.js?v={hashlib.md5(SCRIPT_JS.encode()).hexdigest()[:8]}" defer></script>
</body>
</html>
'''
    doc = fill(doc, prefix)
    # keep the phone number on one line (no-break space) in the visible page text
    _head, _sep, _main = doc.partition('<main id="main">')
    doc = _head + _sep + _main.replace(C.PHONE, C.PHONE.replace(" ", "\u00a0"))
    out = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    TITLES[path] = title
    PAGES.append((path, priority, alternates))


def page_schema(path, title, desc, crumbs, extra=None, faqs=None, page_type="WebPage", lang="en-SG"):
    nodes = [{"@type": page_type, "@id": abs_url(path) + "#webpage", "url": abs_url(path), "name": title,
              "description": desc, "inLanguage": lang, "isPartOf": {"@id": C.SITE + "/#website"},
              "about": {"@id": BUSINESS_ID}, "breadcrumb": {"@id": abs_url(path) + "#breadcrumb"},
              "primaryImageOfPage": {"@type": "ImageObject", "url": C.SITE + "/" + og_image(path)}}]
    bc = breadcrumb_node(crumbs); bc["@id"] = abs_url(path) + "#breadcrumb"
    nodes.append(bc)
    nodes.append(business_node())
    if path:  # the homepage carries the full WebSite node; other pages name it so isPartOf resolves
        nodes.append({"@type": "WebSite", "@id": C.SITE + "/#website", "url": C.SITE + "/", "name": C.NAME})
    if faqs:
        nodes.append(faq_node(faqs))
    if extra:
        nodes.extend(e for e in extra if e)
    return nodes


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def stamp_updated(page_html, p, lastmod):
    """Add dateModified to the page's WebPage schema and a small visible 'Last updated' line
    (pages that already show a date, like guides, keep their own byline)."""
    y, m, d = (int(x) for x in lastmod.split("-"))
    wid = '"@id":"' + abs_url(p) + '#webpage",'
    if wid in page_html and '"dateModified"' not in page_html.split(wid, 1)[1][:400].split("}", 1)[0]:
        page_html = page_html.replace(wid, wid + '"dateModified":"' + lastmod + '",', 1)
    main = re.search(r"<main.*?</main>", page_html, flags=re.S)
    if not main or re.search(r"Updated [A-Z][a-z]+ 20\d\d|更新", main.group(0)) or 'class="updated"' in main.group(0):
        return page_html
    zh = p.startswith("zh/") or p == "zh"
    label = f"最后更新：{y}年{m}月{d}日" if zh else f"Last updated {d} {MONTHS[m-1]} {y}"
    line = f'<div class="container"><p class="updated"><time datetime="{lastmod}">{label}</time></p></div>\n'
    body = main.group(0)
    if '<section class="section cta-band"' in body:
        body = body.replace('<section class="section cta-band"', line + '<section class="section cta-band"', 1)
    else:
        body = body.replace("</main>", line + "</main>", 1)
    return page_html.replace(main.group(0), body, 1)


def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{}:;,>])\s*", r"\1", css).replace(";}", "}")
    # restore spaces needed inside media queries ("and(" is invalid)
    css = css.replace("and(", "and (")
    return css.strip()



QQ_OPTIONS = [
    "Locked out (door or gate)",
    "Digital / smart lock won't open",
    "Install or replace a digital / smart lock",
    "Change or replace a door or gate lock",
    "Open a safe",
    "Car locked, or a spare car key fob",
    "Letterbox lock",
    "Office or shop lock",
]


def quote_form(pos="page"):
    """WhatsApp quick-quote form: builds a ready-made WhatsApp message, no server needed.
    Without JavaScript it still opens a WhatsApp chat with the business."""
    opts = "".join(f'<option>{esc(o)}</option>' for o in QQ_OPTIONS)
    i = f"qq-{pos}"
    when = "".join(
        f'<label class="qq-pill"><input type="radio" name="when" value="{v}"{" checked" if k == 0 else ""}><span>{v}</span></label>'
        for k, v in enumerate(["Right now", "Later today", "Not urgent"]))
    return f'''<form class="qq" data-qq action="https://wa.me/{C.PHONE_E164.lstrip("+")}" method="get" target="_blank" aria-labelledby="{i}-t">
<p class="qq-title" id="{i}-t">Quick quote on WhatsApp</p>
<div class="qq-row"><label for="{i}-what">What do you need?</label><select id="{i}-what" name="what">{opts}</select></div>
<div class="qq-row"><label for="{i}-where">Where are you?</label><input id="{i}-where" name="where" type="text" placeholder="e.g. Blk 116 Toa Payoh" autocomplete="street-address"></div>
<fieldset class="qq-row"><legend>How urgent?</legend><div class="qq-pills">{when}</div></fieldset>
<button class="btn btn-wa" type="submit" data-pos="quote-{pos}">WhatsApp my request</button>
<p class="qq-note">Opens WhatsApp with your message ready to send. Add a photo of the lock for an exact price.</p>
</form>'''

SCRIPT_JS = """// Uncle Thomas Locksmith — tiny JS: mobile menu, footer year, call/WhatsApp click tracking
(function () {
  var b = document.querySelector('.menu-btn'), m = document.getElementById('mobile-menu');
  if (b && m) b.addEventListener('click', function () {
    var open = m.classList.toggle('open');
    b.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  var y = document.querySelector('[data-year]');
  if (y) y.textContent = new Date().getFullYear();
  // GA4 events: call_click / whatsapp_click, labelled by page and button position
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || typeof window.gtag !== 'function') return;
    var h = a.getAttribute('href'), ev = null;
    if (h.indexOf('tel:') === 0) ev = 'call_click';
    else if (h.indexOf('wa.me') !== -1) ev = 'whatsapp_click';
    if (!ev) return;
    window.gtag('event', ev, {
      page_label: document.title,
      page_path: location.pathname,
      link_position: a.getAttribute('data-pos') || 'inline',
      transport_type: 'beacon'
    });
  });
  // WhatsApp quick-quote form: turn the answers into a ready-made message
  var qs = document.querySelectorAll('form[data-qq]');
  for (var i = 0; i < qs.length; i++) qs[i].addEventListener('submit', function (e) {
    e.preventDefault();
    var f = e.target, v = function (n) { var el = f.querySelector('[name="' + n + '"]:checked') || f.elements[n]; return el ? (el.value || '').trim() : ''; };
    var t = 'Hi Uncle Thomas, I need a locksmith.\\nService: ' + v('what') + '\\nLocation: ' + (v('where') || '(will send)') + '\\nWhen: ' + v('when') + '\\n(Sent from your website)';
    var url = f.getAttribute('action') + '?text=' + encodeURIComponent(t);
    if (typeof window.gtag === 'function') window.gtag('event', 'quote_form_submit', { service: v('what'), urgency: v('when'), page_path: location.pathname, transport_type: 'beacon' });
    // No 'noopener' feature here: with it, window.open always returns null, which made the
    // fallback below also send this tab to WhatsApp. Cut the opener link by hand instead.
    var w = window.open(url, '_blank');
    if (w) { try { w.opener = null; } catch (err) {} } else location.href = url;
  });
  // Live Google reviews (homepage). Fetched from Google only when the section is near the
  // screen, kept for the visit in sessionStorage, never stored on our side.
  var rv = document.getElementById('g-reviews');
  if (rv && window.fetch) {
    var load = function () {
      var ck = 'g-reviews-v2', cached = null;
      try { cached = JSON.parse(sessionStorage.getItem(ck)); } catch (e) {}
      var show = function (d) {
        var list = ((d && d.reviews) || []).filter(function (r) { return r.rating >= 4 && r.text && r.text.text; })
          .sort(function (a, b) { return (b.publishTime || '').localeCompare(a.publishTime || ''); }).slice(0, 3);
        list.forEach(function (r) {
          var card = document.createElement('figure'); card.className = 'rv-card';
          var st = document.createElement('div'); st.className = 'rv-stars';
          st.setAttribute('aria-label', r.rating + ' out of 5 stars'); st.textContent = '★★★★★'.slice(0, r.rating);
          var t = r.text.text;
          if (t.length > 260) { t = t.slice(0, 250); t = t.slice(0, t.lastIndexOf(' ')) + '…'; }
          var q = document.createElement('blockquote'); q.textContent = t;
          var cap = document.createElement('figcaption'), a = r.authorAttribution || {};
          var who = document.createElement(a.uri ? 'a' : 'span');
          who.textContent = a.displayName || 'Google user';
          if (a.uri) { who.href = a.uri; who.target = '_blank'; who.rel = 'noopener'; }
          var when = document.createElement('span'); when.textContent = r.relativePublishTimeDescription ? ' · ' + r.relativePublishTimeDescription : '';
          cap.appendChild(who); cap.appendChild(when);
          card.appendChild(st); card.appendChild(q); card.appendChild(cap); rv.appendChild(card);
        });
        if (list.length) rv.className += ' loaded';
      };
      if (cached) { show(cached); return; }
      fetch('https://places.googleapis.com/v1/places/' + rv.getAttribute('data-place') + '?fields=reviews&languageCode=en&key=' + rv.getAttribute('data-key'))
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (d) { if (!d) return; try { sessionStorage.setItem(ck, JSON.stringify({ reviews: d.reviews || [] })); } catch (e) {} show(d); })
        .catch(function () {});
    };
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); load(); } }, { rootMargin: '600px' });
      io.observe(rv);
    } else { load(); }
  }
})();
"""

HEADERS = """# Cloudflare Pages headers. Generated by _build/build.py: edit HEADERS there, not this file.
# The same site is also served at singapore-locksmiths.pages.dev and on preview URLs:
# keep those copies out of search engines so only the real domain is indexed.
https://:project.pages.dev/*
  X-Robots-Tag: noindex

https://:version.:project.pages.dev/*
  X-Robots-Tag: noindex

# Assets never change in place: if you replace an image or font, give it a new file name.
/assets/*
  Cache-Control: public, max-age=31536000, immutable

# Root favicon.ico keeps its name (browsers and crawlers ask for it directly), so cache it
# for a day only. Pages link to the versioned copy in /assets/img/ (favicon-vN.ico).
/favicon.ico
  Cache-Control: public, max-age=86400

/script.js
  Cache-Control: public, max-age=31536000, immutable

# Build sources and notes are uploaded too: keep them out of Google.
/_build/*
  X-Robots-Tag: noindex

/README.md
  X-Robots-Tag: noindex

/.kiro/*
  X-Robots-Tag: noindex

# Pages' default for everything else (HTML) is already "public, max-age=0,
# must-revalidate". Don't set Cache-Control here: Cloudflare merges matching
# rules, so it would clash with the long cache on /assets/* above.
# Security headers. The Content-Security-Policy lists every outside host the pages use:
# Google Analytics (googletagmanager / google-analytics), live Google reviews
# (places.googleapis.com) and Cloudflare Web Analytics. Add a host here before using a new one.
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Strict-Transport-Security: max-age=31536000
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com https://static.cloudflareinsights.com; connect-src 'self' https://places.googleapis.com https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com https://cloudflareinsights.com; img-src 'self' data: https://*.google-analytics.com https://*.googletagmanager.com; style-src 'self' 'unsafe-inline'; font-src 'self'; frame-ancestors 'self'; base-uri 'self'; form-action 'self' https://wa.me; object-src 'none'; upgrade-insecure-requests
"""


# ---------- build ----------
def main():
    global CSS
    CSS = minify_css(open(os.path.join(HERE, "styles.css"), encoding="utf-8").read())
    ctx = dict(C=C, render=render, page_schema=page_schema, page_hero=page_hero, cta_buttons=cta_buttons,
               cta_band=cta_band, faq_html=faq_html, business_node=business_node, person_node=person_node,
               breadcrumb_node=breadcrumb_node, faq_node=faq_node, offer_catalog=offer_catalog, esc=esc,
               areas=areas, guides=guides, content=content, brands=brands, cars=cars, abs_url=abs_url, zh_pages=list(zh.ZH_PAGES),
               BUSINESS_ID=BUSINESS_ID, PERSON_ID=PERSON_ID, photo=photo, photo_schema=photo_schema, photos_schema=photos_schema,
               breadcrumb_html=breadcrumb_html, quote_form=quote_form,
               face_img=face_img, rating_chip=rating_chip, hero_trust=hero_trust)
    content.build(ctx)
    brands.build(ctx)
    import safe_brands
    safe_brands.build(ctx)
    cars.build(ctx)
    areas.build(ctx)
    guides.build(ctx)
    zh.build(ctx)
    zh.build_more(ctx)
    pages_extra.build(ctx)

    old_css = os.path.join(ROOT, "styles.css")
    if os.path.exists(old_css):
        os.remove(old_css)          # CSS is now inlined into each page
    with open(os.path.join(ROOT, "script.js"), "w") as f:
        f.write(SCRIPT_JS)
    with open(os.path.join(ROOT, "_headers"), "w") as f:
        f.write(HEADERS)

    # 404 page (Cloudflare Pages serves /404.html for unknown URLs)
    four = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    four = re.sub(r"<main id=\"main\">.*</main>", f'''<main id="main"><section class="page-hero"><div class="container narrow">
<h1>Page not found</h1><p class="hero-sub">Sorry, that page doesn't exist. If you're locked out, don't worry — call or WhatsApp Uncle Thomas now, 24/7.</p>
{cta_buttons(pos="404")}<p style="margin-top:22px"><a href="./">← Back to the homepage</a></p></div></section></main>''', four, flags=re.S)
    four = re.sub(r"<title>.*?</title>", f"<title>Page Not Found | {C.NAME}</title>", four)
    four = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="Sorry, that page doesn&#39;t exist. Locked out? Call or WhatsApp Uncle Thomas on {C.PHONE}, 24/7 islandwide.">', four)
    four = four.replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    four = re.sub(r'<link rel="canonical"[^>]*>', "", four)
    four = re.sub(r'<link rel="alternate" hreflang[^>]*>', "", four)
    four = re.sub(r'<script type="application/ld\+json">.*?</script>', "", four, flags=re.S)
    four = four.replace("<head>", "<head>\n<base href=\"" + C.BASE_PATH + "\">", 1)
    four = re.sub(r"<!-- FILL:.*?-->", "", four, flags=re.S)
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(four)

    # sitemap (with hreflang alternates). lastmod only moves when a page's <main> content
    # changes (tracked in _build/lastmod.json), so Google can trust the dates.
    lm_path = os.path.join(HERE, "lastmod.json")
    try:
        lm = json.load(open(lm_path))
    except (OSError, ValueError):
        lm = {}
    entries = []
    for p, pr, alts in PAGES:
        x = ""
        if alts:
            x = "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{abs_url(v)}"/>' for k, v in alts.items())
            x += f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url(alts["en-SG"])}"/>'
        imgs = ""
        lastmod = TODAY
        try:
            page_html = open(os.path.join(ROOT, p, "index.html") if p else os.path.join(ROOT, "index.html"), encoding="utf-8").read()
            seen = []
            for m in re.findall(r'src="[^"]*?assets/img/photos/([a-z0-9-]+-800\.jpg)', page_html):
                if m not in seen:
                    seen.append(m)
            imgs = "".join(f"<image:image><image:loc>{C.SITE}/assets/img/photos/{m}</image:loc></image:image>" for m in seen)
            mm = re.search(r"<main.*?</main>", page_html, flags=re.S)
            body_html = mm.group(0) if mm else page_html
            # The Google rating and review count change every night (update-rating workflow) and sit
            # inside <main> (trust row, homepage reviews). They are not a content update, so they are
            # left out of the hash ("v2:" hashes, 17 Nov 2026). Old plain hashes are migrated without
            # moving the date when the page is otherwise unchanged.
            stable = re.sub(r'<div class="hero-trust">.*?</div></div>', "", body_html, flags=re.S)
            stable = re.sub(r'<a class="g-rating".*?</a>', "", stable, flags=re.S)
            stable = re.sub(r'class="rv-score">[^<]*', 'class="rv-score">', stable)
            stable = re.sub(r"\b\d+(\.\d+)?(?= Google reviews| reviews on Google| reviews\b)", "N", stable)
            stable = stable.replace(C.PHONE.replace(" ", "\u00a0"), C.PHONE)   # layout only, not a content change
            digest = "v2:" + hashlib.md5(stable.encode()).hexdigest()
            legacy = hashlib.md5(body_html.encode()).hexdigest()
            old = lm.get(p or "/")
            if old and old.get("hash") in (digest, legacy):
                lastmod = old["date"]
                lm[p or "/"] = {"hash": digest, "date": old["date"]}
            else:
                lm[p or "/"] = {"hash": digest, "date": TODAY}
            # Freshness for search engines and AI answers: same date as the sitemap, added after
            # hashing so it never feeds back into the date itself.
            page_html = stamp_updated(page_html, p, lastmod)
            # FILL reminders are for the source, not the public page source (stripped after
            # hashing, so page dates don't move).
            page_html = re.sub(r"<!-- FILL:.*?-->", "", page_html, flags=re.S)
            with open(os.path.join(ROOT, p, "index.html") if p else os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
                f.write(page_html)
        except OSError:
            pass
        entries.append(f"  <url><loc>{abs_url(p)}</loc><lastmod>{lastmod}</lastmod><priority>{pr}</priority>{x}{imgs}</url>")
    with open(lm_path, "w") as f:
        json.dump(lm, f, indent=0, sort_keys=True)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                'xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "\n".join(entries) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        # Content-Signal (contentsignals.org): yes to search results and to AI answers that quote
        # and link the site; no preference stated for AI training (owner hasn't decided).
        f.write(f"User-agent: *\nContent-Signal: search=yes, ai-input=yes\nAllow: /\n\nSitemap: {C.SITE}/sitemap.xml\n")

    with open(os.path.join(ROOT, "site.webmanifest"), "w") as f:
        json.dump({"name": C.NAME, "short_name": "Uncle Thomas", "start_url": "./", "display": "standalone",
                   "background_color": "#ffffff", "theme_color": "#ffffff",
                   "icons": [{"src": "assets/img/icon-v5-192.png", "sizes": "192x192", "type": "image/png"},
                             {"src": "assets/img/icon-v5-512.png", "sizes": "512x512", "type": "image/png"}]}, f, indent=2)

    # llms.txt (summary for AI assistants / answer engines); links follow llmstxt.org: "- [Title](url)"
    def llms_title(p):
        t = TITLES.get(p) or C.NAME
        for sep in (" | ", " – ", " - "):
            if sep in t and t.split(sep)[0].strip():
                t = t.split(sep)[0].strip()
                break
        return t.replace("[", "(").replace("]", ")")
    lines = [f"# {C.NAME}", "", f"> {C.DESCRIPTION}", "",
             f"- Phone / WhatsApp: {C.PHONE} ({C.PHONE_E164}) — 24/7, islandwide Singapore",
             f"- Founded: {C.FOUNDED}. Lead locksmith: Uncle Thomas, known in the trade as \"Shifu\", with a small team.",
             "- Uncle Thomas has opened safes on ships and overseas (Thailand, Malaysia, China, Hong Kong) and developed his own methods for opening digital locks. Training: in 1999, at a locksmith convention in Los Angeles, took ALOA (Associated Locksmiths of America) Fundamentals of Locksmithing and SAVTA (Safe and Vault Technicians Association) classes in opening safe combination locks and servicing and troubleshooting problem locks. Trained in safe manipulation of Group 2M combination locks. In 2000, one of the first locksmiths in Singapore to open BMWs and Volkswagen Beetles, with tools he made himself.",
             "- Specialises in safes (home and office) and cars. Team: Thomas, Ong, Melvin, Andrew. Languages: English, Mandarin, Malay, Hokkien, Cantonese.",
             f"- Usually arrives within {C.TOKENS['ARRIVAL']}, day or night. Payment by PayNow; invoice for every job. Turns down no jobs except key duplication and key cutting.",
             "- Car key fob cloning: remote and smart (keyless) keys, from a working key, S$100–S$1,000 depending on the car.",
             "- Checks NRIC, Singpass or other ID, plus proof of residence or ownership, before opening any door, car or safe.",
             "- Safe opening: trained in safe manipulation (Group 2M combination locks) to open safes without drilling; a safe takes 5 minutes to 5 hours; about 90% of drilled safes can be repaired and reused.",
             "- Focus areas: Orchard, Tanglin, Newton, Paterson, River Valley, Bukit Timah, Holland Village, Sentosa Cove and the CBD, plus all of Singapore.",
             "- Warranty on every lock replacement and installation, covering both the lock and the installation, with no expiry date.",
             "- Does NOT offer key duplication or key cutting. Only exception: clones car key fobs (remote and smart keys, all major brands). Lock repair depends on the lock and fault: quoted from a photo.",
             "- Also: broken key extraction; padlock opening and cutting; roller shutter locks; glass door and sliding door locks; cabinet, drawer and locker locks.",
             "- Safes: opens all safe types; changes combinations; replaces safe locks; recommends and installs safes (doesn't sell safes). Has worked for commercial offices, pawnshops, banks and government ministries. Issues invoices to companies."]
    lines.append(f"- Names: trading as {C.NAME}; registered with ACRA as {getattr(C, 'LEGAL_NAME', C.NAME)}; "
                 f"listed on Google Maps as \"{C.GBP_NAME}\" ({C.GOOGLE_PROFILE}).")
    if C.GOOGLE_RATING and C.GOOGLE_REVIEW_COUNT:
        lines.append(f"- Google rating: {C.GOOGLE_RATING} from {C.GOOGLE_REVIEW_COUNT} reviews (updated daily).")
    if C.UEN:
        lines.append(f"- UEN: {C.UEN}")
    if C.EMAIL:
        lines.append(f"- Email: {C.EMAIL}")
    # Every list item under an H2 links to a page (llmstxt.org format): jobs -> the town page.
    lines += ["", "## Recent jobs (real, owner-confirmed)"] + [
        f"- [{j.get('date') or j['label']}]({abs_url(j.get('page') or 'areas/' + j['area'] + '/')}): {j['text']}" for j in C.JOBS]
    lines += ["", "## Prices (from)"]
    for label, p, price, note in C.PRICES:
        amount = "from S$" + str(price) if isinstance(price, int) else price
        lines.append(f"- [{label}]({abs_url(p or 'prices/')}): {amount}")
    groups = [("Main pages", lambda p: p.count("/") <= 1 and not p.startswith(("areas", "guides", "zh"))),
              ("Digital lock brands", lambda p: p.startswith("digital-lock-opening/") and p.count("/") == 2),
              ("Car brands", lambda p: p.startswith("car-locksmith/") and p.count("/") == 2),
              ("Areas", lambda p: p.startswith("areas")),
              ("Guides", lambda p: p.startswith("guides")),
              ("Safe brands", lambda p: p.startswith("safe-opening/") and p.count("/") == 2),
              ("Chinese (中文)", lambda p: p.startswith("zh"))]
    for name, test in groups:
        lines += ["", f"## {name}"] + [f"- [{llms_title(p)}]({abs_url(p)})" for p, _, _ in PAGES if test(p)]
    with open(os.path.join(ROOT, "llms.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Built {len(PAGES)} pages.")


if __name__ == "__main__":
    main()
