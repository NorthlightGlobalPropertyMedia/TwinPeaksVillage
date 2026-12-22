#!/usr/bin/env python3
"""Twin Peaks Village static site builder. Run: python3 src/build.py  -> writes dist/*.html
Content facts trace to documents in /documents or to Keegan Rice's written confirmations.
Anything wrapped in tbd() is a visible placeholder."""
import os, html, shutil, hashlib
from data import G281, G37, GSITE, GMODEL
import siteplan, ownearn, ownearn_page
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DIST=os.path.join(ROOT,"dist")
e=html.escape
LIVE=True   # False = internal preview: shows "To confirm" placeholders, the preview ribbon and noindex. True = public site.
SITE="https://twinpeaksvillage.com/"
def tbd(t): return "" if LIVE else f'<span class="tbd">To confirm: {e(t)}</span>'
def tbdblock(t,sub="",pub=""): return (f'<p class="note">{pub}</p>' if pub else "") if LIVE else f'<div class="tbd-block">{e(t)}<small>{e(sub)}</small></div>'

def _ver(*names):
    h=hashlib.md5()
    for n in names: h.update(open(os.path.join(ROOT,"src",n),"rb").read())
    return h.hexdigest()[:8]
VER=_ver("site.css","site.js","calc.js")   # appended to asset links so a new build is never served from a week-old cache
NOINDEX=("thanks.html","404.html")
NAV=[("village.html","The Village"),("residences.html","Residences"),("own-and-earn.html","Own &amp; Earn"),("hunter.html","The Hunter"),("location.html","Location"),("documents.html","Documents")]
def page(fn,title,desc,body,hero=None,pre="",scripts=""):
    nav="".join(f'<a href="{pre}{h}"{" aria-current=page" if h==fn or (fn.startswith("residences/") and h=="residences.html") else ""}>{t}</a>' for h,t in NAV)
    head_cls="site-head" if hero else "site-head solid"
    tail="".join(f'<script src="{pre}assets/{x}?v={VER}"></script>' for x in scripts.split())
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Twin Peaks Village</title><meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex,nofollow">' if (not LIVE or fn in NOINDEX) else f'<link rel="canonical" href="{SITE}{"" if fn=="index.html" else fn}">'}
<meta property="og:site_name" content="Twin Peaks Village"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}{"" if fn=="index.html" else fn}"><meta property="og:image" content="{SITE}assets/img/site/PVILLAGE_twilight_2000.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}assets/brand/04_icon_mark_hires.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600&family=Montserrat:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{pre}assets/site.css?v={VER}"></head><body>
{"" if LIVE else '<div class="ribbon">Preview draft for Echo Lake Investments and counsel &middot; not for public distribution</div>'}
<header class="{head_cls}"><div class="wrap in">
<a class="brand" href="{pre}index.html"><img src="{pre}assets/brand/05_horizontal_reversed.svg" alt="Twin Peaks Village, Twin Mountain, New Hampshire" width="230" height="46"></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{nav}<a class="cta" href="{pre}contact.html">Inquire</a></nav>
</div></header>
<main>{hero or ""}{body}</main>
<footer><div class="wrap"><div class="cols">
<div><img class="logo" src="{pre}assets/brand/01_primary_reversed.svg" alt="Twin Peaks Village" width="190" height="108"><p>A new community of single-family homes and duplex residences on Solar Spring Circle in Twin Mountain, a village of Carroll, New Hampshire.</p></div>
<div><h5>Explore</h5>{"".join(f'<a href="{pre}{h}">{t}</a>' for h,t in NAV)}<a href="{pre}contact.html">Inquire</a><a href="{pre}legal.html">Legal and disclosures</a></div>
<div><h5>Listing agents</h5><a href="tel:+16033487261">Keegan Rice &middot; 603-348-7261</a><span class="firm">Badger Peabody &amp; Smith Realty</span><a href="mailto:KeeganR@BadgerPeabodySmith.com">KeeganR@BadgerPeabodySmith.com</a><a href="tel:+16037145148" style="margin-top:12px">Matthew Penner &middot; 603-714-5148</a><span class="firm">Associate Broker, Badger Peabody &amp; Smith Realty</span><a href="mailto:MatthewP@BadgerPeabodySmith.com">MatthewP@BadgerPeabodySmith.com</a></div>
<div><h5>Exclusively listed by</h5><a href="https://www.badgerpeabodysmith.com/" target="_blank" rel="noopener" style="display:inline-block"><img class="bps" src="{pre}assets/brand/bps_horizontal_rev.png" alt="Badger Peabody &amp; Smith Realty, opens BadgerPeabodySmith.com" width="96" height="107"></a><p style="margin-top:12px"><a href="https://www.badgerpeabodysmith.com/" target="_blank" rel="noopener" style="display:inline">BadgerPeabodySmith.com</a><br>383 Main Street, Franconia, NH 03580 &middot; 603-823-5700<br>Bretton Woods office &middot; 603-259-0210</p></div>
</div>
<div class="fine">
<p>{"" if LIVE else "<strong>Draft language for counsel review.</strong> "}Information on this site is drawn from the documents and sources named on each page and is believed accurate but is not guaranteed. Prices, plans, specifications, dimensions and availability may change without notice. Square footage and room dimensions are approximate. Images marked "virtually staged" show digital furnishings; images marked "twilight" have a digitally enhanced sky; the image of The Hunter is an artist's rendering, and its landscaping, driveway and background are illustrative. References to resorts, trails and public lands are geographic only and imply no affiliation. Buyers should verify all information, including town and association rules, independently.</p>
<p>Twin Peaks Village, Phase 1, is registered with the New Hampshire Attorney General&rsquo;s Consumer Protection and Antitrust Bureau under RSA 356-A, NHDOJ No. 2026184379. {tbd("any additional advertising wording RSA 356-A requires, from counsel")} &middot; Equal Housing Opportunity &middot; &copy; 2026 Badger Peabody &amp; Smith Realty</p>
</div></div></footer>
<script src="{pre}assets/site.js?v={VER}"></script>{tail}</body></html>'''

def hero(img,eyebrow,h1,lead,credit="",short=False,btns="",pre="",cls=""):
    return f'''<section class="hero{" short" if short else ""}{" "+cls if cls else ""}" style="padding:0"><img src="{pre}{img}" alt="" fetchpriority="high">
<div class="wrap in"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p>{btns}</div>
{f'<div class="credit">{credit}</div>' if credit else ""}</section>'''

TAGTXT={"S":"Virtually staged","T":"Twilight sky digitally enhanced"}
def gallery(items,folder,cats,pre=""):
    fb='<button type="button" data-f="all" aria-pressed="true">All</button>'+"".join(f'<button type="button" data-f="{k}" aria-pressed="false">{v}</button>' for k,v in cats)
    cells=[]
    for i,(stem,cap,cat,tag) in enumerate(items):
        full=f"{pre}assets/img/{folder}/{stem}_2000.jpg"; th=f"{pre}assets/img/{folder}/{stem}_900.jpg"
        fullcap=cap+(f". {TAGTXT[tag]}." if tag else "")
        cells.append(f'<button type="button" class="{"wide" if i==0 else ""}" data-cat="{cat}" data-full="{full}" data-cap="{e(fullcap)}"><img src="{th}" alt="{e(fullcap)}" loading="lazy" width="900" height="600">{f"<span class=tagline>{TAGTXT[tag]}</span>" if tag else ""}</button>')
    filt=f'<div class="filters" role="group" aria-label="Filter photos">{fb}</div>' if cats else ""
    return f'<div class="gal-wrap">{filt}<div class="gallery" data-gallery>{"".join(cells)}</div></div>'

def spec(rows):
    rows=[(k,v.strip(),s) for k,v,s in rows if v.strip()]
    return '<table class="spec"><tbody>'+"".join(f'<tr><th scope="row">{k}</th><td>{v}{f"<span class=src>Source: {s}</span>" if s else ""}</td></tr>' for k,v,s in rows)+'</tbody></table>'

def cta(pre=""):
    return f'''<section class="band-forest"><div class="wrap split">
<div><p class="kicker">Visit</p><h2>See it in person</h2><div class="hair"></div><p class="lede">Showings are by appointment with the listing agents. Tell us which residence or homesite interests you and we will arrange a time.</p><div class="btns"><a class="btn fill" href="{pre}contact.html">Request a showing</a><a class="btn" href="{pre}documents.html">Offering documents</a></div></div>
<div class="people"><div class="person"><b>Keegan Rice</b><span>REALTOR&reg;, NH Lic. #072031<br>Badger Peabody &amp; Smith Realty</span><a href="tel:+16033487261">603-348-7261</a><a href="mailto:KeeganR@BadgerPeabodySmith.com">KeeganR@BadgerPeabodySmith.com</a></div>
<div class="person"><b>Matthew Penner</b><span>Associate Broker, NH Lic. #067058<br>Badger Peabody &amp; Smith Realty</span><a href="tel:+16037145148">603-714-5148</a><a href="mailto:MatthewP@BadgerPeabodySmith.com">MatthewP@BadgerPeabodySmith.com</a></div></div>
</div></section>'''

def card(href,img,status,addr,name,meta,price,gold=False,empty=False):
    ph=f'<div class="ph empty"><img src="assets/brand/04_icon_mark_hires.png" alt=""><span class="status{" gold" if gold else ""}">{status}</span></div>' if empty else f'<div class="ph"><img src="{img}" alt="" loading="lazy"><span class="status{" gold" if gold else ""}">{status}</span></div>'
    return f'<a class="card" href="{href}">{ph}<div class="tx"><span class="addr">{addr}</span><h3>{name}</h3><span class="meta">{meta}</span><span class="price">{price}</span></div></a>'

CARDS="".join([
 card("residences/281-solar-spring-circle.html","assets/img/281/DJI_0478_900.jpg","Available","281 Solar Spring Circle","The Dormer House","Duplex &middot; two residences, each 4 bedrooms, 3 baths, two-car garage &middot; live in one, rent the other &middot; either home for rent, $3,250/mo","$895,000"),
 card("residences/37-solar-spring-circle.html","assets/img/37/P37_twilight_900.jpg","Available","37 Solar Spring Circle","The Colonial at the Gate","Duplex &middot; two residences, each 4 bedrooms, 2 baths, designed with accessibility in mind &middot; live in one, rent the other &middot; Unit A for rent, $3,250/mo","$895,000"),
 card("residences/295-solar-spring-circle.html","assets/img/site/DJI_0484_900.jpg","Coming soon","295 Solar Spring Circle","The third duplex","Details, photography and floor plans to follow","Pricing to be announced"),
 card("hunter.html","assets/img/model/DJI_0419_900.jpg","Model home under construction","1 Solar Spring Circle","The Hunter","Single-level &middot; 3 bedrooms, 2 baths, two-car garage &middot; completion expected spring 2027","Pricing to be announced",gold=True),
])

PAGES=[]
def write(fn,s):
    PAGES.append(fn); p=os.path.join(DIST,fn); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,"w").write(s)

# Own & Earn teaser for the home page: the same arithmetic the calculator runs, at its starting numbers.
_d = ownearn.compute(ownearn.state())      # 281, live in one side, long-term tenant in the other, at the calculator's starting numbers
_M = ownearn.money
OE_TEASER = f'''<section><div class="wrap oe-teaser">
<div><p class="kicker">Own &amp; Earn</p><h2>Live in one. Let the other help pay for it.</h2><div class="hair"></div>
<p class="lede">Each duplex is two complete four-bedroom homes sold as one building. Rent the second home to a long-term tenant or to short-term guests, rent both, or keep both for family.</p>
<p>The ownership calculator starts from the real 2026 tax bills and association dues, lets you set the price, down payment, interest rate, rent, nightly rate and nights booked, and shows the monthly result for each plan.</p>
<div class="btns"><a class="btn fill" style="color:var(--forest-deep)" href="own-and-earn.html#calculator">Open the calculator</a><a class="btn dark" href="own-and-earn.html">How it works</a></div></div>
<div><div class="oe-eq">
<div><span>Mortgage, principal and interest</span><b>{_M(_d["pi"])}</b></div>
<div><span>Taxes, dues, insurance and upkeep</span><b>{_M(_d["fixed"])}</b></div>
<div><span>Long-term rent from the other home</span><b>&minus;{_M(_d["income"])}</b></div>
<div class="tot"><span>Your net monthly cost</span><b>{_M(-_d["net"])}</b></div>
</div>
<p class="note" style="margin-top:14px">An example, not a projection: 281 Solar Spring Circle at $895,000 with 20 percent down, a 30-year fixed loan at 6.75 percent, the 2026 tax bill of $7,139, $40 monthly dues, estimated insurance and upkeep, and one home rented at $3,000 a month less a 5 percent vacancy allowance. Your rate, rent and costs will differ.</p></div>
</div></section>'''

# ---------------- HOME
def flythrough(pre=""): return f'''<section class="band-forest"><div class="wrap"><p class="kicker">From the air</p><h2>Fly through the village</h2><div class="hair"></div>
<div class="split top"><div><p class="lede">Filmed at peak foliage on October 10, 2026: the model home at the gate on Route 3, the three completed duplex residences along Solar Spring Circle, and the Presidential Range on the horizon.</p><p>Aerial views are from a drone above the property and do not represent the view from any home.</p></div>
<div><video controls preload="none" poster="{pre}assets/video/village-flythrough-poster.jpg"><source src="{pre}assets/video/village-flythrough-1080p.mp4" type="video/mp4"></video></div></div></div></section>'''
home_body=f'''
<section><div class="wrap split">
<div><p class="kicker">Welcome</p><h2>Twenty-seven homesites at the center of the White Mountains</h2><div class="hair"></div>
<p class="lede">Twin Peaks Village is a new planned community on Solar Spring Circle, just off Route 3 in Twin Mountain. Single-family homes and duplex residences sit on level lots of about an acre, served by public water and underground utilities, with private roads cared for by a homeowners' association.</p>
<p>The first three duplex buildings are complete and have never been occupied. The model home, The Hunter, was set on its foundation on September 16, 2026; by October 10 the roof was on and the house wrapped. Siding, the covered porch and interior fit-up follow, with completion expected in spring 2027.</p>
<div class="btns"><a class="btn dark" href="village.html">About the village</a><a class="btn dark" href="village.html#site-plan">Interactive site plan</a></div></div>
<div><img src="assets/img/site/DJI_0496_2000.jpg" alt="Aerial view of Twin Peaks Village and its paved road, with the Presidential Range beyond" loading="lazy"></div>
</div>
<div class="wrap"><div class="facts"><div><b>27</b><span>Homesites planned</span></div><div><b>$115,000</b><span>Single-family homesites</span></div><div><b>3</b><span>Duplex buildings</span></div><div><b>5</b><span>Single-family sites, Phase One</span></div><div><b>1+ acre</b><span>Phase One lot sizes</span></div></div></div>
</section>
{flythrough()}
<section class="band-paper"><div class="wrap"><p class="kicker">Residences</p><h2>Available now, and what comes next</h2><div class="hair"></div><div class="cards">{CARDS}</div></div></section>
{OE_TEASER}
<section class="band-forest"><div class="wrap split top">
<div><p class="kicker">Why here</p><h2>A basecamp for every season</h2><div class="hair"></div>
<p class="lede">Twin Mountain sits where Routes 3 and 302 meet, between Franconia Notch and Crawford Notch, with the Presidential Range on the horizon.</p>
<div class="btns"><a class="btn" href="location.html">Explore the location</a></div></div>
<div><h4>Winter</h4><p>Alpine and Nordic skiing at Bretton Woods and Cannon Mountain, and the regional snowmobile corridor network.</p>
<h4>Spring and summer</h4><p>Hiking in the Presidential Range and Crawford Notch, fishing and paddling on the Ammonoosuc River, golf, and the Mount Washington Cog Railway.</p>
<h4>Fall</h4><p>Foliage on Route 302 through Crawford Notch and on the rail trails.</p></div>
</div></section>
<section><div class="wrap split rev">
<div><p class="kicker">Progress</p><h2>Where things stand</h2><div class="hair"></div>
<div class="tl">
<div><b>Complete</b>Three duplex buildings finished, with utilities in place to serve them.</div>
<div><b>September 2026</b>Association budget and rules adopted; rules took effect October 1, 2026.</div>
<div><b>September 16, 2026</b>Phase One registered with the New Hampshire Attorney General&rsquo;s Consumer Protection and Antitrust Bureau, NHDOJ No. 2026184379, and recorded at the Coos County Registry of Deeds.</div>
<div><b>September 16, 2026</b>The Hunter model home set on its foundation at 1 Solar Spring Circle.</div>
<div><b>September 23, 2026</b>Declaration, covenants and bylaws in final form, to be recorded at the Registry before the first closing.</div>
<div><b>Fall 2026</b>Paving complete: the village road, driveways and walkways are paved.</div>
<div><b>October 10, 2026</b>The Hunter closed in: roof on and house wrapped. The village filmed from the air at peak foliage.</div>
<div><b>December 2026</b>2026 property taxes published for each residence, at the Town of Carroll rate of $12.82 per $1,000 of assessed value, with a calculator for owning a duplex and renting one or both homes.</div>
<div class="open"><b>Spring 2027</b>The Hunter model home expected to be complete: siding, covered porch and interior fit-up.</div>
<div class="open"><b>To come</b>Final landscaping.</div>
</div></div>
<div><img src="assets/img/site/DJI_0497_2000.jpg" alt="Aerial view of the three completed duplex buildings and their paved drives" loading="lazy"></div>
</div></section>
{cta()}'''
write("index.html",page("index.html","A new village in the White Mountains","Twin Peaks Village: single-family homes and duplex residences in Twin Mountain, New Hampshire.",home_body,
 hero("assets/img/site/PVILLAGE_twilight_2000.jpg","Twin Mountain &middot; New Hampshire","A new village in the White Mountains","Single-family homes and duplex residences on acre lots, minutes from the slopes, the trails and the river. Two new duplex residences are available now.",
 credit="Phase One at dusk after paving, fall 2026. Twilight sky digitally enhanced.",btns='<div class="btns"><a class="btn fill" href="residences.html">View residences</a><a class="btn" href="contact.html">Request a showing</a></div>')))

# ---------------- VILLAGE
village_body=f'''
<section><div class="wrap split top">
<div><p class="kicker">The plan</p><h2>Two phases, twenty-seven homesites</h2><div class="hair"></div>
<p class="lede">Phase One has three duplex buildings, now complete, five single-family homesites offered at $115,000 each, and the model home lot. Phase Two adds eighteen more, for twenty-seven in all.</p>
<p>Lots in Phase One range from about 1.0 to 1.3 acres on level ground. Every home in the village belongs to the same homeowners' association.</p></div>
<div>{spec([
 ("Developer","Echo Lake Investments, LLC",""),
 ("Phase One","Nine lots: 3 duplex buildings, 5 single-family homesites and the model home lot","Horizons Engineering site plan; NH Certificate of Registration"),
 ("Phase Two","18 lots, for a village of 27. Subdivision approved by the Carroll Planning Board May 2, 2024. Six village lots are single-family only; the rest may be single-family or duplex","Declaration, Article I"),
 ("Phase One lot sizes","43,605 to 58,310 sq ft","Horizons Engineering site plan, sheet 1"),
 ("Single-family homesites","$115,000 per lot. Lots 2, 3, 4, 8 and 9 are available","Listing agreement"),
 ("Roads","Solar Spring Circle and Geodessy Way, both private. Maintained by the homeowners' association","Site plan, general note 2; association budget"),
 ("Stormwater","Maintained by the homeowners' association","Association budget, drainage maintenance line"),
 ("Water","Public water","MLS sheets; site plan"),
 ("Wastewater","Private septic on each lot, State-approved designs","NHDES approvals on file"),
 ("Utilities","Underground electric. Cable and phone service available","MLS sheets"),
 ("Property taxes","The Town of Carroll&rsquo;s 2026 rate is $12.82 per $1,000 of assessed value. The five single-family homesites are assessed as land at $62,500 to $75,300, which works out to about $801 to $965 for the year at that rate. An assessment rises once a home is built","Town of Carroll Tax Collector; town assessment records printed November 30, 2026"),
])}</div></div></section>
{flythrough()}
<section class="band-paper"><div class="wrap"><p class="kicker">Site plan</p><h2 id="site-plan">Phase One, lot by lot</h2><div class="hair"></div>
{siteplan.block()}
<div style="height:28px"></div>{gallery(GSITE,"site",[])}
<p class="note" style="margin-top:14px">Aerial photography August 31 and October 10, 2026.</p></div></section>
<section><div class="wrap split top">
<div><p class="kicker">The association</p><h2>Shared standards, shared care</h2><div class="hair"></div>
<p>The Twin Peaks Village Homeowners&rsquo; Association maintains the private roads, the drainage system and the common lawns, plows in winter and sets aside a capital reserve, all for $40 a month per lot on the 2026 budget.</p>
<p>The declaration places no restriction on renting, and the seller&rsquo;s association disclosure reports no rental, use or age restrictions and no approvals required to transfer a lot. Dogs and cats are welcome. Town of Carroll rules also apply, and buyers should confirm current requirements with the town.</p></div>
<div>{spec([
 ("Dues","$40 per lot per month on the 2026 Phase One budget of $12,496. Projected at $53.76 in year ten at 3 percent inflation","Association budget, signed"),
 ("What dues cover","Road maintenance, snow removal, lawn care, drainage maintenance, common-area property tax and a capital reserve","Association budget; HOA disclosure rider"),
 ("Rules","Effective October 1, 2026. Quiet hours after 10 pm Sunday through Thursday and after 1 am Friday and Saturday. 15 mph on village roads. Exterior changes, fences, outbuildings and color changes need the board&rsquo;s written approval","Association rules, signed"),
 ("Pets","Dogs and cats allowed. Owners clean up after them","HOA disclosure rider; association rules"),
 ("Rentals","The declaration, bylaws and rules contain no rental restriction, and the seller reports none. Check current Town of Carroll requirements","Declaration; association rules; HOA disclosure rider, item 4"),
 ("Declaration and bylaws","Final form dated September 23, 2026, to be recorded at the Coos County Registry of Deeds before the first lot is conveyed. Each of the 27 lots bears one twenty-seventh of association costs","Declaration, Articles III and IV"),
 ("Building types","Six of the 27 lots are reserved for single-family homes of up to 2,000 sq ft of living area. The other 21 may hold a single-family home or a duplex","Declaration, Article I"),
 ("Common elements","Solar Spring Circle, the ponds, culverts and drainage system, owned and maintained by the association under a state-required inspection and maintenance manual","Declaration, Article I and Exhibit H"),
 ("Developer control","The developer directs the association until it owns fewer than nine lots, relinquishes control, or December 31, 2036, whichever comes first","Declaration, Article I"),
])}</div></div></section>
<section class="band-forest"><div class="wrap"><p class="kicker">Who is building it</p><h2>The team</h2><div class="hair"></div>
<div class="people">
<div class="person"><b>Westchester Modular Homes</b><span>Manufacturer of the duplex residences and The Hunter. Homes are built indoors to New Hampshire snow loads, then set and finished on site.</span></div>
<div class="person"><b>Construction Management &amp; Estimating</b><span>Charles Allen, construction manager for the model home and all future developer builds. Madison, New Hampshire.</span></div>
<div class="person"><b>Horizons Engineering</b><span>Civil engineering, survey and septic design for the subdivision.</span></div>
<div class="person"><b>Badger Peabody &amp; Smith Realty</b><span>Exclusive listing and marketing firm. Keegan Rice and Matthew Penner, listing agents.</span></div>
</div></div></section>
{cta()}'''
write("village.html",page("village.html","The Village","The plan, the association and the team behind Twin Peaks Village.",village_body,
 hero("assets/img/site/DJI_0494_2000.jpg","The Village","Planned with care, built to last","Private roads, public water, underground utilities and a homeowners' association to look after all of it.",short=True)))


# How a duplex can be owned. Per Keegan Rice; condominium conversion is subject to local approval.
OWN_H = "Live in one, rent the other"
OWN_P = ("Each duplex is sold whole: one building on one lot, to one owner, with two complete homes side by side. "
         "Live in one and rent the other to help offset the cost of ownership. "
         "The association places no restrictions on renting, long-term or short-term; Town of Carroll requirements apply. "
         "Each residence has its own entrance, garage, basement, meters and heating, so the household next door lives independently. "
         "The building can also be kept whole for family and friends, or converted to a condominium and one half sold, subject to local approval.")
OWN_HTML = f'<h3>{OWN_H}</h3><p>{OWN_P}</p>'
def own_card(b, pre="../"):
    """The calculator's starting example for one residence: its own 2026 taxes, one home rented long-term."""
    d = ownearn.compute(ownearn.state(b=b)); bd = ownearn.BUILDINGS[b]
    return f'''<div class="oe-mini"><p class="kicker">Own &amp; Earn</p><h3>What the other home can cover</h3>
<div class="oe-eq">
<div><span>Mortgage, principal and interest</span><b>{_M(d["pi"])}</b></div>
<div><span>Taxes, dues, insurance and upkeep</span><b>{_M(d["fixed"])}</b></div>
<div><span>Long-term rent from the other home</span><b>&minus;{_M(d["income"])}</b></div>
<div class="tot"><span>Your net monthly cost</span><b>{_M(-d["net"])}</b></div>
</div>
<p class="note">An example, not a projection: $895,000 with 20 percent down, a 30-year fixed loan at 6.75 percent, this residence&rsquo;s 2026 tax bill of {_M(bd["tax"])}, $40 monthly dues, estimated insurance and upkeep, and one home rented at $3,000 a month less a 5 percent vacancy allowance.</p>
<div class="btns"><a class="btn dark" href="{pre}own-and-earn.html#b={b}">Run your own numbers</a></div></div>'''

# ---------------- RESIDENCES INDEX
write("residences.html",page("residences.html","Residences","Duplex residences and single-family homes at Twin Peaks Village.",
 f'<section><div class="wrap"><p class="kicker">Phase One</p><h2>Residences</h2><div class="hair"></div><p class="lede">Each duplex is sold as one building to one owner: two complete homes side by side, each with its own entrance, garage, basement, meters and heating system.</p><p>Live in one and rent the other to help offset the cost of ownership. The association places no restrictions on renting, long-term or short-term; Town of Carroll requirements apply. The building can also be kept whole for family and friends, or converted to a condominium and one half sold, subject to local approval.</p><div class="btns" style="margin-bottom:8px"><a class="btn fill" style="color:var(--forest-deep)" href="own-and-earn.html">See how the numbers work</a></div><div style="height:20px"></div><div class="cards">{CARDS}</div></div></section>{cta()}',
 hero("assets/img/281/DJI_0476_2000.jpg","Residences","Two homes under one roof","Live in one and keep the other for the people you want close, or hold the whole building as your White Mountains base.",short=True)))

# ---------------- BUILDING PAGES
def building(fn,addr,name,heroimg,herocredit,lead,facts,intro_html,items,folder,cats,video,plans,specrows,docs,own=""):
    pre="../"
    body=f'''
<section><div class="wrap"><div class="split top"><div><p class="kicker">{addr}</p><h2>{name}</h2><div class="hair"></div>{intro_html}</div>
<div><div class="facts" style="margin-top:0">{"".join(f"<div><b>{a}</b><span>{b}</span></div>" for a,b in facts)}</div>
<div class="btns"><a class="btn fill" style="color:var(--forest-deep)" href="{pre}contact.html">Request a showing</a><a class="btn dark" href="#plans">Floor plans</a></div>{own}</div></div></div></section>
<section class="band-paper tight"><div class="wrap"><p class="kicker">Gallery</p><h2>Photographs</h2><div class="hair"></div>{gallery(items,folder,cats,pre)}
<p class="note" style="margin-top:14px">Aerials photographed after paving, fall 2026; interiors and ground-level exteriors September 1, 2026. Images marked "virtually staged" show digital furnishings in the actual room; the unfurnished photo of the same room appears beside it. Twilight images have a digitally enhanced sky.</p></div></section>
<section><div class="wrap split top"><div><p class="kicker">Walk through</p><h2>Film</h2><div class="hair"></div><p>A continuous walk-through of both residences, recorded from the 3D scan of August 31, 2026.</p>{f'<p class="note">{tbd("edited 60 to 90 second film")}</p>' if not LIVE else ""}</div>
<div><video controls preload="none" poster="{pre}assets/video/{video}-walkthrough-poster.jpg"><source src="{pre}assets/video/{video}-walkthrough-720p.mp4" type="video/mp4"></video></div></div></section>
<section class="band-paper" id="plans"><div class="wrap"><p class="kicker">Floor plans</p><h2>Level by level</h2><div class="hair"></div>
<div class="plans">{"".join(f'<figure><figcaption>{c}</figcaption><img src="{pre}assets/img/plans/{f}" alt="{c} floor plan with room dimensions" loading="lazy"></figure>' for c,f in plans)}</div>
<p class="note" style="margin-top:14px">Plans generated by CubiCasa from an on-site scan. Dimensions are approximate. {tbd("branded plan sheets to replace these")}</p>
<h3 style="margin-top:48px">In three dimensions</h3><p>The same scan, rendered as a dollhouse view of both residences. It is the quickest way to see how the rooms relate.</p>
<div class="plans">{"".join(f'<figure class="p3d"><figcaption>{c}</figcaption><img src="{pre}assets/img/plans3d/{video}-{k}-3d.jpg" alt="{c}: three-dimensional floor plan rendering of both residences" loading="lazy"></figure>' for c,k in [("Main level","main-level"),("Upper level","upper-level")])}</div>
<p class="note" style="margin-top:14px">3D renderings by CubiCasa. Furniture, finishes and colors in the renderings are illustrative and are not included.</p></div></section>
<section><div class="wrap"><p class="kicker">Details</p><h2>Facts and specifications</h2><div class="hair"></div>{spec(specrows)}</div></section>
<section class="band-paper tight"><div class="wrap"><p class="kicker">Downloads</p><h2>Documents for this residence</h2><div class="hair"></div><div class="doclist">{docs}</div></div></section>
{cta(pre)}'''
    write(fn,page(fn,f"{addr}",f"{addr}, Twin Peaks Village, Twin Mountain NH.",body,hero(heroimg,addr+" &middot; $895,000",name,lead,credit=herocredit,short=False,pre=pre),pre=pre))

def doc(title,desc,href=None):
    return f'<div class="doc"><div><b>{title}</b><span>{desc}</span></div>{f"<a href={href}>Download PDF</a>" if href else "<em class=soon>Coming</em>"}</div>'

COMMON_SRC="MLS sheet"
building("residences/281-solar-spring-circle.html","281 Solar Spring Circle","The Dormer House","assets/img/281/DJI_0480_2000.jpg","Photographed after paving, fall 2026.",
 "Two complete four-bedroom homes beneath one dormered roofline, each with a two-car garage, set among mature spruce and birch.",
 [("4 + 4","Bedrooms"),("3 + 3","Full baths"),("3,584","Sq ft finished"),("4","Garage bays"),("1.00","Acre")],
 f'''<p class="lede">Two real houses, not two apartments. Each side has a first-floor bedroom and full bath, a 20-foot primary suite with a walk-in closet and private bath, a second-floor laundry room, and its own meters and heating zones.</p>
<p>A rustic wood beam frames the open living and dining rooms. The kitchen pairs warm wood cabinetry and crown molding with granite counters, tile floors and stainless appliances. Oak stair treads with iron balusters lead upstairs, where two more bedrooms share a hall bath. Out back, each home has its own stamped concrete patio.</p>
<p>New construction, never occupied. Sold as one building to one owner.</p>
<h3>Available to rent</h3>
<p>Either residence at 281 Solar Spring Circle is also offered for seasonal or long-term rental at $3,250 per month plus utilities: four bedrooms, three full baths and a two-car garage, minutes from Bretton Woods. Contact the listing agents for terms and availability.</p>
{OWN_HTML}''',
 G281,"281",[("exterior","Exterior"),("living","Living and dining"),("kitchen","Kitchen"),("beds","Bedrooms and baths"),("utility","Garage and basement")],"281",
 [("Main level","281-main-level.jpg"),("Upper level","281-upper-level.jpg"),("Basement","281-basement.jpg")],
 [("Price","$895,000","Listing agreement; MLS"),
  ("Rental","Either residence available for seasonal or long-term rental at $3,250 per month plus utilities","Listing agents"),
  ("Address","281 Solar Spring Circle, Carroll (Twin Mountain), NH 03595","Tax card"),
  ("Tax map","Map 206, Lot 58.4","Listing agreement; septic plan"),
  ("Lot","1.00 acre, level, surveyed, 125 ft of frontage","MLS sheet"),
  ("Residences","Two, side by side. Each 4 bedrooms, 3 full baths, approx. 1,792 sq ft (3,584 sq ft total)","Assessor via MLS sheet"),
  ("Garage","Attached two-car garage for each residence, four bays in all, with openers","Photos; floor plan"),
  ("Basement","Full, unfinished, insulated ceiling, bulkhead access. Approx. 1,792 sq ft total","Assessor via MLS sheet"),
  ("Built","2023. New construction, never occupied","MLS sheet"),
  ("Construction","Modular, by Westchester Modular Homes. Wood frame, vinyl siding, asphalt shingle roof. R-21 walls with 1-inch rigid foam, Andersen 200 Series windows, 91 psf design snow load, one-hour fire separation and 56 STC sound-rated wall between residences","Westchester plan set, serial 23130"),
  ("Heat and hot water","Propane hot water baseboard, multiple zones per residence. On-demand water heater. No central cooling","MLS sheet; photos"),
  ("Electric","200-amp service, underground. Separate electric and propane meters for each residence","MLS sheet"),
  ("Water and septic","Public water. Private septic shared by the two residences: 8-bedroom Enviro-Septic design, 2,500-gallon tank, NHDES approval eCA2021112215 dated November 22, 2021","Horizons Engineering septic plan, Lot 5"),
  ("Finishes","Granite counters, wood cabinetry with crown molding, tile in kitchens and baths, plank flooring, oak stair treads, recessed lighting","Photos"),
  ("Appliances","Stainless refrigerator, electric range and dishwasher in each kitchen. Laundry hookups on the second floor","Photos"),
  ("Outdoors","Covered entry porches. Stamped concrete patio for each residence, about 24 by 9 ft","CubiCasa scan; aerial photos"),
  ("Road and drive","Private paved association road. Driveway and walkways paved, fall 2026. Road and stormwater system maintained by the homeowners&rsquo; association","Seller; association documents"),
  ("Taxes","$7,139 for 2026, on an assessed value of $556,900 at the town rate of $12.82 per $1,000. The 2025 bill was $6,727","Town of Carroll 2026 tax bills and assessment record, read December 22, 2026"),
  ("Association dues","$40 per month per lot, 2026 budget","Association budget"),
  ("Warranty","Seller&rsquo;s one-year limited warranty on workmanship and materials, five years on structure. Manufacturer warranties on appliances and equipment pass to the buyer","Limited warranty; purchase and sale agreement, section 14")],
 doc("Floor plans with dimensions","All three levels, CubiCasa, PDF","../docs/281-solar-spring-circle-floor-plans.pdf")+doc("State-approved septic plan","Horizons Engineering, Lot 5, NHDES eCA2021112215","../docs/281-solar-spring-circle-septic-plan.pdf")+doc("Property brochure","Eight pages, in production")+doc("Seller's property disclosure","Duplex, September 25, 2026","../docs/property-disclosure-duplex.pdf"),own=own_card("281"))

building("residences/37-solar-spring-circle.html","37 Solar Spring Circle","The Colonial at the Gate","assets/img/37/P37_twilight_2000.jpg","After paving, fall 2026. Twilight sky digitally enhanced.",
 "A gray colonial on the largest of the duplex lots, the first building you reach from Route 3, and the one designed around ease of movement.",
 [("4 + 4","Bedrooms"),("2 + 2","Full baths"),("2","Attached garages"),("1.12","Acres")],
 f'''<p class="lede">Twin Peaks Village, a new planned community in Twin Mountain, introduces 37 Solar Spring Circle: a never-occupied, new-construction Colonial-style duplex designed with accessibility in mind.</p>
<p>Set on a level, surveyed 1.12-acre lot near the entrance to the community, the building holds two side-by-side residences behind soft gray siding and gabled entry porches, each with 4 bedrooms, including one on the first floor, 2 bathrooms, an attached garage, a full basement and a private stamped concrete patio. Each home opens to a living room more than 20 feet long with an oak staircase at its center. The dining area connects to a bright white kitchen with shaker-style cabinetry, stainless appliances, tile flooring and generous counter space.</p>
<h3>Accessibility, built in</h3>
<p>The main level was planned for ease of movement: a first-floor bedroom sits beside a full bath with an oversized roll-in shower with dual shower heads and a wall-mounted sink, a ramp with handrails leads from the garage to the kitchen entry, and lever handles are used throughout. Designed to accommodate wheelchair access.</p>
<p>Upstairs, three more bedrooms share a full bath with a tub and long vanity. The full basements have insulated ceilings and bulkhead access. Out back, each side has its own patio and lawn bordered by young pines and birch. Public water and underground utilities are in place.</p>
<h3>Unit A available to rent</h3>
<p>Unit A at 37 Solar Spring Circle is also offered for seasonal or long-term rental at $3,250 per month plus utilities: four bedrooms, two baths, the accessible main level and an attached garage, minutes from Bretton Woods. Contact the listing agents for terms and availability.</p>
{OWN_HTML}
<p>The homeowners&rsquo; association maintains the roads and stormwater system. Bretton Woods, Cannon Mountain, Crawford Notch, the Presidential Range, golf, the Ammonoosuc River and the snowmobile trail network are all close at hand. Floor plans and walk-through video available.</p>''',
 G37,"37",[("exterior","Exterior"),("access","Accessible features"),("living","Living and dining"),("kitchen","Kitchen"),("beds","Bedrooms and baths"),("utility","Basement")],"37",
 [("Main level","37-main-level.jpg"),("Upper level","37-upper-level.jpg"),("Basement","37-basement.jpg")],
 [("Price","$895,000","Listing agreement; MLS"),
  ("Rental, Unit A","Available for seasonal or long-term rental at $3,250 per month plus utilities","Listing agents"),
  ("Address","37 Solar Spring Circle, Carroll (Twin Mountain), NH 03595","Tax card"),
  ("Tax map","Map 206, Lot 58.6","Listing agreement; septic plan"),
  ("Lot","1.12 acres (48,787 sq ft), level, surveyed","MLS sheet"),
  ("Residences","Two, side by side. Each 4 bedrooms and 2 full baths","Floor plan"),
  ("Living area","3,024 sq ft on the town assessment record, 1,512 per residence. The 3D scan of the interior measured about 2,803 sq ft, about 1,400 per residence","Town of Carroll assessment record, printed November 30, 2026; CubiCasa scan"),
  ("Accessible features","In both residences: garage ramp with handrails to the kitchen entry, lowered kitchen sink, first-floor bedroom, main-level bath with curbless roll-in shower, two shower heads and wall-mounted sink, lever door handles "+tbd("design standard, clear door and hall widths"),"Photos; floor plan; seller"),
  ("Garage","Attached garage for each residence, about 20 by 23 ft, with opener","CubiCasa scan; photos"),
  ("Basement","Full, unfinished, insulated ceiling, bulkhead access","MLS sheet; photos"),
  ("Built","2023. New construction, never occupied","MLS sheet"),
  ("Construction","Modular, by Westchester Modular Homes. Wood frame, vinyl siding, asphalt shingle roof. R-21 walls with 1-inch rigid foam, Andersen 200 Series windows, one-hour fire separation and 56 STC sound-rated wall between residences","Westchester duplex specification"),
  ("Heat and hot water","Propane hot water baseboard, multiple zones per residence. On-demand water heater. No central cooling","MLS sheet; photos"),
  ("Electric","200-amp service. Separate electric and propane meters for each residence","MLS sheet"),
  ("Water and septic","Public water. Private septic shared by the two residences: 8-bedroom Enviro-Septic design, 2,500-gallon tank, NHDES approval eCA2023082407 dated August 24, 2023","Horizons Engineering septic plan, Lot 7"),
  ("Finishes","Formica kitchen counters, granite bath vanity tops, white shaker-style cabinetry, tile in kitchens, plank flooring, oak staircase","Photos"),
  ("Appliances","Stainless refrigerator, electric range and dishwasher in each kitchen. Laundry hookups "+tbd("laundry location"),"Photos"),
  ("Outdoors","Gabled entry porches. Stamped concrete patio for each residence, about 20 by 8 ft","CubiCasa scan; photos"),
  ("Road and drive","Private paved association road. Driveway and walkways paved, fall 2026. Road and stormwater system maintained by the homeowners&rsquo; association","Seller; association documents"),
  ("Taxes","$6,510 for 2026, on an assessed value of $507,800 at the town rate of $12.82 per $1,000. This is the first year the assessment includes the building","Town of Carroll 2026 tax bills and assessment record, read December 22, 2026"),
  ("Association dues","$40 per month per lot, 2026 budget","Association budget"),
  ("Warranty","Seller&rsquo;s one-year limited warranty on workmanship and materials, five years on structure. Manufacturer warranties on appliances and equipment pass to the buyer","Limited warranty; purchase and sale agreement, section 14")],
 doc("Floor plans with dimensions","All three levels, CubiCasa, PDF","../docs/37-solar-spring-circle-floor-plans.pdf")+doc("State-approved septic plan","Horizons Engineering, Lot 7, NHDES eCA2023082407","../docs/37-solar-spring-circle-septic-plan.pdf")+doc("Accessibility feature sheet","Measured clearances and features, in production")+doc("Property brochure","Eight pages, in production")+doc("Seller's property disclosure","Duplex, September 25, 2026","../docs/property-disclosure-duplex.pdf"),own=own_card("37"))

# 295 placeholder
write("residences/295-solar-spring-circle.html",page("residences/295-solar-spring-circle.html","295 Solar Spring Circle","The third duplex at Twin Peaks Village.",
 f'''<section><div class="wrap narrow"><p class="kicker">295 Solar Spring Circle &middot; Map 206, Lot 58.5</p><h2>The third duplex</h2><div class="hair"></div>
<p class="lede">The third completed duplex stands between 281 and 37 Solar Spring Circle. It shares the dormered design of 281.</p>
<p>{OWN_P}</p>
{tbdblock("Photography, floor plans, film and specifications to come","Needs a shoot date and the same scan package as the other two buildings. Pricing and release timing to be confirmed.",pub="Photography, floor plans, film and pricing for 295 will be published when the residence is released. Ask the listing agents for an early look.")}
<div style="height:28px"></div>{spec([("Septic","8-bedroom Enviro-Septic design, 2,500-gallon tank, NHDES approval eCA2023090625 dated September 6, 2023","Horizons Engineering septic plan, Lot 6"),("Lot","43,942 sq ft","Horizons Engineering site plan"),("Living area","3,584 sq ft on the town assessment record, 1,792 per residence","Town of Carroll assessment record, printed November 30, 2026"),("Taxes","$7,139 for 2026, on an assessed value of $556,900 at the town rate of $12.82 per $1,000","Town of Carroll 2026 tax bill and assessment record, read December 22, 2026"),("Bedrooms and baths",tbd("from scan"),""),("Price",tbd("public price and release date"),"")])}</div></section>
<section class="band-paper tight"><div class="wrap">{gallery([g for g in GSITE if g[0] in ("DJI_0484","DJI_0483")],"site",[],"../")}</div></section>{cta("../")}''',hero("assets/img/site/DJI_0484_2000.jpg","295 Solar Spring Circle &middot; Coming soon","The third duplex","Between 281 and 37 Solar Spring Circle, with the mountains on the horizon.",credit="295 Solar Spring Circle after paving, fall 2026",short=True,pre="../"),pre="../"))

PROGRESS="" if LIVE else '<section class="band-paper"><div class="wrap"><p class="kicker">Progress</p><h2>Watch it rise</h2><div class="hair"></div>'+tbdblock("Set day and construction photographs","Photos or video from September 16 and weekly progress through fit-up.")+'</div></section>'
# ---------------- HUNTER
HUNTER_SPEC=spec([("Plan","Westchester Modular Homes “Hunter,” 60 by 27 ft, single level","Westchester plan set, serial 26129"),
("Rooms","Living room 18′10″ x 12′9″, primary bedroom 13′2″ x 16′4″, bedrooms 10′6″ x 12′9″, dining 10′9″ x 12′9″, kitchen with pantry","Plan set, sheet 3A"),
("Garage","Attached, 24 by 24 ft, two overhead doors","Plan set"),("Basement","Full","Plan set, sheet 2"),
("Envelope","R-21 walls with 1-inch rigid foam, R-49 roof, Andersen 200 Series windows, 90 psf design snow load","Plan set"),
("Exterior","Siding, shake-style gables, stone accents and PVC trim "+tbd("final colors and materials as built"),"Plan set; rendering"),
("Price",tbd("model home price and base price for future builds"),""),("Status","Under construction, with completion expected in spring 2027. Set on its foundation September 16, 2026; roof on and house wrapped by October 10, 2026 "+tbd("open house date"),"Listing agents; photographs of October 10, 2026")])
hunter_body=f'''
<section><div class="wrap split top"><div><p class="kicker">1 Solar Spring Circle &middot; Model home</p><h2>Everything on one level</h2><div class="hair"></div>
<p class="lede">The Hunter is a single-level home by Westchester Modular Homes, and the model for the single-family homesites at Twin Peaks Village.</p>
<p>A covered porch with tapered columns leads into an open living room, dining room and kitchen with a pantry. The primary suite sits at one end of the house, with two more bedrooms and a second full bath at the other. A sliding door opens from the dining room to the back, and the two-car garage is attached.</p>
<p>The home was set on its foundation on September 16, 2026. By October 10 the roof was on and the house wrapped. Siding, the covered porch and interior fit-up follow, with completion expected in spring 2027.</p></div>
<div><div class="facts" style="margin-top:0"><div><b>3</b><span>Bedrooms</span></div><div><b>2</b><span>Full baths</span></div><div><b>1,630</b><span>Approx. sq ft, from plans</span></div><div><b>2-car</b><span>Attached garage</span></div></div>
{HUNTER_SPEC}</div></div></section>
<section class="band-paper tight"><div class="wrap"><p class="kicker">On site</p><h2>Set, and taking shape</h2><div class="hair"></div>{gallery(GMODEL,"model",[])}
<p class="note" style="margin-top:14px">Photographed October 10, 2026. Aerial views are from a drone above the property and do not represent the view from any home.</p>
<div class="split top" style="margin-top:36px"><div><h3>How it will finish</h3><p>The rendering below shows The Hunter as designed: siding with shake-style gables, stone accents and a covered porch with tapered columns. Landscaping, driveway and background are illustrative, and the finished home may differ.</p></div><div><img src="assets/img/model/hunter-rendering_1536.jpg" alt="Artist's rendering of The Hunter as it will look when finished" loading="lazy"></div></div></div></section>
{PROGRESS}
<section><div class="wrap split top"><div><p class="kicker">Build with us</p><h2>Your home, on your lot</h2><div class="hair"></div>
<p>Five single-family homesites are part of Phase One, with eighteen more lots planned for Phase Two. Future homes are built under the developer's construction manager, who works with each buyer from plan selection through final fit-up.</p>
<p>Single-family homesites are offered at $115,000. {tbd("standard features, options list and home package pricing")}</p></div>
<div class="people"><div class="person"><b>Charles Allen</b><span>Construction manager, Construction Management &amp; Estimating<br>PO Box 71, Madison, NH 03849</span><a href="tel:+16033878917">603-387-8917</a><a href="mailto:constructionmanager6426@aol.com">constructionmanager6426@aol.com</a></div></div></div></section>
{cta()}'''
write("hunter.html",page("hunter.html","The Hunter model home","The Hunter, a single-level model home at Twin Peaks Village.",hunter_body,
 hero("assets/img/model/DJI_0419_2000.jpg","The model home","The Hunter","Three bedrooms, two baths and a two-car garage on one level. Set on its foundation September 16, 2026, with completion expected in spring 2027.",credit="Photographed October 10, 2026, roof on and house wrapped. Siding, porch and finishes to follow.")))

# ---------------- LOCATION
def place(n,d,mi,mins,src="est"):
    return f'<tr><th scope="row">{n}</th><td>{d}</td><td class="num">{mi}</td><td class="num">{mins}</td></tr>'
location_body=f'''
<section><div class="wrap split top"><div><p class="kicker">Getting here</p><h2>Just south of the junction</h2><div class="hair"></div>
<p class="lede">Twin Peaks Village is on Solar Spring Circle in Carroll, New Hampshire 03595. From the intersection of US Route 3 and US Route 302 in Twin Mountain, head south on Route 3. Solar Spring Circle is about three tenths of a mile on the left.</p>
<p class="note">Directions from the Horizons Engineering plans on file.</p>
{tbdblock("Location map","Branded map showing the village, Routes 3 and 302, and the destinations below.")}</div>
<div><img src="assets/img/site/DJI_0498_2000.jpg" alt="Aerial view of Twin Peaks Village with the mountains beyond" loading="lazy"></div></div></section>
<section class="band-paper"><div class="wrap"><p class="kicker">Nearby</p><h2>What is close at hand</h2><div class="hair"></div>
<div class="scroll"><table class="spec drive"><thead><tr><th scope="col">Destination</th><th scope="col">What is there</th><th scope="col" class="num">Miles</th><th scope="col" class="num">Drive</th></tr></thead><tbody>
{place("Ammonoosuc River","Fishing and paddling, right in the village","1","3 min")}
{place("Bretton Woods","Alpine and Nordic skiing, golf and four-season resort activities","4","10 min")}
{place("Bethlehem","Main Street dining, galleries and golf","9","15 min")}
{place("Crawford Notch","Trailheads at the top of the notch, with the state park and waterfalls a few miles beyond","9","15 min")}
{place("Cannon Mountain and Franconia Notch State Park","Skiing, the aerial tramway, Echo Lake and the notch trail network","11","15 min")}
{place("Mount Washington Cog Railway","The mountain-climbing railway to the summit of Mount Washington","11","18 min")}
{place("Presidential Range trailheads","Ammonoosuc Ravine and Jewell trails to Mount Washington and the northern peaks","11","18 min")}
{place("Littleton","Dining, shopping, hospital and services","17","25 min")}
</tbody></table></div>
<p class="note" style="margin-top:16px">Approximate drive times from Solar Spring Circle in normal conditions; winter weather and peak weekends add time. Bretton Woods, Cannon Mountain and Cog Railway figures are those published by the Twin Mountain-Bretton Woods Chamber of Commerce; the rest are mapping estimates. Places are listed for geographic reference only. Twin Peaks Village is not affiliated with any resort, railway or park.</p></div></section>
<section><div class="wrap split top"><div><p class="kicker">Winter</p><h2>Snowmobile corridor trails</h2><div class="hair"></div>
<p class="lede">New Hampshire's snowmobile corridor network runs through Twin Mountain, with trails passing just north of Route 3 across from the village.</p>
<p>Trail routes, openings and conditions change through the season. The New Hampshire Snowmobile Association keeps a live interactive map of the statewide system.</p>
<div class="btns"><a class="btn dark" href="https://slednh.evtrails.com/#" target="_blank" rel="noopener">Open the NH trail map</a></div>
<p class="note" style="margin-top:16px">Riders should confirm legal access routes and current conditions with the local club before riding. {tbd("access route from the village to the corridor trail")}</p></div>
<div><figure style="margin:0;background:#fff;border:1px solid var(--rule);padding:10px"><img src="assets/img/site/snowmobile-trail-map.jpg" alt="Map of snowmobile corridor trails around Twin Peaks Village in Twin Mountain" loading="lazy" style="aspect-ratio:auto"></figure>
<p class="note" style="margin-top:10px">Corridor trails shown in magenta. For reference only.</p></div></div></section>
<section><div class="wrap"><p class="kicker">On the horizon</p><h2>The Presidential Range from above the village</h2><div class="hair"></div>
{gallery([g for g in GSITE if g[0] in ("DJI_0500","DJI_0498","DJI_0499","DJI_0495")],"site",[])}
<p class="note" style="margin-top:14px">Aerial photographs taken by drone above the property. Views from ground level and from individual homes vary. {tbd("foliage and winter photography")}</p></div></section>
{cta()}'''
write("location.html",page("location.html","Location","Twin Mountain, New Hampshire: between Franconia Notch and Crawford Notch.",location_body,
 hero("assets/img/site/DJI_0500_2000.jpg","Location","Between two notches","Twin Mountain sits where Routes 3 and 302 meet, with Bretton Woods, Cannon Mountain and the Presidential Range all around.",short=True)))

# ---------------- DOCUMENTS
documents_body=f'''<section><div class="wrap narrow"><p class="kicker">Offering package</p><h2>Documents</h2><div class="hair"></div>
<p class="lede">Everything a buyer or buyer's agent needs, in one place. Documents are added here as they are finalized.</p>
<h4 style="margin-top:36px">281 Solar Spring Circle</h4><div class="doclist">{doc("Floor plans with dimensions","CubiCasa, all levels","docs/281-solar-spring-circle-floor-plans.pdf")}{doc("State-approved septic plan","NHDES eCA2021112215","docs/281-solar-spring-circle-septic-plan.pdf")}{doc("Property brochure","In production")}{doc("Seller's property disclosure","Duplex, September 25, 2026","docs/property-disclosure-duplex.pdf")}</div>
<h4 style="margin-top:36px">37 Solar Spring Circle</h4><div class="doclist">{doc("Floor plans with dimensions","CubiCasa, all levels","docs/37-solar-spring-circle-floor-plans.pdf")}{doc("State-approved septic plan","NHDES eCA2023082407","docs/37-solar-spring-circle-septic-plan.pdf")}{doc("Accessibility feature sheet","In production")}{doc("Property brochure","In production")}{doc("Seller's property disclosure","Duplex, September 25, 2026","docs/property-disclosure-duplex.pdf")}</div>
<h4 style="margin-top:36px">Single-family homesites</h4><div class="doclist">{doc("Seller's land disclosure","September 25, 2026","docs/property-disclosure-land.pdf")}{doc("Seller's property disclosure","Single-family residence, September 25, 2026","docs/property-disclosure-single-family.pdf")}</div>
<h4 style="margin-top:36px">The village</h4><div class="doclist">{doc("Certificate of registration","NH Attorney General, RSA 356-A, issued September 16, 2026","docs/nh-certificate-of-registration.pdf")}{doc("Purchase and sale agreement","Standard form with addenda, September 26, 2026","docs/purchase-and-sale-agreement.pdf")}{doc("Limited warranty","Echo Lake Investments, LLC, September 26, 2026","docs/limited-warranty.pdf")}{doc("Warranty deed","Form of deed, September 26, 2026","docs/warranty-deed-form.pdf")}{doc("Declaration of covenants, restrictions, reservations and bylaws","Final form, September 23, 2026, to be recorded at the Coos County Registry of Deeds","docs/hoa-declaration-and-bylaws.pdf")}{doc("Association budget","2026, Phase One, signed","docs/hoa-budget-2026-phase-1.pdf")}{doc("Association rules","Effective October 1, 2026, signed","docs/hoa-rules-2026.pdf")}{doc("Association disclosure rider","September 25, 2026","docs/hoa-disclosure-rider.pdf")}<div class="doc"><div><b>Interactive site plan</b><span>Phase One, lot by lot</span></div><a href="village.html#site-plan">Open</a></div><div class="doc"><div><b>Ownership calculator</b><span>Own &amp; Earn: monthly cost and rental income for either duplex, with 2026 taxes and dues</span></div><a href="own-and-earn.html#calculator">Open</a></div><div class="doc"><div><b>Town assessment records and tax maps</b><span>Town of Carroll property cards, on the town&rsquo;s mapping site. 2026 tax rate $12.82 per $1,000</span></div><a href="https://www.axisgis.com/CarrollNH/" target="_blank" rel="noopener">Open</a></div>{doc("Engineered site plan set","Horizons Engineering, Echo Lake Subdivision Phase I, PDF, 12.7 MB","docs/echo-lake-subdivision-phase-1-site-plan.pdf")}{doc("Construction specification","Westchester Modular Homes duplex and Hunter specifications")}{doc("Community offering package","In production, pending association documents")}</div>
</div></section>{cta()}'''
write("documents.html",page("documents.html","Documents","Offering documents for Twin Peaks Village.",documents_body))

# ---------------- CONTACT
contact_body=f'''<section><div class="wrap split top"><div><p class="kicker">Inquire</p><h2>Request a showing or the offering package</h2><div class="hair"></div>
<form name="inquiry" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="thanks.html">
<input type="hidden" name="form-name" value="inquiry"><p hidden><label>Leave this empty <input name="bot-field"></label></p>
<div class="two"><label for="f-name">Name<input id="f-name" name="name" required autocomplete="name"></label><label for="f-email">Email<input id="f-email" type="email" name="email" required autocomplete="email"></label></div>
<div class="two"><label for="f-phone">Phone<input id="f-phone" type="tel" name="phone" autocomplete="tel"></label><label for="f-interest">I am interested in<select id="f-interest" name="interest"><option>281 Solar Spring Circle</option><option>37 Solar Spring Circle</option><option>295 Solar Spring Circle</option><option>The Hunter model home</option><option>A single-family homesite</option><option>Owning a duplex and renting one or both homes</option><option>Renting a home at 281 or 37 Solar Spring Circle</option><option>The village in general</option></select></label></div>
<div class="two"><label for="f-agent">Are you working with an agent?<select id="f-agent" name="agent"><option>No</option><option>Yes</option><option>I am an agent</option></select></label><label for="f-when">Timing<select id="f-when" name="timing"><option>Ready now</option><option>Within 6 months</option><option>6 to 12 months</option><option>Just looking</option></select></label></div>
<label for="f-msg">Message<textarea id="f-msg" name="message"></textarea></label>
<div><button class="btn fill" style="color:var(--forest-deep)" type="submit">Send inquiry</button></div>
<p class="note">Your inquiry goes to the listing agents at Badger Peabody &amp; Smith Realty. We do not share your information.</p></form></div>
<div><div class="people" style="grid-template-columns:1fr">
<div class="person"><b>Keegan Rice</b><span>REALTOR&reg;, NH Lic. #072031 &middot; Badger Peabody &amp; Smith Realty</span><a href="tel:+16033487261">603-348-7261</a><a href="mailto:KeeganR@BadgerPeabodySmith.com">KeeganR@BadgerPeabodySmith.com</a></div>
<div class="person"><b>Matthew Penner</b><span>Associate Broker, NH Lic. #067058 &middot; Badger Peabody &amp; Smith Realty</span><a href="tel:+16037145148">603-714-5148</a><a href="mailto:MatthewP@BadgerPeabodySmith.com">MatthewP@BadgerPeabodySmith.com</a></div>
<div class="person"><b>Badger Peabody &amp; Smith Realty</b><span>383 Main Street, PO Box 789, Franconia, NH 03580 &middot; 603-823-5700<br>Bretton Woods office &middot; 603-259-0210</span></div></div></div></div></section>'''
write("contact.html",page("contact.html","Inquire","Contact the listing agents for Twin Peaks Village.",contact_body))
write("thanks.html",page("thanks.html","Thank you","",'<section><div class="wrap narrow"><p class="kicker">Received</p><h2>Thank you</h2><div class="hair"></div><p class="lede">Your inquiry is on its way to Keegan Rice and Matthew Penner. One of us will be in touch shortly.</p><div class="btns"><a class="btn dark" href="index.html">Back to the village</a></div></div></section>'))

# ---------------- LEGAL
legal_body=f'''<section><div class="wrap narrow"><p class="kicker">Legal</p><h2>Disclosures</h2><div class="hair"></div>
{tbdblock("This page is a draft for Attorney Andy Sullivan","Every paragraph below is proposed wording and should be replaced or approved by counsel before the site is public.")}
<h3 style="margin-top:36px">Land sales registration</h3><p>Twin Peaks Village, Phase 1 (Carroll tax map 206, lots 58 and 58.1 through 58.8) is registered with the New Hampshire Department of Justice, Consumer Protection and Antitrust Bureau, under RSA 356-A, NHDOJ No. 2026184379, certificate issued September 16, 2026 and recorded at the Coos County Registry of Deeds, Book 1714, Page 293. Issuance of the certificate does not mean any public agency recommends the subdivision. New Hampshire law gives a purchaser an unqualified right to cancel a purchase and sale agreement within five days, as set out in the agreement. {tbd("counsel to confirm this wording satisfies RSA 356-A advertising requirements")}</p>
<h3>Accuracy</h3><p>Information on this site comes from the seller, public records, engineering plans, the manufacturer's drawings and on-site scans, as noted on each page. It is believed accurate but is not guaranteed, and it may change without notice. Square footage and dimensions are approximate. Buyers should verify anything material to their decision.</p>
<h3>Images</h3><p>Photographs were taken at the property on August 31, September 1 and October 10, 2026. Images labeled "virtually staged" contain digital furnishings that are not included in the sale. Twilight images have a digitally enhanced sky. The image of The Hunter is an artist's rendering; landscaping, paving and background scenery are illustrative and the finished home may differ. Aerial views are from a drone above the property and do not represent the view from any home.</p>
<h3>Association and use</h3><p>All homes are subject to the declaration, bylaws, rules and budget of the Twin Peaks Village Homeowners&rsquo; Association. The declaration, bylaws, rules and budget are on the Documents page; the declaration will be recorded at the Coos County Registry of Deeds before the first lot is conveyed. Municipal zoning and ordinances of the Town of Carroll apply.</p>
<h3>Rental income and the ownership calculator</h3><p>The Own &amp; Earn calculator performs arithmetic on figures the visitor enters. Its starting figures are the 2026 Town of Carroll tax bills, the 2026 association budget, market data published by the third parties named on that page as of the dates shown, and estimates labeled as estimates. Nothing on this site is a projection, representation or guarantee of rental income, occupancy, expenses, financing terms, appreciation or investment return, and no purchase should be made in reliance on any such figure. Short-term rentals are subject to Town of Carroll registration and to the New Hampshire Meals and Rooms (Rentals) Tax; rules, rates and taxes change. Buyers should consult their own lender, attorney, tax adviser and insurance agent.</p>
<h3>Brokerage</h3><p>Twin Peaks Village is exclusively listed by Badger Peabody &amp; Smith Realty. The listing agents represent the seller, and the firm serves as escrow agent under the purchase and sale agreement. Badger Peabody &amp; Smith Realty, 383 Main Street, PO Box 789, Franconia, NH 03580, 603-823-5700.</p>
<h3>Fair housing</h3><p>We are pledged to the letter and spirit of the Fair Housing Act and the New Hampshire Law Against Discrimination. Homes at Twin Peaks Village are offered without regard to race, color, religion, sex, disability, familial status, national origin, age, marital status, sexual orientation or gender identity.</p>
</div></section>'''
write("legal.html",page("legal.html","Legal and disclosures","Disclosures for Twin Peaks Village.",legal_body))

# ---------------- OWN & EARN
write("own-and-earn.html",page("own-and-earn.html","Own & Earn: the duplex ownership calculator","Live in one home and rent the other, or rent both. Run the numbers for the duplex residences at Twin Peaks Village with 2026 taxes and dues.",
 ownearn_page.body(spec,cta),
 hero("assets/img/37/DJI_0490_2000.jpg","Own &amp; Earn","Live in one. Let the other earn.","Two complete four-bedroom homes in one building. Rent one, rent both or keep both, and run the numbers yourself with the real 2026 taxes and dues.",
 credit="37 Solar Spring Circle after paving, fall 2026.",short=True,cls="scrim",btns='<div class="btns"><a class="btn fill" href="#calculator">Open the calculator</a><a class="btn" href="#market">See the rental market</a></div>'),scripts="calc.js"))

# ---------------- 404 (Netlify serves /404.html for any missing address; root-relative links so it works at any depth)
PAGES_404=page("404.html","Page not found","",'<section><div class="wrap narrow"><p class="kicker">Not found</p><h2>That page is not here</h2><div class="hair"></div><p class="lede">The address may have changed as the village has grown. These will get you where you were going.</p><div class="btns"><a class="btn dark" href="/residences.html">Residences</a><a class="btn dark" href="/own-and-earn.html">Own &amp; Earn</a><a class="btn dark" href="/documents.html">Documents</a><a class="btn dark" href="/contact.html">Inquire</a></div></div></section>',pre="/")
open(os.path.join(DIST,"404.html"),"w").write(PAGES_404)

# ---------------- static
shutil.copy(os.path.join(ROOT,"src/calc.js"),os.path.join(DIST,"assets/calc.js"))
shutil.copy(os.path.join(ROOT,"src/site.css"),os.path.join(DIST,"assets/site.css"))
shutil.copy(os.path.join(ROOT,"src/site.js"),os.path.join(DIST,"assets/site.js"))
if LIVE:
    open(os.path.join(DIST,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nDisallow: /thanks.html\nSitemap: {SITE}sitemap.xml\n")
    open(os.path.join(DIST,"_headers"),"w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n/assets/*\n  Cache-Control: public, max-age=604800\n/docs/*\n  Cache-Control: public, max-age=86400\n")
    urls=[u for u in PAGES if u!="thanks.html"]
    open(os.path.join(DIST,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}{'' if u=='index.html' else u}</loc></url>" for u in urls)+"</urlset>\n")
else:
    open(os.path.join(DIST,"robots.txt"),"w").write("User-agent: *\nDisallow: /\n")
    open(os.path.join(DIST,"_headers"),"w").write("/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/assets/*\n  Cache-Control: public, max-age=604800\n")
open(os.path.join(ROOT,"netlify.toml"),"w").write('[build]\n  publish = "dist"\n  command = ""\n')
print("built")
