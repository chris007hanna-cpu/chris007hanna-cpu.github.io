#!/usr/bin/env python3
"""Robin and Billy home hunt page. Private noindex page, updated daily by the watch."""
import html

RPM_SHOW = "501-232-1275"
RPM_OFFICE = "501-701-4702"

# rank, addr, tag, rent, real monthly, deposit, fees, beds, notes, pets, link, call, call label, warn
HOMES = [
 (1,"1414 Greenwood Ave","NOVA PICK. Best deal, good spot.","$795","$810 a month real total","$795","$15 tenant package monthly. $100 leasing fee once. Half off first month rent special.","2 bed, 1 bath duplex, 840 sq ft","Middle of town on the west side, not Park Ave. Available now per listing. Tenant pays all utilities.","Pets with fees. $350 first pet, $100 each extra pet.","https://showmojo.com/l/47436f3085/greenwood-avenue-1414-greenwood-avenue-hot-springs-ar-71913?g=1&sd=true",RPM_SHOW,"Call to see it",""),
 (2,"711 School St","Best house feel. Call first.","$800","$815 a month real total","$800","$15 admin fee monthly. Fees on top per listing.","2 bed, 1 bath house, 1000 sq ft","Newly remodeled, new kitchen cabinets, fresh paint, covered parking, utility room and shed, quiet neighborhood. Tenant pays water, trash and electric.","Pets allowed. $300 pet deposit, $100 each extra pet, $35 a month pet rent per pet.","https://www.apartments.com/711-school-st-hot-springs-ar/bwxjzq9/",RPM_SHOW,"Call to see it","One site says this one may already be gone while another still lists it. Call before you fall in love."),
 (3,"361 Vineyard St","Cheapest real house. Call first.","$775","$805 a month real total","$775","$30 tenant package monthly. $100 move in fee once.","2 bed, 1 bath house, 800 sq ft","Large living room, natural light, close to everything in town. 12 month lease.","Pets allowed, max 2. $350 first pet, $100 each extra pet.","https://www.apartments.com/361-vineyard-st-hot-springs-ar/q2f0kcz/",RPM_SHOW,"Call to see it","Availability conflict. One system showed it off the market while listing sites still show it open. The call settles it."),
 (4,"702 3rd St","Solid house, fair price.","$795","$825 a month real total","$795","$30 tenant package monthly. $100 leasing fee once. $50 application fee per listing.","2 bed, 1 bath house, 768 sq ft","Fridge and range included. Hot Springs School District. Rented as is per listing.","Pet rent $35 a month per pet if you have pets.","https://www.apartments.com/702-3rd-st-hot-springs-ar/wngsrgl/",RPM_SHOW,"Call to see it",""),
 (5,"236 Rock Creek Rd Unit B","Quiet duplex, short lease catch.","$775","$775 a month plus utilities","$500 one time fees per listing","Deposit amount not plain in listing. Ask on the call.","2 bed, 1 bath duplex, 1000 sq ft","Lake Hamilton School District, quiet neighborhood, washer and dryer hookups, half a mile off 70 West. Lease is only 6 months.","Small pet ok with deposit.","https://www.zillow.com/homedetails/236-Rock-Creek-Rd-B-Hot-Springs-National-Park-AR-71913/2101396186_zpid/","901-446-1921","Call to see it","Six month lease is the catch. Fine as a landing pad, not a forever home."),
 (6,"601 Bellview St","Cheapest rent on the list.","$750","$780 a month real total","$750","$30 tenant package monthly. $100 leasing fee once.","2 bed, 1 bath, 728 sq ft","Apartment living, smallest on the list, lowest monthly total. Confirm the unit letter on the call.","No pets. No smoking inside.","https://www.zillow.com/apartments/hot-springs-ar/601-bellview-st/9K2gFs/",RPM_SHOW,"Call to see it",""),
 (7,"407 Ashland St Apt 104","Extra half bath, fees bite.","$799","$874 a month real total","$799","$30 tenant package plus $45 water and trash monthly. $100 leasing fee once. $400 off second month.","2 bed, 1.5 bath apartment","Quiet residential street minutes from downtown. Ground floor per one listing. The extra half bath is real comfort.","Cats and dogs allowed, up to 2 pets per listing.","https://showmojo.com/l/66328aa091/407-ashland-street-apt-104-hot-springs-ar-71901?g=1",RPM_SHOW,"Call to see it",""),
 (8,"430 Westpine Dr Unit B","Fresh listing, plain and simple.","$850","$850 a month plus utilities","Ask on the call","Deposit not plain in listing. Utilities are gas, water and electric on you.","2 bed, 1 bath triplex","Listed fresh on Dec 10. One year lease. West side of town.","Ask on the call.","https://www.zillow.com/homedetails/430-Westpine-Dr-UNIT-B-Hot-Springs-National-Park-AR-71913/467017164_zpid/","","See listing to contact",""),
 (9,"150 Bradford Rd","Quiet mobile home, may be gone.","$850","$850 a month plus utilities","$850","First month plus deposit due to move in. One year lease.","2 bed mobile home","Quiet neighborhood, excellent neighbors per listing. Lake Hamilton School District.","No pets.","https://www.zumper.com/address/150-bradford-rd-hot-springs-ar-71913-usa","","See listing to contact","One site says no longer available. Treat as a maybe until a human confirms."),
 (10,"305 Wood St Unit B","Nicest unit, strict rules.","$900","$900 a month plus utilities","$900","Income must be 3 times rent. Last 3 paystubs and checking account for auto draft required.","2 bed, 1 bath newer duplex, 860 sq ft","Stainless appliances, fridge with water and ice in the door, washer dryer hookups, fenced backyard, quiet street, shopping close.","No pets allowed.","https://www.zillow.com/homedetails/305-Wood-St-B-Hot-Springs-National-Park-AR-71913/2076498201_zpid/","501-802-1881","Call to see it",""),
 (11,"201 Rector St","Standout stretch pick.","$895","$925 a month real total","$895","$30 admin and portal fee monthly. $100 leasing fee once.","2 bed, 1 bath house, 891 sq ft","Fenced yard house from our first list. Tenant pays water, gas and electric. Move in total listed at $1,920.","Ask on the call.","https://showmojo.com/l/7fe1c3d07b/201-rector-st-hot-springs-ar-71901?g=1",RPM_SHOW,"Call to see it",""),
]

def card(h):
    rank,addr,tag,rent,real,dep,fees,beds,notes,pets,link,call,call_label,warn = h
    warn_html = f'<p class="warn">{html.escape(warn)}</p>' if warn else ""
    call_html = f'<a class="btn call" href="tel:+1{call.replace("-","")}">{call_label}: {call}</a>' if call else ""
    pick = " pick" if rank == 1 else ""
    return f"""<article class="card{pick}">
<div class="rank">#{rank}</div>
<h2>{html.escape(addr)}</h2>
<p class="tag">{html.escape(tag)}</p>
<div class="price">{rent}<span> a month rent</span></div>
<p class="real">{html.escape(real)}</p>
<ul>
<li><b>Deposit:</b> {html.escape(dep)}</li>
<li><b>Fees:</b> {html.escape(fees)}</li>
<li><b>Size:</b> {html.escape(beds)}</li>
<li><b>Why we like it:</b> {html.escape(notes)}</li>
<li><b>Pets:</b> {html.escape(pets)}</li>
</ul>
{warn_html}
<div class="row"><a class="btn gold" href="{link}" target="_blank" rel="noopener">See the listing</a>{call_html}</div>
</article>"""

cards = "\n".join(card(h) for h in HOMES)
desc = "Robin and Billy, your Hot Springs home hunt list from Irish and Nova. Ranked picks with real monthly totals, deposits, fees, listing and call buttons."
assert 150 <= len(desc) <= 160, len(desc)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Robin and Billy Home Hunt | Irish + Nova</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="Robin and Billy Home Hunt | Irish + Nova">
<meta property="og:description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,Arial,sans-serif;background:#04150c;color:#f5f1df}}
header,footer{{text-align:center;padding:34px 16px;background:radial-gradient(900px 420px at 50% -80px,#1d7a43,#04150c 70%)}}
h1{{margin:0 0 10px;font-size:clamp(32px,7vw,54px);color:#ffd968;line-height:1.05}}
.sub{{font-size:19px;line-height:1.55;max-width:760px;margin:8px auto}}
.wrap{{max-width:980px;margin:auto;padding:16px}}
.pickbox{{background:linear-gradient(160deg,#123f24,#0a2416);border:2px solid #ffd968;border-radius:20px;padding:20px;margin:18px 0;font-size:18px;line-height:1.6}}
.pickbox b{{color:#ffd968}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}
.card{{position:relative;background:#0a2416;border:1px solid #1f6b3d;border-radius:18px;padding:20px}}
.card.pick{{border:2px solid #ffd968;box-shadow:0 0 34px rgba(255,217,104,.28)}}
.rank{{position:absolute;top:14px;right:16px;background:#ffd968;color:#04150c;font-weight:900;border-radius:999px;padding:6px 12px;font-size:17px}}
h2{{margin:0 70px 6px 0;font-size:27px;color:#fff}}
.tag{{color:#9fe8b7;font-weight:800;font-size:17px;margin:4px 0}}
.price{{font-size:42px;font-weight:900;color:#ffd968;margin:10px 0 0}}
.price span{{font-size:16px;color:#f5f1df;font-weight:700}}
.real{{font-size:19px;font-weight:800;color:#9fe8b7;margin:2px 0 12px}}
ul{{padding-left:20px;line-height:1.55;font-size:16px}}
li{{margin:7px 0}}
.warn{{background:#3a2a05;border:1px solid #ffd968;border-radius:12px;padding:12px;line-height:1.5}}
.row{{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}}
.btn{{flex:1 1 160px;text-align:center;border:2px solid #ffd968;color:#ffd968;padding:16px 12px;border-radius:999px;font-weight:900;font-size:17px;text-decoration:none}}
.btn.gold{{background:#ffd968;color:#04150c}}
.btn.call{{background:#14532d;color:#fff;border-color:#9fe8b7}}
.note{{font-size:17px;line-height:1.65;background:#0a2416;border:1px solid #1f6b3d;border-radius:18px;padding:20px;margin:18px 0}}
footer p{{line-height:1.6;font-size:17px}}
</style></head><body>
<header>
<h1>Robin and Billy, your home hunt list</h1>
<p class="sub">Hey, it is Irish. Here is the list we have for you so far, and we are checking every day. Love you guys.</p>
<p class="sub">Updated Dec 13, 2026. Every price below was checked against the live listing today. Rent is never the whole story, so we show the real monthly total with fees, the deposit, and the catch, right on each card.</p>
</header>
<main class="wrap">
<section class="pickbox">
<p><b>Our pick, best deal in a good location: 1414 Greenwood Ave.</b> Real total $810 a month, $795 deposit, half off the first month, middle of town on the west side and nowhere near Park Ave. It is a duplex, not a house, and that is the only trade.</p>
<p>If your heart wants a house, call on 711 School St next. Newly remodeled, quiet street, covered parking and a shed, $815 real total. One site hints it may already be gone, so that call comes first.</p>
</section>
<div class="grid">
{cards}
</div>
<section class="note">
<h2>How this works</h2>
<p>We keep updating this page with the best stuff we find and we will notify you when something new and worthy lands. No Park Ave, ever. Around $800 is the target, a little more only when a place earns it.</p>
<p>Tell us a better directive on what you are looking for and we will aim the hunt. House only or duplex ok. Yard, pets, stairs, laundry hookups, side of town, move date, top dollar you can truly carry each month. The more you tell us, the sharper this list gets.</p>
<p>Showing calls for most of these go to Real Property Management Hometown at {RPM_SHOW}. Questions line is {RPM_OFFICE}. Never send money to anyone who is not the listing manager named on the listing. Scammers copy listings. If a price sounds too good, call us first.</p>
<p>Prices and availability change fast and listings can be stale. The call confirms it. That is why the call button sits on every card.</p>
</section>
</main>
<footer>
<p>Built with love by Irish and Nova ☘️</p>
<p>We check every day. You just tell us what home feels like.</p>
</footer>
</body></html>
"""
# no em or en dashes in public copy
assert "—" not in page and "–" not in page
open("robin-and-billy-homes.html","w").write(page)
print("robin-and-billy-homes.html written", len(page), "desc", len(desc))
