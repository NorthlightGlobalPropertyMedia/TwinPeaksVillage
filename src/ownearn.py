"""Own & Earn: data, defaults and arithmetic for the duplex ownership calculator.
Every default below is either a fact with a dated source or a clearly labeled estimate the visitor can change.
The same numbers are embedded in the page as JSON for assets/calc.js, and compute() here mirrors the JavaScript, so the
static examples on the site and the live calculator cannot disagree. Before each release the two are run against each
other on a few thousand random inputs. Sources were read on December 22, 2026; see SRC for links.
To update: change AS_OF, TAX_RATE and the assessed/tax/bills figures in BUILDINGS when new tax bills come out, the
price when a list price changes, and SEASON and the figures in ownearn_page.py when the market data is refreshed."""
import json

AS_OF = "December 22, 2026"
HOA = 40.0                      # dollars per month per lot, 2026 association budget (signed)
TAX_RATE = 12.82                # Town of Carroll 2026 rate per $1,000 of assessed value (2025: 12.08)

# Town of Carroll assessment records printed November 30, 2026, and the 2026 tax bills on the town's payment portal.
BUILDINGS = {
 "281": {"addr": "281 Solar Spring Circle", "name": "The Dormer House", "price": 895000, "assessed": 556900, "tax": 7139.46,
         "side": "4 bedrooms, 3 full baths, about 1,792 sq ft and a two-car garage", "bills": "July $3,363.68 and December $3,775.78",
         "link": "residences/281-solar-spring-circle.html",
         "note": "Either home at 281 Solar Spring Circle is offered for rent today at $3,250 a month plus utilities."},
 "37":  {"addr": "37 Solar Spring Circle", "name": "The Colonial at the Gate", "price": 895000, "assessed": 507800, "tax": 6510.00,
         "side": "4 bedrooms, 2 full baths, an accessible main level and an attached garage", "bills": "July $456.02 and December $6,053.98",
         "link": "residences/37-solar-spring-circle.html",
         "note": "Unit A at 37 Solar Spring Circle is offered for rent today at $3,250 a month plus utilities."},
}

USES = [("live", "I will live here"), ("ltr", "Long-term rental"), ("str", "Short-term rental"), ("own", "Family and guests, no rent")]

# id, label, min, max, step, default, prefix, suffix, group, hint
FIELDS = [
 ("price", "Purchase price", 700000, 950000, 5000, 895000, "$", "", "buy", "Both residences are listed at $895,000."),
 ("down",  "Down payment", 0, 100, 1, 20, "", "%", "buy", ""),
 ("rate",  "Interest rate", 5, 9, 0.125, 6.75, "", "%", "buy", "Fixed rate. Use the figure your lender quotes."),
 ("cc",    "Closing costs", 0, 5, 0.25, 2, "", "%", "buy", "Share of the price paid at closing for title, lender and transfer costs. An estimate."),
 ("rent",  "Monthly rent", 1500, 4500, 50, 3000, "$", "", "ltr", "Tenant pays utilities."),
 ("vac",   "Vacancy allowance", 0, 15, 1, 5, "", "%", "ltr", "Rent set aside for the weeks between tenants."),
 ("adr",   "Nightly rate", 150, 800, 5, 425, "$", "", "str", "Average rate across the year, before fees."),
 ("nights","Nights booked a year", 0, 300, 5, 135, "", "", "str", ""),
 ("pf",    "Booking platform fee", 0, 20, 0.5, 15.5, "", "%", "str", "Airbnb charges hosts a single 15.5% service fee."),
 ("mg",    "Management fee", 0, 40, 1, 0, "", "%", "str", "0% if you manage it yourself. Full-service managers charge about 20% to 40% of rent."),
 ("prop",  "Propane, a year", 0, 6000, 50, 1200, "$", "", "str", "Heat and hot water. A placeholder until there is a billing history."),
 ("elec",  "Electric, a year", 0, 4000, 50, 1200, "$", "", "str", "A placeholder."),
 ("water", "Water, a year", 0, 2000, 25, 500, "$", "", "str", "Public water. A placeholder."),
 ("net",   "Internet, a year", 0, 2400, 25, 700, "$", "", "str", "A placeholder."),
 ("sup",   "Supplies and trash, a year", 0, 6000, 50, 600, "$", "", "str", "An estimate."),
 ("furn",  "Furnishing, one time", 0, 80000, 1000, 30000, "$", "", "str", "For each short-term home. Counts toward cash invested, not monthly cost."),
 ("ins",   "Insurance, a year", 1000, 8000, 100, 3000, "$", "", "own", "An estimate for the whole building. Get a quote for your use."),
 ("upk",   "Upkeep reserve, a month", 0, 800, 25, 200, "$", "", "own", "Set aside for maintenance. New construction with the seller's limited warranty."),
]
DEFAULTS = {f[0]: f[5] for f in FIELDS}
DEFAULTS.update({"b": "281", "ua": "live", "ub": "ltr", "term": 30})

PRESETS = [
 ("live", "ltr", "Live in one, long-term tenant in the other"),
 ("live", "str", "Live in one, short-term guests in the other"),
 ("ltr", "ltr", "Long-term tenants in both homes"),
 ("str", "str", "Short-term guests in both homes"),
 ("ltr", "str", "One long-term, one short-term"),
 ("live", "own", "Keep both homes for yourself"),
]

# Twin Mountain short-term rental market, as published. Occupancy by month for the seasonality chart.
SEASON = [("Nov", 35.8), ("Dec", 36.9), ("Jan", 38.1), ("Feb", 45.0), ("Mar", 25.6), ("Apr", 24.3),
          ("May", 28.0), ("Jun", 38.7), ("Jul", 48.5), ("Aug", 54.7), ("Sep", 41.1), ("Oct", 46.4)]

SRC = {
 "airdna": ("AirDNA, Twin Mountain market overview", "https://www.airdna.co/vacation-rental-data/app/us/new-hampshire/twin-mountain/overview"),
 "airroi": ("AirROI, Twin Mountain Airbnb data", "https://www.airroi.com/airbnb-data/united-states/new-hampshire/twin-mountain"),
 "pmms":   ("Freddie Mac Primary Mortgage Market Survey", "https://www.freddiemac.com/pmms"),
 "fnma":   ("Fannie Mae Eligibility Matrix", "https://singlefamily.fanniemae.com/media/47926/display"),
 "fnmaocc":("Fannie Mae Selling Guide B2-1.1-01, Occupancy Types", "https://selling-guide.fanniemae.com/sel/b2-1.1-01/occupancy-types"),
 "dra":    ("NH Department of Revenue Administration, Meals and Rooms (Rentals) Tax", "https://www.revenue.nh.gov/meals-rooms/"),
 "abnbtax":("Airbnb, occupancy tax collection in New Hampshire", "https://www.airbnb.com/help/article/2316"),
 "abnbfee":("Airbnb, How much does Airbnb charge hosts?", "https://www.airbnb.com/resources/hosting-homes/a/how-much-does-airbnb-charge-hosts-288"),
 "town":   ("Town of Carroll, Tax Collector", "https://townofcarrollnh.gov/departments/tax-collector/"),
 "forms":  ("Town of Carroll, forms and applications", "https://townofcarrollnh.gov/forms-and-applications/"),
 "gis":    ("Town of Carroll property maps and assessment records", "https://www.axisgis.com/CarrollNH/"),
 "hud":    ("HUD FY 2027 Fair Market Rents, Coos County", "https://www.huduser.gov/datasets/fmr/fmr2027/summary?year=2027&reporttype=county&counties=3300739940"),
 "eia":    ("U.S. Energy Information Administration, weekly residential propane prices", "https://www.eia.gov/dnav/pet/pet_pri_wfr_a_epllpa_prs_dpgal_w.htm"),
 "mgmt":   ("RapidEye, vacation rental management fee statistics", "https://rapideyeinspections.com/research/vacation-rental-management-fee-statistics/"),
}

def pmt(principal, rate_pct, years):
    if principal <= 0: return 0.0
    r = rate_pct / 1200.0; n = years * 12
    if r == 0: return principal / n
    return principal * r / (1 - (1 + r) ** -n)

def unit(use, s):
    """Monthly income for one side. Returns gross, deductions and net."""
    if use == "ltr":
        g = s["rent"]; v = g * s["vac"] / 100.0
        return {"gross": g, "less": v, "net": g - v}
    if use == "str":
        g = s["adr"] * s["nights"] / 12.0
        fees = g * (s["pf"] + s["mg"]) / 100.0
        util = (s["prop"] + s["elec"] + s["water"] + s["net"] + s["sup"]) / 12.0   # yearly figures for each short-term home
        return {"gross": g, "less": fees + util, "net": g - fees - util}
    return {"gross": 0.0, "less": 0.0, "net": 0.0}

def compute(s):
    b = BUILDINGS[s["b"]]
    loan = s["price"] * (1 - s["down"] / 100.0)
    pi = pmt(loan, s["rate"], s["term"])
    tax = b["tax"] / 12.0; ins = s["ins"] / 12.0
    fixed = tax + HOA + ins + s["upk"]
    ua = unit(s["ua"], s); ub = unit(s["ub"], s)
    income = ua["net"] + ub["net"]
    cost = pi + fixed
    nstr = (s["ua"] == "str") + (s["ub"] == "str")
    nrent = nstr + (s["ua"] == "ltr") + (s["ub"] == "ltr")
    cash = s["price"] * s["down"] / 100.0 + s["price"] * s["cc"] / 100.0 + nstr * s["furn"]
    noi = (income - fixed) * 12.0
    ds = pi * 12.0
    bal = loan; r = s["rate"] / 1200.0; prin = 0.0
    for _ in range(12):
        if bal <= 0: break
        p = pi - bal * r; prin += p; bal -= p
    return {"loan": loan, "pi": pi, "tax": tax, "hoa": HOA, "ins": ins, "upk": s["upk"], "fixed": fixed, "cost": cost,
            "ua": ua, "ub": ub, "income": income, "net": income - cost, "nstr": nstr, "nrent": nrent, "cash": cash,
            "noi": noi, "ds": ds, "cap": (noi / s["price"] * 100.0) if s["price"] else 0.0,
            "coc": ((noi - ds) / cash * 100.0) if cash > 0 else 0.0, "dscr": (noi / ds) if ds > 0 else None,
            "cover_pi": (income / pi * 100.0) if pi > 0 else None, "cover_all": (income / cost * 100.0) if cost > 0 else 0.0,
            "prin": prin}

def state(**kw):
    s = dict(DEFAULTS); s.update(kw); return s

def data_json():
    return json.dumps({
        "asOf": AS_OF, "hoa": HOA, "buildings": BUILDINGS, "uses": USES, "defaults": DEFAULTS,
        "fields": [{"id": f[0], "min": f[2], "max": f[3], "step": f[4], "def": f[5], "pre": f[6], "suf": f[7]} for f in FIELDS],
        "presets": [{"ua": a, "ub": b, "label": t} for a, b, t in PRESETS],
        "site": "https://twinpeaksvillage.com/"}, separators=(",", ":"))

def money(x): return f"${x:,.0f}"
