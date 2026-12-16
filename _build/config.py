"""
Business facts used across the whole site. Edit here, then run:
    python3 _build/build.py

Anything set to None (or an empty list) is HIDDEN on the live site until you
fill it in — so customers never see placeholders. Search this file for
"FILL" to see everything still waiting for real information.
"""
from urllib.parse import quote

# ---- Domain -------------------------------------------------------------
# The live domain (no trailing slash). Canonical URLs, sitemap and
# structured data all use this. Hosted on Cloudflare Pages; www. redirects
# here via a Cloudflare redirect rule.
SITE = "https://singapore-locksmiths.com"
# Path the site is served from (only used by the 404 page).
BASE_PATH = "/"

# Bump this after changing script.js so browsers fetch the new file.
ASSET_VERSION = "3"

# ---- Business -----------------------------------------------------------
NAME = "Uncle Thomas Locksmith"
SLOGAN = "Unlocking your needs since 1998"
FOUNDED = 1998
YEARS = 2026 - FOUNDED            # shown as "28 years" etc.
PHONE = "9224 9224"
PHONE_E164 = "+6592249224"
WA_MESSAGE = "Hi Uncle Thomas, I need a locksmith. My location is: ___ . Lock type/photo: ___"
WA_LINK = "https://wa.me/6592249224?text=" + quote(WA_MESSAGE)
WA_MESSAGE_ZH = "你好 Uncle Thomas，我需要锁匠。我的位置：___ 。锁的类型/照片：___"
WA_LINK_ZH = "https://wa.me/6592249224?text=" + quote(WA_MESSAGE_ZH)

# Business email (owner, 17 Nov 2026): shown quietly in the footer and on Contact, for corporate enquiries.
EMAIL = "thomaslocksmith@hotmail.com"
# FILL: full Google Maps URL of the business profile
#   (Google Maps → your business → Share → Copy link, or the https://www.google.com/maps/place/... URL).
#   Until filled, the short share link below is used.
GOOGLE_MAPS_URL = "https://maps.google.com/?cid=4145225534861484330"
GOOGLE_SHARE_LINK = "https://share.google/pcY4Ywtr5iTrQpRfk"
GOOGLE_PROFILE = GOOGLE_MAPS_URL or GOOGLE_SHARE_LINK
# The name the Google Business Profile shows (it differs from the trading name, so say so
# on the site and in llms.txt: it helps Google and AI assistants tie the two together).
GBP_NAME = "Thomas Locksmith"   # renamed on Google from "Singapore Locksmith" (seen 10 Nov 2026)
# Google Place ID (matched to the CID above on 27 Oct 2026) and the direct "write a review" link.
PLACE_ID = "ChIJW1IOQGYX2jERKiFMX6nMhjk"
GOOGLE_REVIEW_URL = "https://search.google.com/local/writereview?placeid=" + PLACE_ID
# Browser key for the live Google reviews on the homepage. Public by design: Google only
# accepts it from singapore-locksmiths.com and only for Places / Maps JavaScript.
# (The private server key for the nightly rating update lives in GitHub secrets.)
GOOGLE_BROWSER_KEY = "AIzaSyCUNm-S2hDRP6pABYF1hCNOqgVpN6_wgbI"
# ACRA registration (sole proprietorship, registered 21 Feb 1998). Shown in the footer + schema.
UEN = "52862311K"
LEGAL_NAME = "Thomas Locksmith"
# Other names customers and listings know the business by (Google Business Profile = GBP_NAME).
ALT_NAMES = ["Thomas Locksmith"]
# FILL: Google Analytics 4 Measurement ID (e.g. "G-ABC123XYZ"). None = analytics off.
GA4_ID = "G-DSL14WM5HH"

# Add Facebook / Instagram / Carousell / directory profile URLs here as you create them.
FACEBOOK_URL = "https://www.facebook.com/thomaslocksmith/"   # confirmed 17 Nov 2026
SAME_AS = [GOOGLE_PROFILE, FACEBOOK_URL]
LANGUAGES = ["English", "Mandarin", "Malay", "Hokkien", "Cantonese"]   # confirmed by owner 31 Oct 2026 ("all languages")
TEAM = ["Thomas", "Ong", "Melvin", "Andrew"]   # confirmed 31 Oct 2026
PAYMENT = "PayNow"   # confirmed 31 Oct 2026

# Title style for homepage + service pages:
#   "KEEP PRICE"           -> "24/7 Locksmith Singapore from S$80 | Uncle Thomas Since 1998"
#   "LEAD WITH EXPERIENCE" -> "24/7 Locksmith Singapore | Since 1998 · US-Trained Safesmith"
TITLE_STYLE = "KEEP PRICE"

DESCRIPTION = ("24/7 emergency locksmith in Singapore since 1998, led by Uncle Thomas, who trained in the USA with ALOA and SAVTA. "
               "Door lockouts, digital lock opening and installation, safe opening, car lockouts, lock and "
               "letterbox replacement, islandwide.")

DIGITAL_LOCK_BRANDS = ["Samsung", "Zigbang", "Yale", "Philips", "Igloohome", "Kaadas", "Solity", "Gateman", "Häfele",
                       "Aqara", "Xiaomi", "Lenovo", "Schlage", "Eufy", "Tapo", "Prism+", "Ezviz", "Lockly", "Yew",
                       "Epic", "Milre", "Dessmann", "Lockin", "Zeus", "Kaiser+", "Starke"]
# Digital / smart lock brands that get their own page at /digital-lock-opening/<brand>/
BRAND_PAGES = ["Samsung", "Zigbang", "Yale", "Philips", "Igloohome", "Gateman", "Kaadas", "Solity", "Häfele", "Schlage",
               "Aqara", "Xiaomi", "Lenovo", "Eufy", "Tapo", "Prism+", "Ezviz", "Lockly", "Yew"]

# Car brands. Owner: Uncle Thomas opens and clones fobs for all makes EXCEPT Tesla — so Tesla is never listed.
# CAR_BRAND_PAGES get their own page at /car-locksmith/<brand>/ (content in _build/cars.py).
CAR_BRAND_PAGES = ["BYD", "Toyota", "Honda", "Mercedes-Benz", "BMW", "Audi", "Volkswagen", "Mazda", "Lexus",
                   "Land Rover", "Hyundai", "Kia", "Nissan", "Porsche", "Volvo", "Mitsubishi", "Subaru",
                   "MG", "Mini", "Skoda", "Peugeot", "Suzuki"]
CAR_BRANDS_MORE = ["Ford", "Jaguar", "Jeep", "Renault",
                   "Citroën", "Opel", "Infiniti", "Alfa Romeo", "Maserati", "Bentley", "Ferrari", "Lamborghini",
                   "Rolls-Royce", "Chevrolet", "Cupra", "Polestar"]

# Real jobs per brand, shown as "Recent job" on that brand's page (car or lock).
# FILL over time with REAL jobs only, e.g. "Kaadas": ["Oct 2026, Punggol: gate lock batteries flat, opened in 20 minutes."]
BRAND_JOBS = {}   # filled from JOBS below

# Safe brands mentioned on the safe opening page (Uncle Thomas opens all makes).
SAFE_BRANDS = ["Yale", "SentrySafe", "Phoenix", "Honeywell", "Godrej", "Diplomat", "Eagle", "Bumil", "Booil", "Chubb",
               "Burg-Wächter", "Glory", "Uchida", "Lion", "Gunnebo", "Kokuyo", "Kaba", "Sargent & Greenleaf"]
# Safe brands without their own page (mentioned on the safe opening hub).
SAFE_BRANDS_MORE = ["Savco", "Safewell", "Nikawa", "Kokuyo", "Lion", "Glory", "Gunnebo", "Kaba", "Sargent & Greenleaf"]

# ---- Google rating ------------------------------------------------------
# Shown on the homepage first screen. _build/rating.json (written daily by the
# "Update Google rating" GitHub Action) overrides these when it exists.
# FILL: current Google rating (e.g. 4.6) and review count (e.g. 34). None = badge hidden.
GOOGLE_RATING = 4.6
GOOGLE_REVIEW_COUNT = 34
try:
    import json as _json, os as _os
    _rf = _os.path.join(_os.path.dirname(__file__), "rating.json")
    if _os.path.exists(_rf):
        _r = _json.load(open(_rf))
        GOOGLE_RATING = _r.get("rating") or GOOGLE_RATING
        GOOGLE_REVIEW_COUNT = _r.get("count") or GOOGLE_REVIEW_COUNT
except Exception:
    pass

# ---- Reviews ------------------------------------------------------------
# FILL: up to 3 REAL Google reviews. The reviews section stays hidden until at
# least one is added. Copy them word for word (shorten with "…" if needed).
# Example:
#   dict(text="Locked out at 2am and he came quickly…", name="Sarah", estate="Tampines", month="Oct 2026"),
REVIEWS = [
]

# ---- Photos -------------------------------------------------------------
# FILL: real photos. Put the original JPG/PNG in assets/photos/ and write the
# file name below. The build makes fast WebP versions automatically and the
# photo appears on the site. None = slot hidden.
PHOTOS = {
    # key: (file name or None, alt text, caption) — or a LIST of those for a 2-column grid.
    # Files live in assets/photos/ (already edited: straightened, colour-corrected, 4:5 crop).
    "hero":       ("uncle-thomas-safe-dial-hero.jpg", "Uncle Thomas, Singapore safesmith, wearing a mask and turning the combination dial of a stainless steel safe with a dial tool", "Uncle Thomas working the combination dial of a safe"),
    # Head-and-shoulders portrait (owner confirmed it's Uncle Thomas, 13 Nov 2026). The round
    # avatar crops of it live in assets/img/uncle-thomas-face-v3-*.
    "about_headshot": ("uncle-thomas-portrait.jpg", "Portrait of Uncle Thomas, Singapore locksmith and safesmith since 1998", "Uncle Thomas"),
    "about_portrait": ("uncle-thomas-safesmith-combination-safe.jpg", "Uncle Thomas, Singapore locksmith and safesmith, opening a combination lock on an office safe cabinet", "Uncle Thomas at work on a combination safe"),
    "about_van":  ("locksmith-fitting-new-door-lock-hdb.jpg", "Locksmith from Uncle Thomas's team fitting a new lock to a main door, with the floor covered to protect the home", "Our team fitting a new main door lock, floor covered first"),
    "about_tools": ("uncle-thomas-opening-office-safe.jpg", "Uncle Thomas working the dial of a combination lock on a filing safe", "Uncle Thomas working the dial of a combination safe"),
    # Homepage "Recent jobs" gallery
    "home_work": [
        ('yale-padlock-opened-not-cut.jpg', 'Yale padlock hanging open on a black metal gate, its steel shackle whole and not cut', 'The Yale padlock, open and not cut (near Lucky View)'),
        ('mercedes-benz-door-lock-opening.jpg', 'Locksmith tool in the door lock of a blue Mercedes-Benz, with the handle cover off', 'Working on the door lock of a blue Mercedes-Benz (near Lucky View)'),
        ('itoki-burglar-safe-opened.jpg', 'Grey Itoki burglar safe with two combination dials, its door standing open', 'Itoki burglar safe with two dials, door open (Orchard)'),
        ('car-lockout-condo-carpark.jpg', "Uncle Thomas kneeling beside a dark car in a Woodlands carpark, opening the locked driver's door without damage", 'Uncle Thomas opening a locked car door (Woodlands)'),
        ("uncle-thomas-opening-office-safe.jpg", "Uncle Thomas working the dial of a combination lock on a filing safe", "Uncle Thomas working the dial of a combination safe"),
        ('orchard-room-door-lock-replacement.jpg', 'Uncle Thomas fitting a new stainless steel knob lockset to a bedroom door in an Orchard apartment', 'Fitting a new lockset after a bedroom door lock cracked (Orchard)'),
        ("bumil-safe-new-keypad-after.jpg", "Bumil home safe with a new electronic keypad lock fitted", "New keypad fitted to a home safe"),
        ("digital-lock-installation-after.jpg", "Slim black digital door lock with camera installed on a wooden door", "Digital lock installed"),
        ("hdb-door-lock-replacement-after.jpg", "New stainless steel lever handle and lock plate fitted on a wooden main door in Singapore", "Main door lock replaced"),
    ],
    "emergency-locksmith/":       [('orchard-locked-room-door-before.jpg', 'Uncle Thomas arriving at a locked white room door on Orchard Road', 'Arriving at the locked room door (Orchard Road, Nov 2026)'), ('orchard-room-door-open-under-a-minute.jpg', 'The same white room door swung open, with Uncle Thomas stepping into the room', 'Under a minute later: door open, no damage'), ('orchard-broken-door-knob-removal.jpg', 'Uncle Thomas removing a worn-out brass door knob that broke and locked a resident out of her room', 'Removing a worn-out knob that broke and locked a resident out (Orchard)'), ('orchard-room-door-lock-replacement.jpg', 'Uncle Thomas fitting a new stainless steel knob lockset to a bedroom door in an Orchard apartment', 'Fitting a new lockset after a bedroom door lock cracked (Orchard)')],
    "areas/woodlands/":           [('car-lockout-condo-carpark.jpg', "Uncle Thomas kneeling beside a dark car in a Woodlands carpark, opening the locked driver's door without damage", 'Uncle Thomas opening a locked car door (Woodlands)')],
    # Places below confirmed by the owner, 12 Dec 2026 (Lucky View and Bayshore are in Bedok, Dakota and Old Airport Road by Geylang).
    "areas/cbd-orchard/": [
        ('orchard-locked-room-door-before.jpg', 'Uncle Thomas arriving at a locked white room door on Orchard Road', 'Arriving at the locked room door (Orchard Road, Nov 2026)'),
        ('orchard-room-door-open-under-a-minute.jpg', 'The same white room door swung open, with Uncle Thomas stepping into the room', 'Under a minute later: door open, no damage'),
        ('orchard-room-door-lock-replacement.jpg', 'Uncle Thomas fitting a new stainless steel knob lockset to a bedroom door in an Orchard apartment', 'Fitting a new lockset after a bedroom door lock cracked (Orchard)'),
        ('orchard-broken-door-knob-removal.jpg', 'Uncle Thomas removing a worn-out brass door knob that broke and locked a resident out of her room', 'Removing a worn-out knob that broke and locked a resident out (Orchard)'),
        ('cbd-bumil-keypad-safe-override-lock.jpg', 'Uncle Thomas opening a Bumil electronic safe, with a pick set in its override key lock', 'Opening a Bumil keypad safe through its override lock (CBD)'),
        ('cbd-metal-gate-opened.jpg', 'Black metal gate swung open, showing the bolt of its surface-mounted gate lock', 'Metal gate opened, lock still working (CBD)'),
        ('itoki-burglar-safe-opened.jpg', 'Grey Itoki burglar safe with two combination dials, its door standing open', 'Itoki burglar safe with two dials, door open (Orchard)'),
        ('keyed-lever-handle-door.jpg', 'Brushed steel lever handle with the keyhole in the handle, on a wood-grain door', 'Lever handle with the keyhole in the handle (Orchard)'),
        ('eagle-dial-safe-home.jpg', 'White Eagle home safe with a black dial, key lock and lever handle', 'Eagle home safe with a dial and key (Orchard)'),
    ],
    "areas/geylang/": [
        ('lever-handle-mortise-lock-door.jpg', 'Steel lever handle and mortise lock on the edge of an open wooden door', 'Lever handle and mortise lock on a wooden door (Dakota)'),
        ('safeguard-home-safe-dial.jpg', 'Safeguard home safe with a key lock and a worn combination dial', 'Safeguard home safe with a key and dial (Geylang)'),
        ('samsung-digital-lock-handle.jpg', 'Black Samsung digital lock with a fingerprint reader and lever handle on a wood-grain door', 'Samsung digital lock with a handle (Geylang)'),
        ('lever-handle-thumbturn-plate.jpg', 'Steel lever handle and thumb-turn on a long plate, on a dark wooden door', 'Lever handle and thumb-turn on a long plate (near Old Airport Road)'),
    ],
    "areas/bedok/": [
        ('yale-padlock-opened-not-cut.jpg', 'Yale padlock hanging open on a black metal gate, its steel shackle whole and not cut', 'The Yale padlock, open and not cut (near Lucky View)'),
        ('mercedes-benz-door-lock-opening.jpg', 'Locksmith tool in the door lock of a blue Mercedes-Benz, with the handle cover off', 'Working on the door lock of a blue Mercedes-Benz (near Lucky View)'),
        ('samsung-round-digital-deadbolt.jpg', 'Round Samsung digital lock with its keypad lit, on a wood-grain door', 'Round Samsung digital lock, keypad lit (Bedok)'),
        ('sunny-combination-safe.jpg', 'Older Sunny safe with a combination dial, key lock and wood-look handle strip', 'Older Sunny safe with a dial and key (Bayshore)'),
    ],
    "areas/tampines/": ('lever-handle-wooden-door.jpg', 'Flat steel lever handle above a round key cylinder on a wooden door', 'Lever handle with a separate key cylinder (Changi)'),
    "areas/punggol/": ('bumil-dial-safe-home.jpg', 'Bumil home safe with a combination dial, key lock and pull handle', 'Bumil home safe with a combination dial (Punggol)'),
    "areas/bishan/":              ('bishan-room-door-knob-lock-opened.jpg', 'Stainless steel knob lockset on a dark wooden room door, opened, in Bishan', 'Room door knob lock, opened (Bishan, Nov 2026)'),
    "areas/serangoon/": [
        ('serangoon-lever-door-lock-cylinder.jpg', 'Brushed steel lever handle with a key cylinder on a wooden door in Serangoon', 'The lever-handle lock that took about 30 minutes (Serangoon)'),
        ('serangoon-lever-lock-key.jpg', 'Silver key for the lever-handle lock, on a white counter', 'The key for that Serangoon lever lock'),
        ('lever-handle-timber-door.jpg', 'Round-bar steel lever handle and key cylinder on a timber door', 'Lever handle and key cylinder on a timber door (Serangoon)'),
        ('diplomat-keypad-safe.jpg', 'Grey Diplomat safe with a key lock, sliding keypad cover and pull handle', 'Diplomat safe with a key lock and keypad (Serangoon)'),
        ('sentrysafe-keypad-home-safe.jpg', 'SentrySafe home safe with a keypad, turn knob and key slot', 'SentrySafe home safe with a keypad (Upper Serangoon)'),
    ],
    "areas/clementi/": ('smart-lock-fingerprint-keypad.jpg', 'Tall black smart lock with a camera, lit keypad and fingerprint reader on a wooden door, bolts out', 'Smart lock with a keypad and fingerprint reader (West Coast)'),
    "areas/sentosa-cove/": ('premier-deposit-safe.jpg', 'Blue-grey Premier safe on a metal stand, with a combination dial and key locks', 'Premier safe used as a donation box (Sentosa)'),
    "safe-opening/bumil/":        [('cbd-bumil-keypad-safe-override-lock.jpg', 'Uncle Thomas opening a Bumil electronic safe, with a pick set in its override key lock', 'A Bumil keypad safe we opened through its override lock (CBD, Nov 2026)'),
        ('bumil-dial-safe-home.jpg', 'Bumil home safe with a combination dial, key lock and pull handle', 'Bumil home safe with a combination dial (Punggol)')],
    "digital-lock-opening/":      ("kaadas-digital-lock-gate-and-door.jpg", "Kaadas digital locks on a black metal gate and a wooden main door in Singapore", "Kaadas digital locks on a gate and main door — we open all brands"),
    "hdb-gate-digital-lock/":     ("kaadas-digital-lock-gate-and-door.jpg", "Kaadas digital locks on a black metal gate and a wooden main door in Singapore", "A matching digital lock set on an HDB gate and main door"),
    "digital-lock-installation/": [
        ("digital-lock-installation-before.jpg", "Wooden door with drilled holes left after the old lock was removed", "Before: old lock removed, holes in the door"),
        ("digital-lock-installation-after.jpg", "Slim black digital door lock with camera installed on a wooden door", "After: new digital lock installed"),
    ],
    "safe-opening/": [
        ("uncle-thomas-opening-office-safe.jpg", "Uncle Thomas working the dial of a combination lock on a filing safe", "Uncle Thomas working the dial of a combination safe"),
        ("uncle-thomas-safe-dial-tool.jpg", "Uncle Thomas, Singapore safesmith, using a dial tool on the combination lock of a large stainless steel safe", "Uncle Thomas working the combination dial of a large safe"),
        ("bumil-safe-faulty-keypad-before.jpg", "Bumil home safe with its original electronic keypad lock", "1. The safe with its original keypad lock"),
        ("bumil-safe-opened-lock-mechanism.jpg", "Safe door with the lock panel removed, showing the bolt mechanism and wiring", "2. Lock panel off, mechanism exposed"),
        ("bumil-safe-new-keypad-after.jpg", "Bumil home safe with a new electronic keypad lock fitted", "3. New keypad lock fitted"),
        ("chubb-safe-singapore.jpg", "Older Chubb safe with a spoked handle, combination dial and key lock in a Singapore storeroom", "Older Chubb safe: combination dial plus key lock"),
        ('itoki-burglar-safe-opened.jpg', 'Grey Itoki burglar safe with two combination dials, its door standing open', 'Itoki burglar safe with two dials, door open (Orchard)'),
        ('safeguard-home-safe-dial.jpg', 'Safeguard home safe with a key lock and a worn combination dial', 'Safeguard home safe with a key and dial (Geylang)'),
    ],
    "safe-combination-change/": [
        ("bumil-safe-faulty-keypad-before.jpg", "Bumil home safe with its original electronic keypad lock, before the lock was replaced", "Before: the safe's original keypad lock had failed"),
        ("bumil-safe-new-keypad-after.jpg", "Bumil home safe with a new electronic keypad lock fitted by Uncle Thomas Locksmith", "After: new keypad lock fitted, same safe"),
    ],
    "safe-installation/": [
        ("office-safe-opening.jpg", "Tall office safe cabinet with keypad lock in a Singapore office", "An office safe cabinet with a keypad lock"),
        ("chubb-safe-singapore.jpg", "Older Chubb safe with a spoked handle, combination dial and key lock in a Singapore storeroom", "A heavier dual-lock safe: combination dial plus key"),
    ],
    "commercial-safe-services/": [
        ("uncle-thomas-safe-dial-tool.jpg", "Uncle Thomas, Singapore safesmith, using a dial tool on the combination lock of a large stainless steel safe", "Uncle Thomas working the combination dial of a large safe"),
        ("uncle-thomas-opening-office-safe.jpg", "Uncle Thomas working the dial of a combination lock on a filing safe in an office", "Uncle Thomas opening a filing safe in an office"),
    ],
    "hdb-main-door-lock-replacement/": [
        ("hdb-door-lock-replacement-before.jpg", "Damaged wooden HDB main door with the old lock removed and a splintered edge", "Before: damaged door, old lock removed"),
        ("hdb-door-lock-replacement-after.jpg", "New stainless steel lever handle and lock plate fitted on a wooden main door in Singapore", "After: new lever lock and cover plate"),
        ("locksmith-fitting-new-door-lock-hdb.jpg", "Locksmith from Uncle Thomas's team fitting a new lock to a main door, with the floor covered to protect the home", "Our team fitting a new main door lock, floor covered first"),
        ("door-lock-cover-plate-hides-old-holes.jpg", "Stainless steel cover plate and new cylinder lock on a wooden door, hiding the holes from the old lock", "A cover plate neatly hides the old lock holes"),
    ],
    "car-locksmith/": [('car-lockout-condo-carpark.jpg', "Uncle Thomas kneeling beside a dark car in a Woodlands carpark, opening the locked driver's door without damage", 'Uncle Thomas opening a locked car door (Woodlands)'),
        ('mercedes-benz-door-lock-opening.jpg', 'Locksmith tool in the door lock of a blue Mercedes-Benz, with the handle cover off', 'Working on the door lock of a blue Mercedes-Benz (near Lucky View)')],
    "car-locksmith/mercedes-benz/": [('mercedes-benz-door-lock-opening.jpg', 'Locksmith tool in the door lock of a blue Mercedes-Benz, with the handle cover off', 'Working on the door lock of a blue Mercedes-Benz (near Lucky View)'),
        ('mercedes-benz-door-open-carpark.jpg', 'Open door of a Mercedes-Benz in a carpark, with the Mercedes star lit up on the floor', 'Door open, with the Mercedes light on the carpark floor')],
    "padlock-cutting/": [('yale-padlock-opened-not-cut.jpg', 'Yale padlock hanging open on a black metal gate, its steel shackle whole and not cut', 'The Yale padlock, open and not cut (near Lucky View)'),
        ('yale-padlock-being-picked-gate.jpg', 'Yale padlock held steady on a metal gate with a tool in its keyhole', 'Working on the padlock at the gate')],
    "digital-lock-opening/samsung/": [('samsung-digital-lock-handle.jpg', 'Black Samsung digital lock with a fingerprint reader and lever handle on a wood-grain door', 'Samsung digital lock with a handle (Geylang)'),
        ('samsung-round-digital-deadbolt.jpg', 'Round Samsung digital lock with its keypad lit, on a wood-grain door', 'Round Samsung digital lock, keypad lit (Bedok)')],
    "safe-opening/sentrysafe/": ('sentrysafe-door-open.jpg', 'Black SentrySafe home safe with its door ajar and both bolts showing', 'A SentrySafe home safe, door open (Upper Serangoon)'),
    "safe-opening/eagle/": [('eagle-dial-safe-home.jpg', 'White Eagle home safe with a black dial, key lock and lever handle', 'Eagle home safe with a dial and key (Orchard)'),
        ('eagle-dial-and-key-safe.jpg', 'Cream Eagle safe with a combination dial and the key in its lock', 'An Eagle safe with a dial and key, from one of our jobs')],
    "safe-opening/diplomat/": ('diplomat-keypad-safe.jpg', 'Grey Diplomat safe with a key lock, sliding keypad cover and pull handle', 'Diplomat safe with a key lock and keypad (Serangoon)'),
    "safe-opening/premier/": ('premier-deposit-safe.jpg', 'Blue-grey Premier safe on a metal stand, with a combination dial and key locks', 'Premier safe used as a donation box (Sentosa)'),
    "safe-opening/chubb/": ('chubb-two-key-safe.jpg', 'Heavy grey Chubb safe with a three-spoke handle and two key locks', 'A heavy Chubb safe with two key locks, from one of our jobs'),
    # Broken key extraction job (owner confirmed 13 Nov 2026; place and date not given, so none stated).
    "broken-key-extraction/": [
        ("broken-key-extracted-piece.jpg", "The snapped tip of a key in a tin, next to the slim picks used to pull it out of the lock", "The snapped piece of key, out of the lock"),
        ("broken-key-lock-cylinder.jpg", "Nelon key cylinder low down on a wooden door, with the broken key cleared from the keyway", "The lock it snapped in, keyway cleared"),
    ],
    "lock-replacement/": [
        ("new-lever-lockset-room-door.jpg", "New antique-bronze lever lockset with its keys, fitted to a light wood-grain room door", "New lever lockset fitted to a room door"),
        ("hdb-door-lock-replacement-before.jpg", "Damaged wooden main door with the old lock removed and splintered edge", "Before: damaged door, old lock removed"),
        ("hdb-door-lock-replacement-after.jpg", "New stainless steel lever handle and lock plate fitted on a wooden main door in Singapore", "After: new lever lock and cover plate"),
        ("rim-lock-replacement-before.jpg", "Old rusted rim lock on a white wooden door", "Before: old rusted rim lock"),
        ("rim-lock-replacement-after.jpg", "New rim lock with brass latch fitted to a white panelled door", "After: new rim lock fitted"),
        ("locksmith-fitting-new-door-lock-hdb.jpg", "Locksmith from Uncle Thomas's team fitting a new lock to a main door, with the floor covered to protect the home", "Our team fitting a new main door lock, floor covered first"),
        ("door-lock-cover-plate-hides-old-holes.jpg", "Stainless steel cover plate and new cylinder lock on a wooden door, hiding the holes from the old lock", "After: a cover plate neatly hides the old lock holes"),
    ],
    "letterbox-lock-replacement/": [
        ("hdb-letterbox-lock-replacement.jpg", "Key in a new lock on a stainless steel letterbox in Singapore", "Letterbox lock replaced"),
        ("digital-letterbox-lock.jpg", "Digital keypad lock fitted to a stainless steel condo letterbox", "Keyless digital letterbox lock"),
    ],
    "commercial-locksmith/": [
        ("uncle-thomas-safesmith-combination-safe.jpg", "Uncle Thomas, Singapore locksmith and safesmith, opening a combination lock on an office safe cabinet", "Uncle Thomas at work on a combination safe"),
        ("office-safe-opening.jpg", "Tall office safe cabinet with keypad lock in a Singapore office", "Office safe cabinet"),
    ],
}

# ---- Recent jobs per town ------------------------------------------------
# FILL: real job notes, e.g. "toa-payoh": ["Oct 2026 — HDB main door lockout at Lorong 4, opened damage-free"]
# A town's "Recent jobs" section stays hidden until it has at least one entry.
# Real jobs confirmed by the owner. One list; area, service and brand pages are filled from it.
# area = areas slug, service = service page path, brand = car or lock brand page name, or "safe:<Brand>" for a safe brand page (optional).
# date and area are optional: leave them out when the owner hasn't given them (never guess), and give a label instead.
JOBS = [
    dict(area="bedok", page="padlock-cutting/", label="Yale padlock opened without cutting, near Lucky View", link="Read the story",
         text="Most of the locksmiths the customer called said the padlock on her gate had to be cut. Uncle Thomas told her he could open it, and he did."),
    dict(service="car-locksmith/", brand="Mercedes-Benz", area="bedok", page="car-locksmith/mercedes-benz/", label="Blue Mercedes-Benz, carpark near Lucky View", link="More on Mercedes-Benz",
         text="Uncle Thomas worked through the door lock and got the door open."),
    # 16 jobs below: places, photos and stories confirmed by Leong, 12 Dec 2026 (dates not given, so none stated).
    dict(area="sentosa-cove", brand="safe:Premier", label="Donation box safe, Sentosa",
         text="A place of worship uses a Premier safe as its donation box, and the key was lost with donations still inside. Uncle Thomas opened it, then riveted a new plate over the front so it could go straight back into use."),
    dict(area="geylang", service="emergency-locksmith/", label="Child locked in a room, near Old Airport Road",
         text="A child turned the thumb-turn and got locked in. Uncle Thomas opened the door from outside while a parent kept the child calm."),
    dict(area="serangoon", brand="safe:Diplomat", label="Diplomat safe, Serangoon",
         text="The keypad had stopped responding, even with new batteries. Uncle Thomas laid newspaper over the parquet floor, opened the safe, took off the inside panel and replaced the faulty part."),
    dict(area="cbd-orchard", service="safe-opening/", label="Itoki safe with two dials, Orchard",
         text="An office had lost one of the two combinations, and one code isn't enough on this safe. Uncle Thomas got the door open, checked both locks and set new codes."),
    dict(area="cbd-orchard", brand="safe:Eagle", label="Eagle safe, Orchard",
         text="The owner was sure the combination was right, but the handle wouldn't turn. Uncle Thomas drilled one small hole, opened the door and repaired the lock so the safe could be used again."),
    dict(area="bedok", service="safe-opening/", label="Older Sunny safe, Bayshore",
         text="It had belonged to the customer's late father, and nobody knew the combination. Uncle Thomas opened it with the family there."),
    dict(area="geylang", service="safe-opening/", label="Safeguard safe, Geylang",
         text="The owner had the key, but the old combination no longer worked and the dial face had worn away. Uncle Thomas found the combination by feel and opened the safe without drilling."),
    dict(area="punggol", brand="safe:Bumil", label="Bumil dial safe, Punggol",
         text="The key was lost. Uncle Thomas removed the key lock and got the door open, and the family kept their safe with a new lock fitted."),
    dict(area="serangoon", brand="safe:SentrySafe", label="SentrySafe, Upper Serangoon",
         text="The batteries had died and the override key was missing. Uncle Thomas opened this small home safe through its key slot, so it still works."),
    dict(area="bedok", brand="Samsung", label="Round Samsung digital lock, Bedok",
         text="The batteries went flat with the owner outside, and this model has no keyhole on its keypad. Uncle Thomas powered it from outside and the keypad lit up again."),
    dict(area="geylang", brand="Samsung", label="Samsung digital lock with handle, Geylang",
         text="The fingerprint reader had stopped working and the owner had forgotten the PIN. Uncle Thomas opened the door without damaging the lock, then helped set a new PIN."),
    dict(area="clementi", service="digital-lock-installation/", label="Smart lock installed, West Coast",
         text="The owner had bought the smart lock online and needed someone to fit it. The team installed it beside the existing pull handle and tested the bolts with the door open."),
    dict(area="geylang", service="emergency-locksmith/", label="Bedroom lockout, Dakota",
         text="The bedroom door shut by itself with the key inside. Uncle Thomas opened it in a few minutes, with no marks on the door or the lock."),
    dict(area="tampines", service="lock-replacement/", label="Jammed latch, Changi",
         text="The key turned, but the door stayed shut because the latch had jammed. Uncle Thomas freed it and replaced the worn part."),
    dict(area="cbd-orchard", service="commercial-locksmith/", label="Office door, Orchard",
         text="A staff member had locked the office keys inside. Uncle Thomas picked the lock in the handle, and the same keys still work."),
    dict(area="serangoon", service="lock-replacement/", label="Lock changed for a landlord, Serangoon",
         text="A tenant had moved out without returning the keys. Uncle Thomas changed only the key cylinder and kept the handle, which cost the landlord less."),
    dict(date="Nov 2026", area="serangoon", service="emergency-locksmith/",
         text="Serangoon: a lever-handle door whose key cylinder put up a real fight. One of the tougher openings this month: Uncle Thomas stayed on it for about 30 minutes of patient work, and the lock came open without being broken."),
    dict(date="Nov 2026", area="bishan", service="emergency-locksmith/",
         text="Bishan: a room door shut and locked on its stainless knob lockset. A routine opening for Uncle Thomas, sorted in one short visit."),
    dict(date="Nov 2026", area="cbd-orchard", service="safe-opening/", brand="safe:Bumil",
         text="CBD: a Bumil electronic keypad safe that refused to open. Uncle Thomas opened it through its override key lock, so the safe itself was left intact."),
    dict(date="Nov 2026", area="cbd-orchard", service="emergency-locksmith/",
         text="CBD: a black metal gate held shut by a surface-mounted gate lock. Uncle Thomas opened it the usual way, and the lock still throws its bolt as it should."),
    dict(date="Nov 2026", area="cbd-orchard", service="emergency-locksmith/",
         text="Orchard Road: a painter was locked out of a room. Uncle Thomas had the door open in under a minute, without damaging the door or the lock."),
    dict(date="Nov 2026", area="woodlands", service="safe-opening/",
         text="Woodlands: an elderly couple could no longer open their small, unbranded home safe. Uncle Thomas opened it for them on the spot."),
    dict(date="Nov 2026", area="toa-payoh", service="commercial-locksmith/",
         text="Toa Payoh: opened a locked factory door fitted with a Nelon lock, for a business client."),
    dict(date="Nov 2026", area="cbd-orchard", service="lock-replacement/",
         text="Orchard Road: a cracked bedroom door lock left the resident locked out of her room. Uncle Thomas removed the broken lock and fitted a new lockset in the same visit."),
    dict(date="Oct 2026", area="cbd-orchard", service="emergency-locksmith/",
         text="Orchard Road: a worn-out door knob broke and locked the resident out of her room in the evening. Uncle Thomas removed the broken knob and had her back in within 2 minutes."),
    dict(date="Oct 2026", area="punggol", service="car-locksmith/", brand="Nissan",
         text="Punggol: Nissan car lockout. Arrived within 15 minutes and opened the door in under 2 minutes."),
]
RECENT_JOBS, SERVICE_JOBS = {}, {}
for _j in JOBS:
    _line = f'{_j["date"]}, {_j["text"]}' if _j.get("date") else f'{_j["label"]}: {_j["text"]}'
    _html = _line if _j.get("date") else f'<strong>{_j["label"]}</strong> {_j["text"]}'   # title on its own line in job lists
    if _j.get("area"):
        RECENT_JOBS.setdefault(_j["area"], []).append(_html + (f' <a href="~/{_j["page"]}">{_j["link"]} →</a>' if _j.get("link") else ""))
    if _j.get("service"):
        SERVICE_JOBS.setdefault(_j["service"], []).append(_html)
    if _j.get("brand"):
        BRAND_JOBS.setdefault(_j["brand"], []).append(_line)


# ---- Prices -------------------------------------------------------------
# (label, page path or None, "from" price in S$ (int) or text, short note)
# FILL / CONFIRM: Uncle Thomas must be willing to honour every "from" price.
PRICES = [
    ("Home / office lockout (9am–6pm)", "emergency-locksmith/", 70, "Damage-free entry where possible"),
    ("Lockout after hours, weekends & public holidays", "emergency-locksmith/", 90, "24/7, islandwide"),
    ("Digital lock emergency opening", "digital-lock-opening/", 150, "All brands"),
    ("Digital lock installation (labour)", "digital-lock-installation/", 150, "Lock supplied by you or us"),
    ("Car lockout (non-destructive)", "car-locksmith/", 80, "All makes and models"),
    ("Car key fob cloning (spare key)", "car-key-duplicate/", "S$100–S$1,000", "Remote and smart keys; depends on the car, call to enquire"),
    ("Main door / gate lock replacement (supply + install)", "lock-replacement/", 100, "Warranty included"),
    ("Letterbox lock replacement", "letterbox-lock-replacement/", 60, "HDB & condo letterboxes"),
    ("Safe opening", "safe-opening/", 120, "All safe types; exact price confirmed from photos"),
]
# One consistent framing for schema priceRange: the lowest "from" price.
LOWEST_PRICE = min(p[2] for p in PRICES if isinstance(p[2], int))
PRICE_RANGE = f"From S${LOWEST_PRICE}"


# Brand names said with a vowel sound take "an" ("an Audi", "an MG"). Eufy ("yoo-fee"),
# Honda, Häfele and Honeywell keep "a".
AN_BRANDS = {"Audi", "MG", "Aqara", "Ezviz", "Igloohome", "Eagle", "Uchida"}


def a_(name):
    """'a Yale' / 'an Audi': the right article before a brand name."""
    return ("an " if name in AN_BRANDS else "a ") + name


def price(path):
    """'from' price for a page path, e.g. price('car-locksmith/') -> 'S$100'; None if quoted."""
    for label, p, pr, note in PRICES:
        if p == path and isinstance(pr, int):
            return f"S${pr}"
    return None


TOKENS = {
    "PHONE": PHONE,
    "YEARS": str(YEARS),
    "FOUNDED": str(FOUNDED),
    "P_LOCKOUT": "S$70",
    "P_AFTERHOURS": "S$90",
    "P_DIGITAL_OPEN": "S$150",
    "P_DIGITAL_INSTALL": "S$150",
    "P_CAR": "S$80",
    "P_REPLACE": "S$100",
    "P_LETTERBOX": "S$60",
    "P_FOB": "S$100–S$1,000",
    "P_SAFE": "S$120",
    "ARRIVAL": "25–30 minutes",
    "P_LOWEST": f"S${LOWEST_PRICE}",
    # Owner, 16 Dec 2026 (replaces the old no-expiry warranty). Always keep "up to".
    # Titles, meta descriptions, badges and zh.py say it by hand: change those too.
    "WARRANTY_NAME": "1-to-1 exchange warranty of up to 2 years",
    "WARRANTY_FULL": "If a lock we install turns out to be faulty, we'll swap it 1-to-1, for up to 2 years.",
    "UEN": UEN or "",
}
