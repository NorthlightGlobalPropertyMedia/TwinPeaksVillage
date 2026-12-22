"""Own & Earn page body. Copy facts trace to the offering documents, the town's 2026 tax bills and assessment records,
and the dated third-party sources in ownearn.SRC. build.py supplies spec() and cta()."""
import html
import ownearn as oe
e = html.escape
M = oe.money

def a(key, text=None):
    t, u = oe.SRC[key]
    return f'<a href="{u}" target="_blank" rel="noopener">{text or t}</a>'

def field(f, extra="", cls=""):
    fid, label, mn, mx, step, dv, pre, suf, grp, hint = f
    pre_h = f"<i>{pre}</i>" if pre else ""; suf_h = f"<i>{suf}</i>" if suf else ""
    hint_h = f'<p class="oe-hint">{hint}</p>' if hint else ""
    return (f'<div class="oe-f{" " + cls if cls else ""}"><div class="oe-fh"><label for="oe-n-{fid}">{label}</label>'
            f'<span class="oe-num">{pre_h}<input type="text" id="oe-n-{fid}" value="{dv:,}" inputmode="decimal" autocomplete="off">{suf_h}</span></div>'
            f'<input type="range" id="oe-r-{fid}" min="{mn}" max="{mx}" step="{step}" value="{dv}" aria-label="{e(label)}, slider">'
            f'{extra}{hint_h}</div>')

FM = {f[0]: f for f in oe.FIELDS}
def sel(id_, label, options, value):
    return (f'<label class="oe-sel" for="{id_}">{label}<select id="{id_}">' +
            "".join(f'<option value="{v}"{" selected" if v == value else ""}>{e(t)}</option>' for v, t in options) + '</select></label>')

def season_chart():
    top = 65.0
    bars = "".join(f'<div class="b" style="--v:{v / top * 100:.1f}%"><span class="n">{v:.0f}%</span><i></i><span class="m">{m}</span></div>' for m, v in oe.SEASON)
    rows = "".join(f"<tr><th scope=\"row\">{m}</th><td>{v:.1f}%</td></tr>" for m, v in oe.SEASON)
    desc = "Share of nights booked each month across Twin Mountain Airbnb listings, November 2025 to October 2026: " + ", ".join(f"{m} {v:.0f} percent" for m, v in oe.SEASON) + "."
    return (f'<figure class="oe-chart"><figcaption><b>Nights booked, month by month</b>Share of available nights occupied across Twin Mountain listings, November 2025 to October 2026</figcaption>'
            f'<div class="bars" role="img" aria-label="{e(desc)}">{bars}</div>'
            f'<details><summary>Show these figures as a table</summary><table class="spec"><tbody>{rows}</tbody></table></details>'
            f'<p class="note">Source: {a("airroi","AirROI")}, Airbnb listings in Twin Mountain, updated November 30, 2026. Two peaks, ski season and midsummer through foliage, with the quiet weeks in March through May.</p></figure>')

def body(spec, cta):
    d = oe.compute(oe.state())                      # live in one, long-term tenant in the other, at the starting numbers
    s2 = oe.compute(oe.state(ub="str"))
    both = oe.compute(oe.state(ua="ltr", ub="ltr", down=25))
    b281, b37 = oe.BUILDINGS["281"], oe.BUILDINGS["37"]
    presets = "".join(f'<button type="button" data-ua="{x}" data-ub="{y}" aria-pressed="false"><span class="t">{e(t)}</span><span class="v"></span></button>' for x, y, t in oe.PRESETS)
    downs = "".join(f'<button type="button" data-down="{v}" aria-pressed="false">{t}</button>' for v, t in [(5, "5%"), (20, "20%"), (25, "25%"), (100, "Cash")])
    terms = "".join(f'<button type="button" data-term="{v}" aria-pressed="false">{v} years</button>' for v in (30, 20, 15))
    str_nights = round(0.42 * 365)
    return f'''
<section><div class="wrap split top">
<div><p class="kicker">Why a duplex</p><h2>Two front doors, one purchase</h2><div class="hair"></div>
<p class="lede">Each duplex at Twin Peaks Village is sold whole: one building on one lot, to one owner. Inside are two complete four-bedroom homes, each with its own entrance, garage, basement, heating system, and electric and propane meters.</p>
<p>One-hour fire separation and a 56 STC sound-rated wall stand between the two homes, so the household next door lives independently. The association places no restriction on renting, long-term or short-term, and dues are $40 a month.</p>
<div class="btns"><a class="btn fill" style="color:var(--forest-deep)" href="#calculator">Run your numbers</a><a class="btn dark" href="residences.html">See the residences</a></div></div>
<div class="oe-paths">
<div><b>Live in one, rent the other</b><p>A long-term tenant or short-term guests next door pay part of your cost of owning, and you are close enough to look after the place yourself.</p></div>
<div><b>Rent both</b><p>Hold the building as an investment: two long-term leases, two short-term rentals, or one of each.</p></div>
<div><b>Keep both</b><p>Room for family and friends under one roof, each household behind its own front door. A duplex can also be converted to a condominium and one half sold, subject to local approval.</p></div>
</div></div>
<div class="wrap"><div class="facts"><div><b>$895,000</b><span>Each duplex building</span></div><div><b>4 + 4</b><span>Bedrooms, two homes</span></div><div><b>{M(d["pi"])}</b><span>Monthly principal and interest, 20% down at 6.75%</span></div><div><b>{d["cover_pi"]:.0f}%</b><span>Of that payment covered by $3,000 rent</span></div><div><b>$40</b><span>Association dues a month</span></div></div>
<p class="note">Example at the calculator&rsquo;s starting numbers: $895,000 price, 20 percent down, a 30-year fixed loan at 6.75 percent, and one home rented long-term at $3,000 a month less a 5 percent vacancy allowance. An illustration, not a projection. Change every number below.</p></div>
</section>

<section class="band-paper" id="calculator"><div class="wrap">
<p class="kicker">Run your own numbers</p><h2>The ownership calculator</h2><div class="hair"></div>
<p class="lede">Choose a residence, say how you would use each home, and move the sliders. Taxes and dues are the real 2026 figures. Everything else is yours to set.</p>
<div class="oe" id="oe">
<div class="oe-in">
<fieldset class="oe-g"><legend>The residence, and how you would use each home</legend>
{sel("oe-b", "Residence", [(k, v["addr"]) for k, v in oe.BUILDINGS.items()], "281")}
<p class="oe-hint" id="oe-o-side"></p>
<div class="oe-pair">
{sel("oe-ua", "Unit A", oe.USES, "live")}
{sel("oe-ub", "Unit B", oe.USES, "ltr")}
</div>
<p class="oe-sub2">Or start from a common plan. Each shows its result at your current numbers.</p>
<div class="oe-presets" id="oe-presets">{presets}</div>
</fieldset>

<fieldset class="oe-g"><legend>Purchase and financing</legend>
<div class="oe-fields">
{field(FM["price"])}
{field(FM["down"], f'<div class="oe-chips" role="group" aria-label="Common down payments">{downs}</div><p class="oe-hint oe-live" id="oe-o-down"></p>')}
{field(FM["rate"], f'<div class="oe-chips" role="group" aria-label="Loan term">{terms}</div>')}
{field(FM["cc"])}
</div>
</fieldset>

<fieldset class="oe-g" id="oe-g-ltr"><legend>Long-term rental</legend>
<div class="oe-fields">
{field(FM["rent"])}
{field(FM["vac"])}
</div>
</fieldset>

<fieldset class="oe-g" id="oe-g-str" hidden><legend>Short-term rental</legend>
<div class="oe-fields">
{field(FM["adr"])}
{field(FM["nights"], '<p class="oe-hint oe-live" id="oe-o-occ"></p>')}
{field(FM["pf"])}
{field(FM["mg"])}
</div>
<p class="oe-sub2">Yearly costs you carry on each short-term home. A long-term tenant pays their own utilities.</p>
<div class="oe-fields">
{field(FM["prop"])}{field(FM["elec"])}{field(FM["water"])}{field(FM["net"])}{field(FM["sup"])}{field(FM["furn"])}
</div>
</fieldset>
<p class="oe-hint" id="oe-g-none" hidden>Neither home is rented in this plan, so there is no rental income to set. Choose a rental use above to open the rent controls.</p>

<fieldset class="oe-g"><legend>The cost of owning</legend>
<div class="oe-fields">
<div class="oe-f"><div class="oe-fh"><span class="oe-lab">Property taxes</span><b class="oe-fix" id="oe-o-tax"></b></div><p class="oe-hint" id="oe-o-taxd"></p></div>
<div class="oe-f"><div class="oe-fh"><span class="oe-lab">Association dues</span><b class="oe-fix">$40 a month</b></div><p class="oe-hint">2026 budget. Covers road maintenance, plowing, lawn care, drainage and a capital reserve.</p></div>
{field(FM["ins"])}
{field(FM["upk"])}
</div>
</fieldset>
<ul class="oe-notes" id="oe-o-notes"></ul>
<button type="button" class="oe-reset" id="oe-reset">Reset to the starting numbers</button>
</div>

<aside class="oe-out" id="oe-out" aria-label="Results">
<p class="kicker" id="oe-o-scn"></p>
<p class="oe-big-l" id="oe-o-hl"></p>
<p class="oe-big" id="oe-o-hv"></p>
<p class="oe-hs" id="oe-o-hs"></p>
<div class="oe-meter" id="oe-o-meter" role="img" aria-label=""><span id="oe-o-bar"></span></div>
<div class="oe-meter-k"><span id="oe-o-k1"></span><span id="oe-o-k2"></span></div>
<table class="oe-t"><tbody id="oe-o-tb"></tbody></table>
<dl class="oe-m" id="oe-o-m"></dl>
<div class="btns"><a class="btn fill" id="oe-ask" href="contact.html">Ask about this plan</a><button type="button" class="btn" id="oe-copy">Copy a link to it</button></div>
<p class="oe-vh" id="oe-live" aria-live="polite"></p>
</aside>
</div>
<p class="note oe-fine">The calculator is arithmetic on the numbers you enter, before income taxes. It is not a projection or a promise of rent, occupancy, costs or financing. The sources for every starting number, and what is not counted, are set out below.</p>
<button type="button" class="oe-bar" id="oe-bar" aria-label="Jump to the result"><span id="oe-bar-l"></span><b id="oe-bar-v"></b><i>Breakdown</i></button>
<script type="application/json" id="oe-data">{oe.data_json()}</script>
<noscript><p class="note">The calculator needs JavaScript. At its starting numbers, a $716,000 loan at 6.75 percent for 30 years costs {M(d["pi"])} a month in principal and interest; with 2026 taxes, dues, and estimated insurance and upkeep, the building costs {M(d["cost"])} a month to own, and $3,000 of long-term rent less 5 percent vacancy brings the owner&rsquo;s net cost to {M(-d["net"])}.</p></noscript>
</div></section>

<section class="band-forest" id="market"><div class="wrap">
<p class="kicker">The short-term market</p><h2>What Twin Mountain rentals have earned</h2><div class="hair"></div>
<div class="split top">
<div><p class="lede">Two independent data services track short-term rentals in the Twin Mountain market. Neither is a forecast for these homes. Together they show the range this market has supported over the past year.</p>
<h4>The whole market, every size</h4>
<div class="facts compact"><div><b>269</b><span>Active listings</span></div><div><b>$418</b><span>Average nightly rate</span></div><div><b>42%</b><span>Occupancy</span></div><div><b>$51,600</b><span>Average yearly revenue</span></div></div>
<p class="note">{a("airdna","AirDNA")}, Twin Mountain market: listings on Airbnb, Vrbo and Booking.com as of November 2026, trailing twelve months. Read December 22, 2026.</p>
<h4 style="margin-top:28px">Four-bedroom homes</h4>
<div class="facts compact"><div><b>13</b><span>Homes in the sample</span></div><div><b>$471</b><span>Average nightly rate</span></div><div><b>42%</b><span>Occupancy</span></div><div><b>$72,400</b><span>Median yearly revenue</span></div></div>
<p class="note">{a("airroi","AirROI")}, Twin Mountain: entire four-bedroom homes on Airbnb, twelve months to November 2026, updated November 30, 2026. Thirteen homes is a small sample, and the figures do not separate homes by location, views or amenities.</p>
<p>The calculator starts lower than the four-bedroom figures: $425 a night for 135 nights, about {M(425 * 135)} a year before fees. Forty-two percent occupancy would be about {str_nights} nights.</p></div>
<div>{season_chart()}</div>
</div></div></section>

<section><div class="wrap split top">
<div><p class="kicker">Before you count on it</p><h2>The rules that apply</h2><div class="hair"></div>
<p class="lede">Renting is allowed here. It is also regulated, taxed and financed differently from a home you simply live in. These are the rules as published on the dates shown.</p>
<p>They change. Confirm each with the town, the state, your lender and your attorney before you rely on it.</p>
<figure class="oe-fig"><img src="assets/img/281/DJI_0492_2000.jpg" alt="Rear of 281 Solar Spring Circle from the air, with a patio for each home and the mountains on the horizon" loading="lazy"><figcaption>281 Solar Spring Circle from the rear: a patio and a lawn for each home. Aerial view from a drone above the property.</figcaption></figure></div>
<div>{spec([
 ("The association", "The declaration, bylaws and rules contain no rental restriction, long-term or short-term, and the seller&rsquo;s disclosure reports none.", "Declaration; association rules; HOA disclosure rider, item 4"),
 ("Town of Carroll", f"Short-term rentals must be registered with the town, under rules voters adopted at the 2025 Town Meeting. The registration form is on the {a('forms','town&rsquo;s forms page')}. Fees and inspection requirements can change at Town Meeting.", "Town of Carroll short-term rental registration form; zoning ordinance, section 202"),
 ("State of New Hampshire", f"The 8.5 percent Meals and Rooms (Rentals) Tax applies to stays of 184 nights or fewer. Rental operators need a license from the {a('dra','Department of Revenue Administration')}. {a('abnbtax','Airbnb collects and remits')} the tax on its own bookings.", "NH DRA; Airbnb, read December 22, 2026"),
 ("Booking fees", f"Airbnb moved to a single host service fee of 15.5 percent in 2026. A full-service manager adds roughly 20 to 40 percent of rental revenue, most often 25 to 35 percent, according to one 2026 compilation of published fee ranges.", f"{a('abnbfee','Airbnb, October 13, 2026')}; {a('mgmt','RapidEye, published July 13, 2026')}"),
 ("Financing", f"Fannie Mae&rsquo;s current matrix allows up to 95 percent financing on a two-unit home you live in and up to 75 percent on a two-unit investment purchase. Its second-home loans are for one-unit properties, so a duplex is financed as a principal residence or as an investment. Each lender sets its own terms.", f"{a('fnma','Fannie Mae Eligibility Matrix, April 1, 2026')}; {a('fnmaocc','Selling Guide B2-1.1-01, November 4, 2026')}"),
 ("Interest rates", f"Freddie Mac&rsquo;s weekly survey put the average 30-year fixed rate at 7.15 percent on December 17, 2026. The calculator opens at 6.75 percent, the listing agents&rsquo; working assumption. Set it to the rate you are quoted; investment loans usually price higher.", f"{a('pmms','Freddie Mac PMMS, December 17, 2026')}"),
 ("Condominium conversion", "Dividing a duplex into two condominium units and selling one would need approvals and legal work. Treat it as a possibility to explore with your attorney, not a given.", "Listing agents"),
])}</div></div></section>

<section class="band-paper"><div class="wrap narrow">
<p class="kicker">Show your work</p><h2>Where the starting numbers come from</h2><div class="hair"></div>
<p class="lede">Every slider opens on a figure with a source or on an estimate that says so. Here is each one.</p>
{spec([
 ("Purchase price", "$895,000, the list price of 281 and of 37 Solar Spring Circle.", "Listing agreement; MLS"),
 ("Property taxes", f"The actual 2026 bills. 281 Solar Spring Circle: ${b281['tax']:,.2f} on an assessment of {M(b281['assessed'])}. 37 Solar Spring Circle: ${b37['tax']:,.2f} on {M(b37['assessed'])}, its first year assessed with the building. The 2026 rate is ${oe.TAX_RATE} per $1,000, up from $12.08 in 2025. Assessments and rates change each year.", f"{a('town','Town of Carroll Tax Collector')}; town tax bills for 2025 and 2026; {a('gis','assessment records')} printed November 30, 2026"),
 ("Association dues", "$40 a month per lot.", "Association budget, 2026, signed"),
 ("Interest rate", "6.75 percent, 30-year fixed, the listing agents&rsquo; working assumption. Freddie Mac&rsquo;s national average was 7.15 percent the week of December 17, 2026.", f"{a('pmms','Freddie Mac')}"),
 ("Long-term rent", f"$3,000 a month, the listing agents&rsquo; estimate, set below the $3,250 a month plus utilities at which homes at 281 and 37 Solar Spring Circle are offered for rent today. Those are asking rents, not signed leases. For scale, HUD&rsquo;s FY 2027 Fair Market Rent for a four-bedroom home in Coos County, a county-wide benchmark for typical existing rentals, is $1,593.", f"Listing agents; {a('hud','HUD')}"),
 ("Vacancy", "5 percent, about two and a half weeks a year between tenants. An assumption.", ""),
 ("Nightly rate and nights", "$425 for 135 nights, 37 percent of the year. Both sit below the four-bedroom averages above and close to the whole-market figures.", f"{a('airdna','AirDNA')}; {a('airroi','AirROI')}"),
 ("Platform and management fees", "15.5 percent to the booking platform. Management opens at zero for an owner who looks after the rental personally; hiring a full-service manager adds roughly 20 to 40 percent of rental revenue.", f"{a('abnbfee','Airbnb')}"),
 ("Utilities on a short-term home", f"Placeholders from the listing agents, by the year, for each home: $1,200 for propane heat and hot water, $1,200 electric, $500 public water and $700 internet, plus an estimated $600 for supplies and trash. The homes have not been lived in, so there is no billing history, and real use will depend on the winter and on how often the home is booked. At the New Hampshire residential propane price of $3.86 a gallon for the week of December 14, 2026, $1,200 buys about {1200 / 3.864:,.0f} gallons. Move each slider to your own figure.", f"Listing agents; {a('eia','U.S. EIA')}"),
 ("Insurance, upkeep, furnishing, closing costs", "Estimates: $3,000 a year, $200 a month, $30,000 to furnish each short-term home, and 2 percent of the price. Replace them with quotes.", ""),
 ("How the measures are figured", "Net operating income is rent after vacancy, fees, the rental home&rsquo;s utilities, taxes, dues, insurance and upkeep, before the mortgage. Cap rate is net operating income divided by the price. Cash-on-cash return is the year&rsquo;s cash flow after the mortgage divided by the cash invested. Debt coverage is net operating income divided by the year&rsquo;s mortgage payments.", ""),
 ("Not counted", "Income taxes and tax benefits, mortgage insurance on loans with less than 20 percent down, utilities for a home you occupy or keep for guests, cleaning on a short-term rental (assumed to be covered by a cleaning fee charged to guests), and any change in the value of the property.", ""),
])}
<p class="note" style="margin-top:22px"><strong>Please read.</strong> This calculator is arithmetic. It adds, multiplies and subtracts the numbers you enter. It is not a projection, a representation or a guarantee of rent, occupancy, expenses, financing terms or investment return, and neither the seller nor Badger Peabody &amp; Smith Realty warrants any result. Rental markets, tax rates, interest rates and town and state rules change. Before you rely on any figure, speak with your lender, tax adviser, attorney and insurance agent, and confirm rental rules with the Town of Carroll. Market figures are those published by the named sources on the dates shown and are not specific to these homes.</p>
</div></section>
{cta()}'''
