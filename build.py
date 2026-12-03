#!/usr/bin/env python3
"""Static site generator for keeganricerealtor.com. Run: python3 build.py  -> ./dist"""
import json, os, shutil, html, datetime, re
from urllib.parse import quote

SITE = "https://keeganricerealtor.com"
BPS = "https://krice.badgerpeabodysmith.com"
CONTACT = BPS + "/contact/"
SIGNUP = BPS + "/myaccount/get.php"
SEARCH_ALL = BPS + "/results/?filters=1"
TODAY = datetime.date.today().isoformat()
OUT = "dist"

def search(*towns):
    q = "&".join("locations%5B%5D=" + quote(quote(f"33||||city|{t}", safe=""), safe="") for t in towns)
    return (f"{BPS}/results/?aid=065300103&newsearch=1&newsearchresults=1&{q}"
            "&status_types%5B%5D=sale&status_types%5B%5D=comingsoon&property_category%5B%5D=residential&sort_by=15")

AGENT = {
    "name": "Keegan Rice", "phone": "(603) 348-7261", "tel": "+16033487261",
    "email": "keeganr@badgerpeabodysmith.com", "office": "(603) 823-5700",
    "license": "072031",
}
SAME_AS = [
    BPS + "/",
    "https://loopnet.ca/commercial-real-estate-brokers/profile/keegan-rice/mb12vxjb",
    "https://www.northlightglobalpropertymedia.com/",
]

AREAS = [
  {
    "slug": "loon-mountain-lincoln-woodstock",
    "nav": "Loon Mountain · Lincoln · Woodstock",
    "title": "Loon Mountain, Lincoln & Woodstock NH Real Estate",
    "h1": "Loon Mountain, Lincoln & North Woodstock real estate",
    "desc": "Buying or selling near Loon Mountain? Keegan Rice, REALTOR® with Badger Peabody & Smith Realty, grew up in North Woodstock and helps buyers and sellers with ski condos, mountain homes and short-term rentals in Lincoln and Woodstock, NH.",
    "img": "mountain",
    "towns": ["Lincoln", "Woodstock"],
    "intro": [
      "Lincoln and Woodstock sit at the southern gateway to Franconia Notch, where I-93 meets the Kancamagus Highway. Loon Mountain anchors Lincoln, and the village of North Woodstock — where I was born and raised in my family's inn and brewery — sits just down the road along the Pemigewasset River.",
      "This is the part of the White Mountains I know best, from the condo associations near Loon to the riverfront and village homes in North Woodstock and the quieter roads toward Thornton and Campton.",
    ],
    "points": [
      ("Ski condos & townhomes", "Association rules, rental policies, fees and reserves vary widely from one complex to the next. I review the documents with you before you commit."),
      ("Mountain & river homes", "Private wells, septic systems, driveways and winter access matter as much as the view. I help you scope the right inspections from the start."),
      ("Short-term rental buyers", "If rental income is part of the plan, we check current town rules and association bylaws first, then look at realistic seasonality. I also underwrite investor deals."),
      ("Sellers", "Listings get full professional media: twilight, aerial, floor plans and 3D tours. That matters in a market where most buyers first see your home on a phone from out of state."),
    ],
    "faq": [
      ("Do you work with buyers looking for a ski home near Loon Mountain?", "Yes. I help buyers compare condos, townhomes and single-family homes in Lincoln, Woodstock and nearby towns, including reviewing association documents and rental rules before an offer."),
      ("Can I search all homes for sale in Lincoln and Woodstock?", "Yes — the search buttons on this page open a live MLS search on my Badger Peabody & Smith Realty site, filtered to these towns."),
      ("Do you help with short-term rental investments?", "Yes. I look at town regulations, association bylaws and realistic seasonality with you, and I can underwrite the numbers for investor purchases."),
    ],
  },
  {
    "slug": "franconia-sugar-hill-bethlehem-cannon-mountain",
    "nav": "Franconia · Sugar Hill · Bethlehem · Cannon",
    "title": "Franconia, Sugar Hill, Bethlehem & Cannon Mountain NH Real Estate",
    "h1": "Franconia, Sugar Hill, Bethlehem & Cannon Mountain real estate",
    "desc": "Homes, land and historic properties in Franconia, Sugar Hill and Bethlehem, NH, near Cannon Mountain and Franconia Notch. Keegan Rice, REALTOR® with Badger Peabody & Smith Realty's Franconia office.",
    "img": "twilight",
    "towns": ["Franconia", "Sugar Hill", "Bethlehem"],
    "intro": [
      "Franconia, Sugar Hill and Bethlehem sit on the north side of Franconia Notch, minutes from Cannon Mountain and its aerial tramway in Franconia Notch State Park. The Badger Peabody & Smith Realty office I work from is on Main Street in Franconia.",
      "These towns offer historic village homes, farmhouses and log homes on acreage, along with land with mountain views. I've lived and sold here, and I've handled everything from in-town Bethlehem homes to multi-parcel rural properties.",
    ],
    "points": [
      ("Historic & antique homes", "Older homes reward a careful look at foundations, systems and past renovations. I bring that lens to every showing and inspection."),
      ("Land & acreage", "Surveys, frontage, current-use status, wetlands and buildability shape value more than acreage alone. I walk the land with you and pull the records."),
      ("Near Cannon & the Notch", "Ski access, trailheads and year-round road access are part of the value. We price them in honestly."),
      ("Sellers", "Rural and historic properties need storytelling: aerials with property lines, twilight, floor plans, and a clear account of the land."),
    ],
    "faq": [
      ("Is your office near Cannon Mountain?", "Yes. I'm with Badger Peabody & Smith Realty at 383 Main Street in Franconia, a few minutes from Cannon Mountain and Franconia Notch State Park."),
      ("Do you sell land and acreage in Sugar Hill and Bethlehem?", "Yes. I regularly work with land and rural properties and help buyers and sellers sort out surveys, frontage, current use and buildability."),
      ("How do I see what's for sale in Franconia, Sugar Hill and Bethlehem?", "Use the search buttons on this page; they open a live MLS search on my Badger Peabody & Smith Realty site filtered to these towns."),
    ],
  },
  {
    "slug": "littleton",
    "nav": "Littleton",
    "title": "Littleton NH Real Estate | Homes, Commercial & Investment",
    "h1": "Littleton, NH real estate",
    "desc": "Homes, multi-family, commercial and land in Littleton, NH. Keegan Rice, REALTOR® with Badger Peabody & Smith Realty, works with residential buyers and sellers, landlords and commercial clients in Littleton.",
    "img": "colonial",
    "towns": ["Littleton"],
    "intro": [
      "Littleton is the North Country's main hub: a walkable Main Street along the Ammonoosuc River, I-93 access, and a mix of in-town neighborhoods, newer construction and rural land on the edges of town.",
      "I work on all of it here — single-family homes, new construction, land, and commercial leases and sales downtown.",
    ],
    "points": [
      ("In-town homes", "Walkable neighborhoods close to Main Street, with very different price points from one street to the next."),
      ("Commercial & mixed-use", "Leases and sales of downtown and highway-corridor buildings, structured clearly for landlords, tenants and buyers."),
      ("Land & new construction", "Building lots and newer homes on the edges of town. We look at utilities, access and costs before you commit."),
      ("Investors", "Multi-family and income property underwriting with real numbers, not guesses."),
    ],
    "faq": [
      ("Do you handle commercial real estate in Littleton?", "Yes. I represent landlords, tenants, buyers and sellers on commercial leases and sales, in addition to residential work."),
      ("Can I search Littleton homes for sale?", "Yes — the search buttons on this page open a live MLS search on my Badger Peabody & Smith Realty site filtered to Littleton."),
    ],
  },
  {
    "slug": "lakes-region",
    "nav": "Lakes Region",
    "title": "Lakes Region NH Real Estate | Meredith, Laconia, Gilford & More",
    "h1": "Lakes Region real estate",
    "desc": "Waterfront and lake-area homes in New Hampshire's Lakes Region — Meredith, Center Harbor, Holderness, Laconia, Gilford, Moultonborough and Wolfeboro. Keegan Rice, REALTOR® with Badger Peabody & Smith Realty.",
    "img": "lakes",
    "towns": ["Meredith", "Center Harbor", "Holderness", "Laconia", "Gilford", "Moultonborough", "Wolfeboro"],
    "intro": [
      "New Hampshire's Lakes Region centers on Lake Winnipesaukee, the state's largest lake, with Squam and Newfound lakes close by. It covers year-round communities, second homes and some of the most sought-after waterfront in New England.",
      "I work with buyers and sellers around Meredith, Center Harbor, Holderness, Laconia, Gilford, Moultonborough and Wolfeboro, including waterfront and lake-access properties.",
    ],
    "points": [
      ("Waterfront due diligence", "Frontage, docks, shoreland rules and septic requirements all affect value and what you can build. We check them early."),
      ("Lake-access & view homes", "Deeded access, association rights and beach rules vary. I read the documents so you know exactly what you are buying."),
      ("Second homes", "Seasonal use, rental potential and carrying costs. We look at the full picture before you buy."),
      ("Sellers", "Waterfront listings need aerials that show the shoreline, frontage and setting — produced in-house for my listings."),
    ],
    "faq": [
      ("Do you sell waterfront homes in the Lakes Region?", "Yes. I work with buyers and sellers of waterfront and lake-access properties around Winnipesaukee, Squam and Newfound, and help sort out frontage, shoreland rules and septic requirements."),
      ("Which Lakes Region towns do you cover?", "Meredith, Center Harbor, Holderness, Laconia, Gilford, Moultonborough, Wolfeboro and surrounding towns."),
    ],
  },
  {
    "slug": "concord",
    "nav": "Concord",
    "title": "Concord NH Real Estate | Concord, Bow, Hopkinton & Nearby",
    "h1": "Concord, NH real estate",
    "desc": "Homes for sale in Concord, NH and nearby towns including Bow, Hopkinton, Pembroke and Loudon. Keegan Rice, REALTOR® with Badger Peabody & Smith Realty, lives in Concord.",
    "img": "pond",
    "towns": ["Concord", "Bow", "Hopkinton", "Pembroke", "Loudon"],
    "intro": [
      "Concord is home — I live here now, and I work with buyers and sellers in the capital city and the towns around it, including Bow, Hopkinton, Pembroke and Loudon.",
      "Concord sits where I-93, I-89 and I-393 meet. It's a natural base for anyone who wants city services with the Lakes Region and the White Mountains within easy reach.",
    ],
    "points": [
      ("Buyers relocating to Concord", "Neighborhoods, commutes and town-by-town differences, explained by someone who just made the move."),
      ("Moving between regions", "Many clients sell up north and buy near Concord, or the reverse. I cover both ends."),
      ("Sellers", "The same professional media package I use on mountain and lake listings."),
      ("Investors", "Multi-family and income property analysis."),
    ],
    "faq": [
      ("Do you work in Concord, NH?", "Yes. I live in Concord and work with buyers and sellers in Concord and nearby towns such as Bow, Hopkinton, Pembroke and Loudon."),
    ],
  },
]


MARKET_PERIOD = "December 1, 2025 – November 30, 2026"
MARKET_SOURCE = ("Based on information from PrimeMLS, Inc. for closed residential sales (single-family, condominium and mobile home) "
  "from " + MARKET_PERIOD + ". Excludes timeshare and fractional-ownership interests and sales under $50,000. "
  "Compiled by Keegan Rice, Badger Peabody & Smith Realty. Deemed reliable but not guaranteed.")
MARKET = {
  "loon-mountain-lincoln-woodstock": {"label":"Lincoln & Woodstock","sales":241,"median":540000,"ppsf":355,"dom":"44","stl":"97.2%","atlist":"28%","towns":[("Lincoln",143,595000),("Woodstock",98,499000)]},
  "franconia-sugar-hill-bethlehem-cannon-mountain": {"label":"Franconia, Sugar Hill & Bethlehem","sales":77,"median":450000,"ppsf":246,"dom":"22","stl":"97.5%","atlist":"38%","towns":[("Franconia",22,712500),("Sugar Hill",13,680000),("Bethlehem",42,381750)]},
  "littleton": {"label":"Littleton","sales":60,"median":351500,"ppsf":216,"dom":"16.5","stl":"99.2%","atlist":"45%","towns":[("Littleton",60,351500)]},
  "lakes-region": {"label":"Lakes Region","sales":977,"median":585000,"ppsf":317,"dom":"22","stl":"98.3%","atlist":"41%","towns":[("Meredith",147,717000),("Center Harbor",20,610000),("Holderness",38,582500),("Laconia",356,447500),("Gilford",172,542000),("Moultonborough",116,750000),("Wolfeboro",128,687500)]},
  "concord": {"label":"Concord area","sales":832,"median":450000,"ppsf":272,"dom":"11","stl":"100.0%","atlist":"64%","towns":[("Concord",496,409950),("Bow",107,650000),("Hopkinton",78,475000),("Pembroke",97,480000),("Loudon",54,525000)]},
}

def market_html(slug):
    m = MARKET.get(slug)
    if not m: return ""
    tiles = [("Closed sales", f"{m['sales']:,}"), ("Median sale price", f"${m['median']:,}"), ("Median price / sq ft", f"${m['ppsf']}"),
             ("Median days on market", m['dom']), ("Median sale-to-list", m['stl']), ("Sold at or above list", m['atlist'])]
    t = "".join(f'<div class="tile"><span class="tv">{v}</span><span class="tl">{l}</span></div>' for l, v in tiles)
    rows = "".join(f"<tr><td>{e(n)}</td><td>{c:,}</td><td>${p:,}</td></tr>" for n, c, p in m["towns"]) if len(m["towns"]) > 1 else ""
    tbl = f'<table class="mkt"><thead><tr><th>Town</th><th>Sales</th><th>Median price</th></tr></thead><tbody>{rows}</tbody></table>' if rows else ""
    return f"""<section class="wrap snapshot"><p class="eyebrow dark">Market snapshot · last 12 months</p><h2>{e(m['label'])} by the numbers</h2>
<div class="tiles">{t}</div>{tbl}
<p class="src">{e(MARKET_SOURCE)} <a href="/blog/12-month-market-update-december-2026/">Read the full 12-month update</a>.</p></section>"""

REVIEWS = [
  ("I could not have chosen a better agent than Keegan. Selling my property was an emotional journey for me and he handled the process with so much kindness and respect. Keegan kept me informed each step along the process. He made the process as seamless as possible for me and all went so smoothly. I can’t thank him enough for his help throughout the sale of my home.", "Cary T."),
  ("Keegan was amazing to work with, incredibly responsive, proactive and knowledgeable. He gave us confidence from the start and made the buying process easy, bringing a calm and steady approach. We can't recommend him enough to anyone looking for help buying or selling a house.", "Eric T."),
  ("Keegan is amazing! He is creative, intelligent and always has a great sense of humor. He’s easy to work with and shows no pretense. He’s incredibly engaged, communicative and always keeps us up-to-date in an incredibly timely fashion.", "Dina S."),
  ("I had the pleasure of working with Keegan Rice on the sale of a couple of my buildings, and I couldn't be happier with the experience. From start to finish, Keegan was professional, knowledgeable, and always available to answer my questions. He made the entire process smooth and stress-free while keeping me informed every step of the way. His dedication, attention to detail, and commitment to getting the best outcome truly stood out.", "Edward T."),
  ("Andy Smith, is an amazing Realtor®. He is very knowledgeable in the sales and negotiating process and has assisted me through multiple transactions. Keegan Rice likewise is very educated in the real estate market, he has successfully closed 5 transactions for me in 5 years. I am very satisfied with Badger Peabody & Smith Realty.", "Harold T."),
  ("Great experience, Keegan is very knowledgeable and professional with each detail of the process. Thank you.", "Mary T."),
  ("Keegan and Missy are excellent Realtors®, they go above and beyond.", "Client"),
  ("I would recommend Badger Peabody & Smith Realty because of Keegan Rice.", "Martha C."),
]

def load_posts():
    posts = []
    for fn in sorted(os.listdir("posts")):
        if not fn.endswith(".json"): continue
        p = json.load(open(os.path.join("posts", fn)))
        posts.append(p)
    posts.sort(key=lambda p: p["date"], reverse=True)
    return [p for p in posts if p["date"] <= TODAY]

e = html.escape

def head(title, desc, path, extra_ld=None, img="hero"):
    url = SITE + path
    ld = [agent_ld()]
    if extra_ld: ld += extra_ld
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/{img}.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="US-NH">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Hanken+Grotesk:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{json.dumps(ld if len(ld)>1 else ld[0], ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap nav-in">
  <a class="brand" href="/"><span class="b-name">Keegan Rice</span><span class="b-sub">REALTOR® · Badger Peabody &amp; Smith Realty</span></a>
  <nav aria-label="Main"><a href="/#areas">Areas</a><a href="/about/">About</a><a href="/reviews/">Reviews</a><a href="/blog/">Blog</a><a class="btn sm" href="{SEARCH_ALL}">Search homes</a></nav>
</div></header>
<main id="main">
"""

def foot():
    return f"""</main>
<footer><div class="wrap foot-grid">
  <div><a href="https://www.badgerpeabodysmith.com/"><img src="/img/bps-logo-white.png" alt="Badger Peabody &amp; Smith Realty" width="200" height="91"></a></div>
  <div><p class="f-name">Keegan Rice, REALTOR®</p>
  <p>Sales Associate, Badger Peabody &amp; Smith Realty<br>383 Main Street, PO Box 789, Franconia, NH 03580<br>
  Cell <a href="tel:{AGENT['tel']}">{AGENT['phone']}</a> · Office <a href="tel:+16038235700">{AGENT['office']}</a><br>
  <a href="mailto:{AGENT['email']}">{AGENT['email']}</a> · NH License #{AGENT['license']}</p></div>
  <div><p class="f-name">Explore</p><p>{"<br>".join(f'<a href="/{a["slug"]}/">{e(a["nav"])}</a>' for a in AREAS)}<br><a href="{SEARCH_ALL}">Search all homes</a></p></div>
</div>
<div class="wrap legal"><p>All real estate services are provided through Badger Peabody &amp; Smith Realty. Listing searches on this site open on Keegan's Badger Peabody &amp; Smith Realty website; listing information is deemed reliable but not guaranteed. Listing photography and media are produced by Northlight Global Property Media LLC, a company owned by Keegan Rice. REALTOR® is a registered collective membership mark of the National Association of REALTORS®. Equal Housing Opportunity.</p>
<p>© {datetime.date.today().year} Keegan Rice</p></div>
</footer>
</body></html>"""

def agent_ld():
    return {
      "@context": "https://schema.org", "@type": "RealEstateAgent", "@id": SITE + "/#keegan",
      "name": "Keegan Rice, REALTOR®", "alternateName": "Keegan Rice",
      "url": SITE + "/", "image": SITE + "/img/keegan-rice.webp",
      "telephone": "+1-603-348-7261", "email": AGENT["email"],
      "description": "Keegan Rice is a REALTOR® and Sales Associate with Badger Peabody & Smith Realty serving the White Mountains along the I-93 corridor, the Lakes Region and Concord, New Hampshire — residential, land, commercial and hospitality real estate.",
      "parentOrganization": {"@type": "RealEstateAgent", "name": "Badger Peabody & Smith Realty", "url": "https://www.badgerpeabodysmith.com/"},
      "address": {"@type": "PostalAddress", "streetAddress": "383 Main Street", "addressLocality": "Franconia", "addressRegion": "NH", "postalCode": "03580", "addressCountry": "US"},
      "areaServed": [{"@type": "City", "name": f"{t}, NH"} for a in AREAS for t in a["towns"]] + [{"@type": "Place", "name": "White Mountains, NH"}, {"@type": "Place", "name": "Lakes Region, NH"}, {"@type": "Place", "name": "Loon Mountain, Lincoln, NH"}, {"@type": "Place", "name": "Cannon Mountain, Franconia, NH"}],
      "knowsAbout": ["Residential real estate", "Ski homes and condominiums", "Waterfront property", "Land and acreage", "Commercial real estate", "Hospitality properties", "Short-term rental investment", "Investor underwriting"],
      "sameAs": SAME_AS,
    }

def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def faq_html(faq):
    return '<section class="faq wrap"><h2>Questions buyers and sellers ask</h2>' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq) + "</section>"

def cta_band(towns_label=None, url=SEARCH_ALL):
    lbl = f"Search homes in {towns_label}" if towns_label else "Search all homes"
    return f"""<section class="band"><div class="wrap band-in">
<div><h2>Ready when you are.</h2><p>Live MLS search, saved searches and new-listing alerts through Badger Peabody &amp; Smith Realty.</p></div>
<div class="band-btns"><a class="btn" href="{url}">{e(lbl)}</a><a class="btn ghost" href="{CONTACT}">Contact Keegan</a><a class="btn ghost" href="{SIGNUP}">Get listing alerts</a></div>
</div></section>"""

def write(path, content):
    full = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

def page_home(posts):
    faq = [
      ("Who is Keegan Rice?", "Keegan Rice is a REALTOR® and Sales Associate with Badger Peabody & Smith Realty (NH License #072031). He grew up in his family's inn and brewery in North Woodstock, holds degrees from the University of New Hampshire, and now lives in Concord."),
      ("What areas does Keegan Rice serve?", "The White Mountains along the I-93 corridor, including Loon Mountain, Lincoln, Woodstock, Franconia, Sugar Hill, Bethlehem, Cannon Mountain and Littleton; the Lakes Region; and Concord and nearby towns."),
      ("What kinds of real estate does Keegan handle?", "Residential homes and condos, ski and second homes, waterfront, land and acreage, and commercial and hospitality properties, including investor underwriting."),
      ("How do I search homes for sale with Keegan?", "Use any Search button on this site. It opens a live MLS search on Keegan's Badger Peabody & Smith Realty website, where you can save searches and get new-listing alerts."),
      ("What makes Keegan's listing marketing different?", "Every listing gets professional media — interiors, aerials with property lines, twilight images, floor plans and 3D tours — produced in-house through Northlight Global Property Media, a company Keegan owns."),
    ]
    cards = "".join(f"""<a class="area-card" href="/{a['slug']}/"><img src="/img/{a['img']}.webp" alt="" loading="lazy"><span>{e(a['nav'])}</span></a>""" for a in AREAS)
    revs = "".join(f'<blockquote><p>“{e(q)}”</p><cite>— {e(n)}</cite></blockquote>' for q, n in REVIEWS[:3])
    blog = "".join(f'<a class="post-card" href="/blog/{p["slug"]}/"><span class="date">{p["date_h"]}</span><h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p></a>' for p in posts[:3])
    body = f"""
<section class="hero" style="background-image:linear-gradient(180deg,rgba(28,36,16,.55),rgba(28,36,16,.75)),url('/img/hero.webp')">
 <div class="wrap hero-in">
  <p class="eyebrow">White Mountains · Lakes Region · Concord</p>
  <h1>New Hampshire real estate, done with local roots and great marketing.</h1>
  <p class="lede">I'm Keegan Rice, a REALTOR® with Badger Peabody &amp; Smith Realty. I grew up in North Woodstock, now live in Concord, and help buyers and sellers from Loon and Cannon to the lakes.</p>
  <div class="hero-btns"><a class="btn" href="{SEARCH_ALL}">Search homes</a><a class="btn ghost" href="{CONTACT}">Talk with Keegan</a></div>
 </div>
</section>
<section class="wrap areas" id="areas">
 <h2>Where I work</h2>
 <p class="sub">Local guides with live search for each area.</p>
 <div class="area-grid">{cards}</div>
</section>
<section class="split wrap">
 <img src="/img/keegan-rice.webp" alt="Keegan Rice, REALTOR®" class="portrait" width="392" height="382">
 <div><h2>Raised on a small New Hampshire business.</h2>
 <p>I was born and raised in my family's inn and brewery in North Woodstock. Customer service and community were the business model, and I bring the same values to real estate.</p>
 <p>I hold dual degrees from the University of New Hampshire in Tourism Planning &amp; Development and Restaurant Management. I work across residential, land, commercial and hospitality property, from first homes to complex investor deals.</p>
 <a class="btn" href="/about/">More about Keegan</a></div>
</section>
<section class="media wrap">
 <div><h2>Every listing gets the full media treatment.</h2>
 <p>My listings get perfectly exposed interiors, FAA Part 107 aerials with property lines, twilight images, floor plans and Zillow 3D tours. It's all produced in-house, so your home looks its best online, where nearly every buyer sees it first.</p>
 <p class="fine">Media produced by <a href="https://www.northlightglobalpropertymedia.com/">Northlight Global Property Media LLC</a>, a company owned by Keegan.</p></div>
 <img src="/img/twilight.webp" alt="Twilight exterior photograph of a modern New Hampshire home" loading="lazy">
</section>
<section class="reviews wrap"><h2>What clients say</h2><div class="rev-grid">{revs}</div><a class="btn ghost dark" href="/reviews/">Read more reviews</a></section>
{('<section class="wrap blog-teaser"><h2>From the blog</h2><div class="post-grid">'+blog+'</div></section>') if posts else ''}
{faq_html(faq)}
{cta_band()}
"""
    write("/", head("Keegan Rice, REALTOR® | White Mountains, Lakes Region & Concord NH Real Estate",
        "Keegan Rice, REALTOR® with Badger Peabody & Smith Realty — homes, ski properties, waterfront, land and commercial real estate in Lincoln, Loon Mountain, Franconia, Cannon, Littleton, the Lakes Region and Concord, NH.",
        "/", [faq_ld(faq)]) + body + foot())

def page_area(a, posts):
    label = a["nav"].replace(" · ", ", ")
    url = search(*a["towns"])
    pts = "".join(f'<div class="pt"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in a["points"])
    town_links = " · ".join(f'<a href="{search(t)}">{e(t)}</a>' for t in a["towns"])
    others = "".join(f'<a href="/{o["slug"]}/">{e(o["nav"])}</a>' for o in AREAS if o is not a)
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": a["nav"], "item": f"{SITE}/{a['slug']}/"}]}
    body = f"""
<section class="hero short" style="background-image:linear-gradient(180deg,rgba(28,36,16,.5),rgba(28,36,16,.78)),url('/img/{a['img']}.webp')">
 <div class="wrap hero-in"><p class="eyebrow"><a href="/">Home</a> / Areas</p><h1>{e(a['h1'])}</h1>
 <div class="hero-btns"><a class="btn" href="{url}">Search {e(label)} homes</a><a class="btn ghost" href="{CONTACT}">Talk with Keegan</a></div></div>
</section>
<section class="wrap prose">{''.join(f'<p>{e(p)}</p>' for p in a['intro'])}
<p class="towns">Live search by town: {town_links}</p></section>
{market_html(a['slug'])}
<section class="wrap points"><h2>How I help here</h2><div class="pt-grid">{pts}</div></section>
{faq_html(a['faq'])}
{cta_band(label, url)}
<section class="wrap more"><h2>Other areas</h2><div class="chips">{others}</div></section>
"""
    write(f"/{a['slug']}/", head(a["title"] + " | Keegan Rice, REALTOR®", a["desc"], f"/{a['slug']}/", [faq_ld(a['faq']), crumbs], a["img"]) + body + foot())

def page_about():
    body = f"""
<section class="wrap prose top">
<p class="eyebrow dark">About</p><h1>Keegan Rice, REALTOR®</h1>
<img src="/img/keegan-rice.webp" alt="Keegan Rice" class="portrait right" width="392" height="382">
<p>I am incredibly grateful for the opportunity to showcase the beauty of the White Mountains on a daily basis and to inspire clients with the aspirational lifestyle for which Northern New Hampshire is known.</p>
<p>I was born and raised in my family’s inn and brewery in North Woodstock, where I had a firsthand opportunity to experience — and help facilitate — the growth of a small New Hampshire business from the ground up. A strong commitment to customer service and a deep focus on community development were the cornerstones of that business, and I now apply those values to my real estate career.</p>
<p>I pride myself on unique, creative, property-specific marketing strategies, paired with consistent, transparent communication. I hold dual degrees from the University of New Hampshire in Tourism Planning and Development and Restaurant Management, which makes real estate — and especially hospitality and resort-area property — a natural extension of my background.</p>
<p>My work spans residential, land, commercial and hospitality real estate, including investor underwriting and complex, multi-party transactions. I'm a Sales Associate with Badger Peabody &amp; Smith Realty, working from the Franconia office, and I now live in Concord.</p>
<p>Outside of work you'll find me traveling for food, playing golf, coaching skiing at the local high school, woodworking, and wading in the Pemigewasset River.</p>
<h2>Credentials</h2>
<ul><li>REALTOR®, member of the National Association of REALTORS®</li><li>Sales Associate, Badger Peabody &amp; Smith Realty — NH License #{AGENT['license']}</li><li>FAA Part 107 remote pilot (drone)</li><li>B.S. degrees, University of New Hampshire</li></ul>
<h2>Find me elsewhere</h2>
<ul><li><a href="{BPS}/">Badger Peabody &amp; Smith Realty agent site</a></li><li><a href="https://loopnet.ca/commercial-real-estate-brokers/profile/keegan-rice/mb12vxjb">LoopNet (commercial)</a></li><li><a href="https://www.northlightglobalpropertymedia.com/">Northlight Global Property Media</a></li></ul>
</section>
{cta_band()}
"""
    person = {"@context": "https://schema.org", "@type": "Person", "@id": SITE + "/about/#person", "name": "Keegan Rice",
              "jobTitle": "REALTOR®, Sales Associate", "worksFor": {"@type": "RealEstateAgent", "name": "Badger Peabody & Smith Realty"},
              "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of New Hampshire"}, "homeLocation": {"@type": "City", "name": "Concord, NH"},
              "url": SITE + "/about/", "image": SITE + "/img/keegan-rice.webp", "sameAs": SAME_AS}
    write("/about/", head("About Keegan Rice, REALTOR® | Badger Peabody & Smith Realty", "Keegan Rice grew up in his family's inn and brewery in North Woodstock, NH, holds UNH degrees in tourism and restaurant management, and is a REALTOR® with Badger Peabody & Smith Realty.", "/about/", [person]) + body + foot())

def page_reviews():
    revs = "".join(f'<blockquote><p>“{e(q)}”</p><cite>— {e(n)}</cite></blockquote>' for q, n in REVIEWS)
    body = f"""
<section class="wrap top"><p class="eyebrow dark">Reviews</p><h1>In my clients' words</h1>
<p class="sub">Reviews are collected by TestimonialTree and shown on my <a href="{BPS}/">Badger Peabody &amp; Smith Realty profile</a>. A selection is quoted below exactly as written.</p>
<div class="rev-grid wide">{revs}</div></section>
{cta_band()}
"""
    write("/reviews/", head("Client Reviews | Keegan Rice, REALTOR®", "Client reviews of Keegan Rice, REALTOR® with Badger Peabody & Smith Realty.", "/reviews/") + body + foot())

def page_blog(posts):
    cards = "".join(f'<a class="post-card" href="/blog/{p["slug"]}/"><span class="date">{p["date_h"]}</span><h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p></a>' for p in posts)
    body = f'<section class="wrap top"><p class="eyebrow dark">Blog</p><h1>Notes from the White Mountains to the lakes</h1><div class="post-grid">{cards}</div></section>{cta_band()}'
    write("/blog/", head("Blog | Keegan Rice, REALTOR®", "Local real estate guides, market notes and things to do across the White Mountains, Lakes Region and Concord, NH.", "/blog/") + body + foot())
    for p in posts:
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
               "datePublished": p["date"], "dateModified": p["date"], "author": {"@id": SITE + "/#keegan", "@type": "Person", "name": "Keegan Rice"},
               "mainEntityOfPage": f"{SITE}/blog/{p['slug']}/", "image": f"{SITE}/img/{p.get('img','hero')}.webp"}
        lds = [art] + ([faq_ld(p["faq"])] if p.get("faq") else [])
        rel = search(*p["towns"]) if p.get("towns") else SEARCH_ALL
        body = f"""<article class="wrap prose top post">
<p class="eyebrow dark"><a href="/blog/">Blog</a> · {p['date_h']}</p><h1>{e(p['title'])}</h1>
<img src="/img/{p.get('img','hero')}.webp" alt="" class="post-hero">
{p['html']}
{faq_html(p['faq']) if p.get('faq') else ''}
<p class="byline">— Keegan Rice, REALTOR®, Badger Peabody &amp; Smith Realty. <a href="{CONTACT}">Questions? Reach out.</a></p>
</article>{cta_band(p.get('search_label'), rel)}"""
        write(f"/blog/{p['slug']}/", head(p["title"] + " | Keegan Rice, REALTOR®", p["desc"], f"/blog/{p['slug']}/", lds, p.get("img", "hero")) + body + foot())

def extras(posts):
    urls = ["/", "/about/", "/reviews/", "/blog/"] + [f"/{a['slug']}/" for a in AREAS] + [f"/blog/{p['slug']}/" for p in posts]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(f"{OUT}/sitemap.xml", "w").write(sm)
    open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    llms = f"""# Keegan Rice, REALTOR®

> Keegan Rice is a REALTOR® and Sales Associate with Badger Peabody & Smith Realty (NH License #072031), serving New Hampshire's White Mountains along the I-93 corridor (Loon Mountain, Lincoln, Woodstock, Franconia, Sugar Hill, Bethlehem, Cannon Mountain, Littleton), the Lakes Region, and Concord. He handles residential, ski and second homes, waterfront, land, commercial and hospitality real estate.

- Contact: cell (603) 348-7261, keeganr@badgerpeabodysmith.com; office 383 Main Street, Franconia, NH 03580, (603) 823-5700
- Live MLS search: {BPS}/
- Background: raised in his family's inn and brewery in North Woodstock, NH; UNH degrees in Tourism Planning & Development and Restaurant Management; lives in Concord, NH
- Listing marketing: professional photography, aerials (FAA Part 107), twilight, floor plans and 3D tours via Northlight Global Property Media LLC (owned by Keegan)

## Area guides
""" + "".join(f"- [{a['h1']}]({SITE}/{a['slug']}/): {a['desc']}\n" for a in AREAS) + "\n## Blog\n" + "".join(
        f"- [{p['title']}]({SITE}/blog/{p['slug']}/): {p['desc']}\n" for p in posts) + f"\n## Profiles\n" + "".join(f"- {u}\n" for u in SAME_AS)
    open(f"{OUT}/llms.txt", "w").write(llms)
    open(f"{OUT}/_headers", "w").write("/img/*\n  Cache-Control: public, max-age=2592000\n/*.css\n  Cache-Control: public, max-age=86400\n")
    open(f"{OUT}/404.html", "w").write(head("Page not found | Keegan Rice, REALTOR®", "Page not found.", "/404") + '<section class="wrap top"><h1>That page moved.</h1><p><a class="btn" href="/">Go home</a> <a class="btn ghost dark" href="' + SEARCH_ALL + '">Search homes</a></p></section>' + foot())

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree("img", f"{OUT}/img"); shutil.copy("styles.css", f"{OUT}/styles.css")
    posts = load_posts()
    page_home(posts)
    for a in AREAS: page_area(a, posts)
    page_about(); page_reviews(); page_blog(posts); extras(posts)
    print("built", len(posts), "posts")

if __name__ == "__main__":
    main()
