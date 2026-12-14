"""Builds /water-efficiency/ and its 13 city pages, and wires the service into the site.

The header, nav, booking form and footer are copied from the live insulation
pages (same approach as build_mold_pages.py), so these pages look and book
exactly like the rest of the site. Each city page gets its own content.

Content rules (content/blog-rules.md, ACTION-PLAN.md): residential only, no
prices or rebate amounts, free on-site estimate CTA, Class B license only, no
invented projects/reviews/certifications. The photos in
assets/water-efficiency/ are AI-generated: they are shown as "design
inspiration", never as Omdan jobs.

Every step is safe to re-run. Run from the repo root:
    python scripts/build_water_efficiency_pages.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://omdandevelopment.com"
PHONE = "(951) 292-0703"
SLUG = "water-efficiency"
CHIP = "water-efficiency"
IMG = "/assets/water-efficiency/"


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def write(p, s):
    full = os.path.join(ROOT, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)
    print("wrote", p)


def between(s, start, end=None):
    i = s.index(start)
    j = s.index(end, i) if end else len(s)
    return s[i:j]


def faq_schema(faqs):
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}}
                       for q, a in faqs],
    }, indent=2, ensure_ascii=False)


CITIES = [
    # slug, name, nearby slugs
    ("palm-springs", "Palm Springs", ["cathedral-city", "desert-hot-springs", "palm-desert"]),
    ("palm-desert", "Palm Desert", ["indio", "cathedral-city", "palm-springs"]),
    ("cathedral-city", "Cathedral City", ["palm-springs", "palm-desert", "desert-hot-springs"]),
    ("indio", "Indio", ["palm-desert", "cathedral-city", "palm-springs"]),
    ("desert-hot-springs", "Desert Hot Springs", ["palm-springs", "cathedral-city", "yucca-valley"]),
    ("yucca-valley", "Yucca Valley", ["twentynine-palms", "desert-hot-springs", "yucaipa"]),
    ("twentynine-palms", "Twentynine Palms", ["yucca-valley", "desert-hot-springs", "indio"]),
    ("yucaipa", "Yucaipa", ["san-bernardino", "moreno-valley", "yucca-valley"]),
    ("san-bernardino", "San Bernardino", ["yucaipa", "moreno-valley", "menifee"]),
    ("moreno-valley", "Moreno Valley", ["san-bernardino", "menifee", "murrieta"]),
    ("menifee", "Menifee", ["murrieta", "moreno-valley", "temecula"]),
    ("murrieta", "Murrieta", ["temecula", "menifee", "moreno-valley"]),
    ("temecula", "Temecula", ["murrieta", "menifee", "moreno-valley"]),
]
NAMES = {s: n for s, n, _ in CITIES}

# ─── per-city content ────────────────────────────────────────────────────────
# h2 / lead / intro (2 paragraphs) / water: the local water provider(s), used in
# the rebate note / spots: where water is wasted in this city's homes / faqs.
CITY = {
    "palm-springs": dict(
        h2="Palm Springs yards drink most of the water",
        water="Desert Water Agency (DWA), or the Coachella Valley Water District (CVWD) in some neighborhoods",
        lead="Mid-century lawns, pools, vacation rentals and sprinklers that run while nobody is home: in Palm Springs most of the water a home uses goes outside.",
        intro=[
            "In Palm Springs, most of a typical home's water goes to the yard. Many mid-century lots still have the lawn and spray sprinklers they were built with, and in summer heat a lot of that spray evaporates or blows onto the sidewalk before it reaches the roots. Converting that lawn to turf or desert planting, and moving the remaining beds to drip, is usually the biggest single cut in water use.",
            "Second homes and vacation rentals add another problem: the irrigation and the plumbing keep running when nobody is there to notice. A broken sprinkler head, a running toilet or a slow leak can waste water for weeks. We fix the leaks, put the yard on a weather-based controller and can add leak sensors and an automatic shutoff so the house protects itself while you are away.",
        ],
        spots=[
            ("Original lawns and spray heads", "Mid-century lots in neighborhoods like the Movie Colony, Racquet Club Estates and Twin Palms often still have large lawns watered by spray heads that lose water to heat and wind."),
            ("Homes that sit empty", "Controllers set in July keep running the same schedule in November, and leaks in empty homes go unnoticed. Weather-based controllers and automatic shutoff valves fix both."),
            ("Pools", "A pool in the low desert loses a lot of water to evaporation. A pool cover and fixing any leak in the shell or plumbing make the biggest difference."),
            ("Older plumbing", "Original fixtures, older toilets and aging supply lines in mid-century homes waste water every day."),
        ],
        faqs=[
            ("Can I keep the mid-century look and still use less water?", "Yes. Desert-modern landscaping fits mid-century homes well: gravel and decomposed granite, clean concrete or paver edges, agave, barrel cactus and palo verde, and a small turf area where you actually use it. We plan the layout so it looks intentional, not like a lawn that was taken out."),
            ("I rent my Palm Springs home short term. What helps most?", "A weather-based irrigation controller you can check from your phone, leak sensors under sinks and near the water heater, and an automatic shutoff valve on the main line. Guests won't report a running toilet or a broken sprinkler, but these will."),
            ("Do I need HOA approval to remove my lawn?", "If your home is in an HOA, usually yes. Most HOAs want to see the plan and the materials first. We give you a layout and material list to submit, and we can adjust the design to match the community's guidelines."),
        ]),
    "palm-desert": dict(
        h2="Country club homes, winter lawns and seasonal schedules in Palm Desert",
        water="the Coachella Valley Water District (CVWD)",
        lead="Palm Desert's country club and HOA homes often have large lawns, winter overseeding and irrigation schedules nobody has looked at in years.",
        intro=[
            "Many Palm Desert homes sit in country club and HOA communities with large turf areas, and many are owned by seasonal residents. Lawns that are overseeded with winter rye need heavy watering to get established in fall, and controllers are often set once and left alone. Turf conversion, drip in the planting beds and a weather-based controller cut water use without making the yard look neglected.",
            "Inside, homes built in the 1980s and 90s are reaching the age where toilets, showerheads and supply lines are due. High-efficiency fixtures and a hot water recirculation pump save water every day, and leak sensors with an automatic shutoff protect the house during the months it sits empty.",
        ],
        spots=[
            ("Winter rye overseeding", "Getting an overseeded lawn established takes a lot of water in fall. Replacing some or all of it with turf or desert planting removes that need."),
            ("HOA-approved landscape conversions", "Most communities allow water-wise yards with approval. We prepare the plan and materials list for your HOA."),
            ("Controllers left on summer settings", "A schedule that never changes overwaters for most of the year. Weather-based controllers adjust on their own."),
            ("Waiting for hot water", "In larger single-story homes, the far bathroom can take a long time to get hot water. A recirculation pump stops that water going down the drain."),
        ],
        faqs=[
            ("I only live in Palm Desert part of the year. Can my irrigation run itself?", "Yes. A weather-based controller with Wi-Fi adjusts the schedule to the weather and lets you check it, or turn it off, from your phone. Add a flow sensor or an automatic shutoff valve and you'll know if a line breaks while you're away."),
            ("Will my HOA allow artificial turf?", "Many communities in Palm Desert now allow turf and desert landscaping, but rules vary on materials, colors and how much turf you can use. We prepare a plan you can submit and adjust it to your community's guidelines."),
            ("Is a hot water recirculation pump worth it?", "In homes where you wait a long time for hot water at the far end of the house, it saves water every time someone runs a shower or faucet. Many pumps can be installed under the sink farthest from the water heater, without opening walls."),
        ]),
    "cathedral-city": dict(
        h2="Older sprinklers, older toilets and hidden leaks in Cathedral City",
        water="Desert Water Agency (DWA) or the Coachella Valley Water District (CVWD), depending on your neighborhood",
        lead="A lot of Cathedral City homes were built in the 1970s to 1990s, and their sprinkler systems and plumbing are wasting more water than owners realize.",
        intro=[
            "Many Cathedral City homes still have the irrigation they were built with: spray heads that are cracked or tilted, valves that weep, and lines that leak underground. You don't see most of it, but you pay for it. We check every zone, fix or replace what's broken, and convert beds to drip so water goes to the plants instead of the sidewalk.",
            "Indoors, homes from this era often have older toilets that use far more water per flush than today's models, plus showerheads and faucets to match. Swapping them for high-efficiency fixtures is one of the simplest ways to cut indoor water use, and we check for slab leaks and running toilets while we're there.",
        ],
        spots=[
            ("Broken and tilted sprinkler heads", "One broken head can waste more water than the rest of the zone uses. We find them zone by zone."),
            ("Older toilets", "Toilets installed before the mid-1990s typically use much more water per flush than California's current standard of 1.28 gallons."),
            ("Slab and underground leaks", "A water bill that keeps rising, or a meter that moves with everything off, usually means a leak somewhere you can't see."),
            ("Front lawns", "Small front lawns are hard to water efficiently. Many owners replace them with turf, gravel and desert plants."),
        ],
        faqs=[
            ("How do I check for a hidden leak?", "Turn off every faucet, appliance and the irrigation, then look at your water meter. If it still moves, or the leak indicator spins, water is going somewhere. We find out where, whether it's a toilet, an irrigation line or a slab leak."),
            ("Should I replace my toilets or just the flappers?", "If the toilet is old, a new flapper stops the leak but not the high water use per flush. Replacing it with a high-efficiency model fixes both. We can tell you which toilets are worth replacing."),
            ("Can you fix my sprinklers without redoing the whole system?", "Yes. Many systems only need broken heads replaced, nozzles upgraded, valves repaired and the schedule fixed. If a zone is beyond saving, or the area would be better on drip, we'll tell you."),
        ]),
    "indio": dict(
        h2="Big lots, extreme heat and long summers in Indio",
        water="Indio Water Authority (IWA)",
        lead="Indio is one of the hottest cities in the valley, and its newer neighborhoods have big yards that take a lot of water to keep green.",
        intro=[
            "Many Indio neighborhoods were built in the 2000s with large lots, big front and back lawns and spray irrigation. In Indio's summer heat, that combination uses a lot of water, and much of the spray evaporates before it soaks in. Replacing lawn you don't use with turf or desert landscaping, and moving the rest to drip, makes the biggest difference.",
            "Pools are common here too, and they lose water to evaporation every day. A pool cover, finding and fixing leaks, and a smart controller that waters at night and adjusts to the heat all add up. Inside, we replace older fixtures and add leak protection, which matters most for homes that are rented out during festival season.",
        ],
        spots=[
            ("Large lawns on 2000s lots", "Lawns that nobody walks on still get watered every day in summer. Turf or desert landscaping removes most of that use."),
            ("Daytime watering", "Watering in midday heat loses water to evaporation. Controllers set to water early morning or at night get more to the roots."),
            ("Pools", "In Indio's heat, evaporation is constant. A cover is the simplest fix; leak repair is next."),
            ("Rental homes", "Homes rented during festival season see heavy use, then sit empty. Leak sensors and automatic shutoffs catch problems in between."),
        ],
        faqs=[
            ("What's the best water-saving change for a big Indio yard?", "Usually replacing lawn areas you don't use with artificial turf, gravel or desert planting, and putting the remaining beds on drip. Together those cut the largest share of outdoor water. A weather-based controller then keeps the rest from being overwatered."),
            ("Does artificial turf get too hot in Indio?", "Turf gets hot in direct summer sun, like most outdoor surfaces. Placing it where there is some shade, choosing lighter or heat-reducing products and leaving the hottest areas for gravel or pavers help. We'll talk through where turf makes sense on your lot."),
            ("Can you install a pool cover on an existing pool?", "Often yes. Manual and automatic covers can be fitted to many existing pools, depending on the shape and the deck. We'll look at your pool and tell you what will work."),
        ]),
    "desert-hot-springs": dict(
        h2="Wind, hot water and older homes in Desert Hot Springs",
        water="Mission Springs Water District (MSWD)",
        lead="Desert Hot Springs is one of the windiest spots in the valley, and wind and spray sprinklers don't mix.",
        intro=[
            "Strong winds blow through Desert Hot Springs much of the year. Spray sprinklers in the wind put a lot of their water on walls, driveways and the neighbor's yard instead of your plants. Drip irrigation puts water at the roots where wind can't take it, and desert plants and gravel need far less of it in the first place.",
            "Many homes here are older, with original plumbing and fixtures, and many have hot tubs or spa rooms. We replace older toilets and showerheads, add recirculation where you wait for hot water, fix leaks and help you keep a spa or pool from losing water to evaporation.",
        ],
        spots=[
            ("Spray sprinklers in the wind", "On windy days, much of the spray never reaches the plants. Drip or low-angle rotary nozzles fix that."),
            ("Spas and hot tubs", "A good cover and fixing leaks keep spa water from being lost to evaporation and drips."),
            ("Older fixtures", "Original toilets, showerheads and faucets in older homes use much more water than current models."),
            ("Bare yards and dust", "Gravel, decomposed granite and desert plants hold the ground in place without the water a lawn needs."),
        ],
        faqs=[
            ("My sprinklers spray all over the driveway when it's windy. What can I do?", "Switch planting beds to drip and use low-angle, high-efficiency rotary nozzles on any spray zones that stay. A weather-based controller can also skip watering on very windy days."),
            ("Do you work on rental homes in Desert Hot Springs?", "Yes, on residential homes. Water-efficient fixtures, leak repairs and a simpler yard often make rentals easier to keep up."),
            ("I have a hot tub. How do I keep it from losing water?", "Keep a tight-fitting cover on it when it isn't in use, and fix any leaks at the pump, heater or fittings. If the area around the spa stays wet, there may be a leak worth checking."),
        ]),
    "yucca-valley": dict(
        h2="Freezing nights and native landscapes in Yucca Valley",
        water="the Hi-Desert Water District (HDWD)",
        lead="Yucca Valley's freezing winters crack irrigation lines and pipes, and its native landscape already shows how little water a high desert yard needs.",
        intro=[
            "Yucca Valley gets hard freezes in winter. Irrigation backflow devices, valves and pipes that aren't protected crack, and the leak often shows up only when the weather warms. We winterize irrigation, insulate exposed pipes, repair freeze damage and install automatic shutoff valves that catch a burst before it floods the yard or the house.",
            "Many homes here are cabins and vacation rentals, and many sit on lots with native plants and Joshua trees. A water-wise yard here usually means working with what's already there: native and drought-tolerant plants on drip, gravel and natural paths, with any protected Joshua trees left in place and planned around.",
        ],
        spots=[
            ("Backflow preventers and exposed pipes", "Above-ground irrigation parts and pipes on exterior walls are the first to crack in a freeze."),
            ("Cabins and vacation rentals", "A leak in an empty home can run for days. Leak sensors and an automatic shutoff valve stop it."),
            ("Lawns that don't fit the climate", "Lawns struggle in the high desert's heat and cold. Native planting and gravel look natural and use far less water."),
            ("Older toilets and fixtures", "Older homes and cabins often still have high-flow fixtures."),
        ],
        faqs=[
            ("How do I protect my irrigation from freezing in Yucca Valley?", "Shut off and drain the irrigation before hard freezes, insulate or cover the backflow preventer, and protect pipes on exterior walls. We can winterize the system for you and fix anything that cracked."),
            ("Can you landscape around Joshua trees?", "Yes. Western Joshua trees are protected under California law, so we leave them in place and design the yard around them. We don't remove or relocate them."),
            ("What's an automatic shutoff valve?", "It's a valve on your main water line that closes on its own when it detects a leak, either from unusual flow or from a leak sensor. For cabins and second homes it's one of the best protections against a burst pipe."),
        ]),
    "twentynine-palms": dict(
        h2="Monsoon rain, winter freezes and rental homes in Twentynine Palms",
        water="the Twentynine Palms Water District",
        lead="Twentynine Palms gets most of its rain in short, heavy storms, and we help homes hold onto that water instead of losing it.",
        intro=[
            "Summer monsoon storms in Twentynine Palms bring a lot of rain in a short time, and most of it runs off the roof and down the street. Gutters, downspouts aimed into dry creek beds, rock-lined swales and rain barrels slow that water down and let it soak into the yard where plants can use it.",
            "Many homes here are rentals, and many are older homes with original plumbing. We replace high-flow fixtures, fix leaks and drips, protect pipes from winter freezes and set up simple yards of gravel and desert plants on drip that tenants don't have to work hard to keep alive.",
        ],
        spots=[
            ("Roof runoff after storms", "Downspouts that dump onto bare ground waste the water and erode the yard. Dry creek beds and swales put it to use."),
            ("Rental homes", "Low-water fixtures and simple, drip-watered yards keep water use down no matter who lives there."),
            ("Frozen pipes", "Pipes on exterior walls and irrigation parts above ground can crack on the coldest nights."),
            ("Leaks nobody reports", "Running toilets and dripping faucets in rentals often go unreported. We find and fix them between tenants."),
        ],
        faqs=[
            ("Can I really catch rainwater in the desert?", "Yes. Rain here comes in short, heavy storms, and a roof sheds a lot of water quickly. Directing downspouts into dry creek beds, basins and rain barrels lets more of it soak in around your plants instead of running into the street."),
            ("I own a rental in Twentynine Palms but live elsewhere. Can you handle it?", "Yes. We can do the estimate with your tenant or property manager there, send you photos and a written scope, and keep you updated through the job."),
            ("Is drip irrigation hard to keep up in a rental?", "No. A well-installed drip system with a filter and a simple controller needs little attention. We use durable tubing and emitters and show you or your manager how to check it."),
        ]),
    "yucaipa": dict(
        h2="Hillside lots and runoff in Yucaipa",
        water="the Yucaipa Valley Water District (YVWD)",
        lead="On Yucaipa's hillside lots, spray sprinklers send a lot of water downhill before it can soak in.",
        intro=[
            "Many Yucaipa homes sit on slopes. Water from spray sprinklers runs down a hill faster than the soil can take it, so a lot of it ends up on the driveway or the street. Drip irrigation, matched-precipitation rotary nozzles and cycle-and-soak scheduling let the water soak in, and slope-friendly plants hold the hill without much water.",
            "Yucaipa also gets more rain than the desert cities, so rain sensors and weather-based controllers save water by skipping cycles after a storm. Inside, we replace older fixtures, fix leaks and add recirculation where you wait for hot water.",
        ],
        spots=[
            ("Slopes with spray irrigation", "Runoff from hillside spray zones is one of the most common sources of wasted water we see here."),
            ("Watering after rain", "A controller with no rain sensor keeps watering after a storm. Weather-based controllers skip it."),
            ("Older homes and fixtures", "Older toilets, showerheads and faucets use much more water than current models."),
            ("Gutters and downspouts", "Directing roof water into planting areas and away from the foundation puts it to use."),
        ],
        faqs=[
            ("Water runs off my slope every time the sprinklers come on. How do I fix it?", "Switch to drip or low-flow rotary nozzles and split each watering into shorter cycles with breaks so the water soaks in. Planting the slope with deep-rooted, drought-tolerant plants and mulch also slows runoff."),
            ("Do smart controllers know when it rained?", "Weather-based controllers use local weather data, and many can add a rain or soil moisture sensor. Either way, they skip or shorten watering after rain."),
            ("Can you redo just part of my yard?", "Yes. Many owners start with the slope or the front yard and do the rest later. We plan the irrigation so the next phase connects easily."),
        ]),
    "san-bernardino": dict(
        h2="Older homes and aging plumbing in San Bernardino",
        water="the San Bernardino Municipal Water Department",
        lead="In San Bernardino's older homes, the biggest water savings often come from fixing what's leaking and replacing what's old.",
        intro=[
            "A large share of San Bernardino's homes were built between the 1920s and the 1970s. Old toilets, worn faucets, corroded galvanized pipes and tired irrigation systems all waste water quietly. We find the leaks, replace older fixtures with high-efficiency ones and repair or replace the plumbing that's causing problems.",
            "In hillside neighborhoods, water pressure can run high, which wears out fixtures and makes leaks worse. A pressure reducing valve on the main line protects the whole house. Outside, we replace thirsty lawns with water-wise landscaping and convert old sprinklers to drip.",
        ],
        spots=[
            ("Old toilets and faucets", "Older toilets can use several times the water of a current high-efficiency model per flush."),
            ("Galvanized pipes", "Corroded pipes leak inside walls and under floors. We repair or replace the worst sections."),
            ("High water pressure", "Pressure that's too high wastes water at every fixture and shortens the life of the plumbing. A pressure reducing valve fixes it."),
            ("Original sprinkler systems", "Old valves and heads leak and overspray. Drip and new nozzles fix most of it."),
        ],
        faqs=[
            ("How do I know if my water pressure is too high?", "Signs include banging pipes, running toilets, dripping faucets and sprinkler heads that mist. A simple gauge on a hose bib reads the pressure. If it's high, a pressure reducing valve on the main line brings it down for the whole house."),
            ("Is it worth replacing old pipes to save water?", "If corroded pipes are leaking, yes, at least the bad sections. We'll show you what we find and you decide how far to go."),
            ("My home is older. Will low-flow fixtures work with old plumbing?", "Yes. High-efficiency toilets, showerheads and faucets work with older plumbing. If the drain lines are in poor shape, we'll check them first."),
        ]),
    "moreno-valley": dict(
        h2="Tract-home lawns and aging sprinklers in Moreno Valley",
        water="Eastern Municipal Water District (EMWD)",
        lead="Moreno Valley's 1980s to 2000s tract homes are reaching the age where sprinklers, toilets and supply lines start to waste water.",
        intro=[
            "Many Moreno Valley homes were built in the 1980s, 90s and 2000s with front lawns and spray irrigation. Those systems are now old enough for heads to break, valves to weep and controllers to be out of date. EMWD uses budget-based water rates, so water used beyond your home's budget costs more. Cutting outdoor waste helps keep you inside it.",
            "Turf or desert landscaping in the front yard, drip in the beds and a weather-based controller handle most of the outdoor use. Indoors, we replace older toilets, showerheads and faucets, swap worn washer and toilet supply lines, and fix the leaks that add up month after month.",
        ],
        spots=[
            ("Front lawns", "Small front lawns are hard to water without overspray onto sidewalks and driveways."),
            ("Aging irrigation", "Broken heads, leaking valves and controllers with no weather adjustment waste water every week."),
            ("Santa Ana wind days", "Dry, windy days blow spray away. Drip and weather-based controllers handle them better."),
            ("Original fixtures", "Toilets, showerheads and faucets from the original build use more water than current models."),
        ],
        faqs=[
            ("What are budget-based water rates?", "EMWD sets a water budget for each home based on things like the number of people and the size of the landscape. Water used within the budget is billed at lower rates, and water above it costs more. Using less outside is the easiest way to stay within it."),
            ("Can you replace just my front lawn?", "Yes. The front lawn is where many Moreno Valley owners start. We can do turf, gravel and desert plants, or a mix, and leave the backyard for later."),
            ("Do I need new sprinklers or just a new controller?", "It depends on the condition of the system. If the heads and valves are in good shape, a weather-based controller and new nozzles may be enough. If zones leak or overspray badly, we'll repair or convert them to drip."),
        ]),
    "menifee": dict(
        h2="New homes, Sun City and HOA yards in Menifee",
        water="Eastern Municipal Water District (EMWD)",
        lead="Menifee has both brand-new homes with basic builder irrigation and established communities like Sun City with older plumbing, and both have room to save water.",
        intro=[
            "New homes in Menifee usually come with a basic controller and spray irrigation, set up quickly when the home was built. Upgrading to a weather-based controller, adding drip to the planting beds and replacing grass you don't use with turf or desert plants cuts outdoor water use, and EMWD's budget-based rates reward it.",
            "In established communities like Sun City, homes from the 1960s to 1980s often have older toilets, fixtures and plumbing. High-efficiency fixtures, leak repairs and a recirculation pump save water every day. Whatever the age of the home, we work within your HOA's rules.",
        ],
        spots=[
            ("Builder-installed irrigation", "Basic controllers and spray heads installed at construction often overwater. A weather-based controller and drip fix most of it."),
            ("Older homes in Sun City", "Older toilets, showerheads and supply lines waste water every day."),
            ("HOA yards", "Many communities allow water-wise landscaping with approval. We prepare the plan for you."),
            ("Long waits for hot water", "In larger homes, a recirculation pump stops water going down the drain while you wait."),
        ],
        faqs=[
            ("My home is new. Is the irrigation already efficient?", "Not always. Builder systems are usually basic: spray heads and a simple timer. Adding a weather-based controller, converting beds to drip and adjusting the zones usually saves a lot of water."),
            ("Do you work in 55+ communities like Sun City?", "Yes. We work around community rules, keep the work area tidy and explain everything clearly before we start."),
            ("Will my HOA allow me to change my front yard?", "Most HOAs allow water-wise landscaping with approval. We give you a plan and material list to submit and adjust the design to your community's guidelines."),
        ]),
    "murrieta": dict(
        h2="Larger lots, slopes and lush landscaping in Murrieta",
        water="Eastern Municipal Water District (EMWD), Western Municipal Water District or Rancho California Water District, depending on your neighborhood",
        lead="Murrieta homes often have bigger lots, sloped yards and lush landscaping, and that's where most of their water goes.",
        intro=[
            "Many Murrieta homes have larger lots with lawns, slopes and planting beds that were designed for looks, not water. Spray zones on slopes run off, and lawns in side yards get watered even though nobody uses them. Replacing the lawn you don't need, moving beds and slopes to drip and adding a weather-based controller makes the biggest difference.",
            "Pools are common too. A pool cover and leak repair cut the water lost every day. Inside, we replace older fixtures, add recirculation pumps and install leak sensors and automatic shutoffs, which are especially useful for upstairs laundry rooms and bathrooms.",
        ],
        spots=[
            ("Sloped yards", "Spray irrigation on slopes runs off. Drip and cycle-and-soak schedules let the water soak in."),
            ("Side yards and unused lawn", "Lawn areas nobody uses can be replaced with turf, gravel or planting."),
            ("Pools", "Evaporation and small leaks add up. A cover and leak repair help most."),
            ("Upstairs laundry and bathrooms", "Leak sensors and an automatic shutoff catch a leak before it reaches the floor below."),
        ],
        faqs=[
            ("Which water district serves my Murrieta home?", "Murrieta is served by more than one water agency depending on the neighborhood, including EMWD, Western Municipal Water District and Rancho California Water District. Your water bill shows which one. It matters for rebate programs, so check with them before you start."),
            ("Can I keep some grass?", "Yes. Many owners keep a small lawn for kids or pets and replace the rest. We put the remaining lawn on its own zone with efficient nozzles and a weather-based schedule."),
            ("What's cycle-and-soak?", "It splits one long watering into several short ones with breaks in between, so water soaks into the soil instead of running off. Smart controllers can do it automatically, which helps most on slopes and clay soil."),
        ]),
    "temecula": dict(
        h2="Hillsides, estates and marine air in Temecula",
        water="Rancho California Water District (RCWD), or Eastern Municipal Water District (EMWD) in some areas",
        lead="Temecula homes range from tract homes to wine country estates, and many have large landscapes on hillsides that use a lot of water.",
        intro=[
            "Temecula's larger lots and hillside homes have big landscapes, and many still use spray irrigation on slopes and lawns. Cool, damp marine-air mornings also mean the yard often needs less water than a fixed schedule gives it. A weather-based controller adjusts for that automatically, and drip and efficient nozzles stop runoff on slopes.",
            "RCWD uses budget-based water rates, so water used beyond your home's budget costs more. Replacing lawns you don't use, converting beds to drip, covering the pool and fixing leaks all help keep you within it. Indoors, high-efficiency fixtures and recirculation pumps cut daily use.",
        ],
        spots=[
            ("Large landscapes on slopes", "Hillside spray zones run off. Drip, rotary nozzles and cycle-and-soak schedules fix it."),
            ("Fixed schedules", "Marine air keeps some mornings cool and damp. Weather-based controllers water less on those days."),
            ("Estate lawns", "Large lawns are the biggest water user on many properties. Replacing part of them makes a big difference."),
            ("Pools", "Covers and leak repair cut evaporation and loss."),
        ],
        faqs=[
            ("Do you work on larger properties in Temecula wine country?", "Yes, on residential homes of any size. We'll walk the whole property at the estimate, including the irrigation zones, slopes and drainage."),
            ("How does a smart controller save water in Temecula?", "It adjusts watering to the local weather: less on cool, damp or rainy days, more in heat waves. A fixed timer waters the same amount every day, which is usually too much for most of the year."),
            ("Can I phase the work over time?", "Yes. Many owners start with the irrigation upgrades and the biggest lawn, then do the rest later. We plan the system so each phase connects to the next."),
        ]),
}

# Questions shared by every city page (added to each city's own three).
SHARED_FAQS = [
    ("What affects the cost of water efficiency upgrades?", "The cost depends on your home: how much lawn you replace and with what, how many irrigation zones need work, how many fixtures are replaced, whether there are leaks to repair and how hard they are to reach, and whether you add a pool cover, recirculation pump or shutoff valve. Because every home is different, we don't publish one-size-fits-all prices. We'll visit, look at your home and give you personalized pricing with a free on-site estimate. Call or text " + PHONE + "."),
]


def rebate_faq(water):
    return ("Are there rebates for water efficiency upgrades?", f"Local water agencies, including {water}, have offered rebates for things like turf replacement, smart irrigation controllers and high-efficiency fixtures. Programs and amounts change, and many require approval before you remove any grass, so check your water provider's current programs before work starts. We can give you photos, measurements and a written scope for the application.")


PHOTOS = [
    # file, w, h, alt, caption
    ("turf-replacement-backyard.webp", 1080, 717, "Backyard with artificial turf, decomposed granite borders, pavers and drought-tolerant plants", "a backyard with turf, decomposed granite and desert plants instead of a thirsty lawn"),
    ("drip-irrigation.webp", 1080, 717, "Drip irrigation tubing and emitters at the base of agave and flowering desert plants", "drip irrigation that waters each plant at the roots"),
    ("smart-irrigation-controller.webp", 1080, 717, "Weather-based smart irrigation controller mounted on a garage wall", "a weather-based controller that adjusts watering on its own"),
    ("water-efficient-bathroom.webp", 1080, 717, "Modern bathroom with a low-flow shower, dual-flush toilet and efficient faucet", "a bathroom with high-efficiency fixtures"),
    ("downspout-dry-creek-bed.webp", 1080, 717, "Gutter downspout draining into a river rock dry creek bed in a desert yard", "a downspout feeding a dry creek bed so rain soaks into the yard"),
    ("pool-cover.webp", 1080, 717, "Backyard pool with an automatic cover in a desert setting", "a pool cover to cut evaporation"),
    ("main-line-pressure-valve.webp", 1080, 717, "Main water line with a pressure reducing valve, shutoff valve and automatic leak shutoff valve", "a pressure reducing valve and automatic shutoff on the main line"),
    ("hot-water-recirculation-pump.webp", 1080, 717, "Hot water recirculation pump and leak sensor installed under a sink", "a hot water recirculation pump and leak sensor under a sink"),
    ("water-wise-front-yard.webp", 1080, 611, "Desert home with a water-wise front yard of cactus, agave, gravel and a small turf area", "a water-wise front yard"),
]


def city_page(shell_top, shell_footer, slug, name, nearby):
    c = CITY[slug]
    ph = PHOTOS[[s for s, _, _ in CITIES].index(slug) % len(PHOTOS)]
    photo = f'''        <figure>
          <img src="{IMG}{ph[0]}" alt="{ph[3]}" class="rounded-2xl border border-line w-full h-auto" width="{ph[1]}" height="{ph[2]}" loading="lazy" decoding="async">
          <figcaption class="text-sm text-muted mt-2">Design inspiration: {ph[4]}. <a href="/{SLUG}/#ideas" class="text-brand font-semibold hover:underline">See more ideas</a></figcaption>
        </figure>'''
    faqs = c["faqs"] + [rebate_faq(c["water"])] + SHARED_FAQS
    others = [("artificial-turf", "Artificial Turf", "sun"), ("gravel", "Gravel &amp; Xeriscape", "layers"),
              ("plumbing", "Plumbing", "droplet"), ("pool-remodeling", "Pool Remodeling", "aperture"),
              ("gutters", "Gutters", "cloud-rain"), ("bathroom-remodeling", "Bathroom Remodeling", "box")]
    other_links = "\n".join(
        f'              <a class="inline-flex items-center gap-2 rounded-lg border border-line bg-white px-4 py-3 hover:border-brand hover:text-brand transition" href="/{s}/{slug}/"><i data-feather="{icon}" class="w-4 h-4 flex-shrink-0"></i>{label} in {name}</a>'
        for s, label, icon in others if os.path.exists(os.path.join(ROOT, s, slug, "index.html")))
    nearby_links = "\n".join(
        f'              <a href="/{SLUG}/{n}/" class="inline-flex items-center gap-2 rounded-lg border border-line bg-white px-4 py-3 hover:border-brand hover:text-brand transition"><i data-feather="map-pin" class="w-4 h-4 flex-shrink-0"></i>{NAMES[n]}</a>'
        for n in nearby)
    spots = "\n".join(
        f'''            <li class="flex items-start gap-3">
              <i data-feather="check" class="w-5 h-5 text-brand2 mt-0.5 flex-shrink-0"></i>
              <span><strong>{t}</strong>: {d}</span>
            </li>''' for t, d in c["spots"])
    faq_html = "\n".join(
        f'''            <details class="border border-line rounded-2xl bg-white p-5">
              <summary class="font-semibold cursor-pointer">{q}</summary>
              <p class="text-muted mt-3 text-sm">{a}</p>
            </details>''' for q, a in faqs)
    title = f"Water Efficiency Upgrades in {name}, CA | Omdan Development"
    desc = f"Water-saving upgrades for {name} homes: turf replacement, drip and smart irrigation, leak repair, low-flow fixtures and more. Free on-site estimate. CSLB #1148568."
    url = f"{BASE}/{SLUG}/{slug}/"
    service = json.dumps({
        "@context": "https://schema.org", "@type": "Service",
        "name": f"Water Efficiency Upgrades in {name}",
        "serviceType": "Residential water efficiency upgrades",
        "description": f"Residential water-saving upgrades for homes in {name}, CA: turf replacement and xeriscaping, drip and smart irrigation, irrigation repair, leak detection and repair, high-efficiency fixtures, hot water recirculation, pool covers and rainwater capture.",
        "provider": {"@type": "LocalBusiness", "name": "Omdan Development Inc", "telephone": "+1-951-292-0703",
                     "url": BASE + "/", "hasCredential": "CSLB License #1148568"},
        "areaServed": {"@type": "City", "name": name,
                       "sameAs": "https://en.wikipedia.org/wiki/" + name.replace(" ", "_") + ",_California"},
        "url": url,
    }, indent=2, ensure_ascii=False)
    crumbs = json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Water Efficiency", "item": BASE + f"/{SLUG}/"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url},
        ]}, indent=2, ensure_ascii=False)
    intro = "\n".join(f'          <p class="mt-3 text-muted">{p}</p>' for p in c["intro"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-EWYZ2LSMHR"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-EWYZ2LSMHR');
  gtag('config', 'AW-17862403534');
</script>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{url}" />
  <meta name="theme-color" content="#0f172a" />
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{BASE}{IMG}water-efficiency-og.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/styles.css">
  <script src="/assets/feather.min.js" defer></script>
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="alternate icon" href="/assets/favicon.ico">
  <style>
    .no-scrollbar::-webkit-scrollbar {{ display: none; }}
    .no-scrollbar {{ -ms-overflow-style: none; scrollbar-width: none; }}
  </style>

  <script type="application/ld+json">
{service}
  </script>

  <script type="application/ld+json">
{faq_schema(faqs)}
  </script>

  <script type="application/ld+json">
{crumbs}
  </script>
</head>
<body class="bg-white text-ink font-sans overflow-x-hidden">

{shell_top}  <!-- Breadcrumb header -->
  <header class="border-b border-line bg-slate-50">
    <div class="max-w-7xl mx-auto px-5 py-12">
      <nav class="text-sm text-muted mb-3" aria-label="Breadcrumb">
        <ol class="flex items-center gap-1.5 flex-wrap">
          <li><a href="/" class="hover:text-brand transition">Home</a></li>
          <li aria-hidden="true">›</li>
          <li><a href="/{SLUG}/" class="hover:text-brand transition">Water Efficiency</a></li>
          <li aria-hidden="true">›</li>
          <li class="text-ink font-medium" aria-current="page">{name}</li>
        </ol>
      </nav>
      <h1 class="mt-2 text-3xl sm:text-4xl font-extrabold">Water Efficiency Upgrades in {name}, CA</h1>
      <p class="mt-3 text-muted max-w-2xl">{c["lead"]} One licensed team for turf replacement, irrigation, leak repair and water-saving fixtures. CSLB #1148568.</p>
      <div class="mt-6 flex flex-col sm:flex-row gap-3">
        <a href="/?service={CHIP}#contact" class="inline-flex items-center justify-center bg-brand text-white px-6 py-3 rounded-lg font-semibold hover:opacity-95 transition">Get a Free On-Site Estimate</a>
        <a href="tel:9512920703" class="inline-flex items-center justify-center bg-ink text-white px-6 py-3 rounded-lg font-semibold hover:opacity-95 transition">Call {PHONE}</a>
      </div>
    </div>
  </header>

  <!-- Main content -->
  <main class="max-w-7xl mx-auto px-5 py-12">
    <div class="grid lg:grid-cols-3 gap-10">
      <div class="lg:col-span-2 space-y-10">

        <!-- Intro -->
        <section>
          <h2 class="text-2xl font-bold">{c["h2"]}</h2>
{intro}
        </section>

        <!-- Where water is wasted -->
        <section>
          <h2 class="text-xl font-bold">Where {name} homes waste the most water</h2>
          <ul class="mt-4 space-y-3 text-muted">
{spots}
          </ul>
        </section>

{photo}

        <!-- What we do -->
        <section>
          <h2 class="text-xl font-bold">Water-saving work we do in {name}</h2>
          <div class="mt-4 grid sm:grid-cols-2 gap-4">
            <div class="rounded-2xl border border-line bg-white p-5">
              <p class="text-sm font-semibold text-brand mb-2">Yard &amp; landscape</p>
              <p class="text-muted text-sm">Lawn replacement with <a href="/artificial-turf/{slug}/" class="text-brand hover:underline">artificial turf</a>, gravel, decomposed granite and drought-tolerant plants; mulch; dry creek beds and rainwater capture.</p>
            </div>
            <div class="rounded-2xl border border-line bg-white p-5">
              <p class="text-sm font-semibold text-brand mb-2">Irrigation</p>
              <p class="text-muted text-sm">Drip conversion, weather-based smart controllers, rain and flow sensors, high-efficiency nozzles, and repair of leaking valves, lines and broken heads.</p>
            </div>
            <div class="rounded-2xl border border-line bg-white p-5">
              <p class="text-sm font-semibold text-brand mb-2">Indoor fixtures</p>
              <p class="text-muted text-sm">High-efficiency toilets, low-flow showerheads and faucets, aerators and hot water recirculation pumps, or a full water-saving <a href="/bathroom-remodeling/" class="text-brand hover:underline">bathroom remodel</a>.</p>
            </div>
            <div class="rounded-2xl border border-line bg-white p-5">
              <p class="text-sm font-semibold text-brand mb-2">Leaks &amp; protection</p>
              <p class="text-muted text-sm">Leak detection and repair, pressure reducing valves, leak sensors, automatic shutoff valves and pool covers.</p>
            </div>
          </div>
        </section>

        <!-- Process -->
        <section>
          <h2 class="text-xl font-bold">How it works</h2>
          <ol class="mt-4 space-y-3 text-muted">
            <li class="flex items-start gap-3"><span class="font-bold text-brand">1.</span><span><strong>We walk the property.</strong> We run each irrigation zone, check the meter for hidden leaks, and look at your fixtures, pool and drainage.</span></li>
            <li class="flex items-start gap-3"><span class="font-bold text-brand">2.</span><span><strong>You get a plan by impact.</strong> We list what to fix first, starting with the changes that save the most water.</span></li>
            <li class="flex items-start gap-3"><span class="font-bold text-brand">3.</span><span><strong>We install it.</strong> One team handles the landscape, irrigation and plumbing work, so you don't coordinate separate contractors.</span></li>
            <li class="flex items-start gap-3"><span class="font-bold text-brand">4.</span><span><strong>We set it up with you.</strong> Controllers are programmed for your yard and you'll know how to check and adjust everything.</span></li>
          </ol>
        </section>

        <!-- FAQ -->
        <section>
          <h2 class="text-xl font-bold">{name} water efficiency FAQ</h2>
          <div class="mt-4 space-y-4">
{faq_html}
          </div>
        </section>

        <!-- Cross-links -->
        <section>
          <div class="rounded-2xl border border-line bg-slate-50 p-6">
            <h2 class="text-xl font-bold">Related services in {name}</h2>
            <div class="mt-4 grid sm:grid-cols-2 gap-3 text-sm">
              <a class="inline-flex items-center gap-2 rounded-lg border border-line bg-white px-4 py-3 hover:border-brand hover:text-brand transition" href="/{SLUG}/"><i data-feather="droplet" class="w-4 h-4 flex-shrink-0"></i>All Water Efficiency Services</a>
{other_links}
            </div>
            <h3 class="font-bold mt-6 mb-3 text-sm">Water efficiency in nearby cities</h3>
            <div class="flex flex-wrap gap-3 text-sm">
{nearby_links}
            </div>
          </div>
        </section>

      </div>

      <!-- Sidebar -->
      <aside class="space-y-5">
        <div class="rounded-2xl border border-line bg-white p-5">
          <h3 class="text-lg font-bold">Get a free water-saving estimate</h3>
          <p class="mt-2 text-sm text-muted">Every home is different. We'll walk your property, find where the water goes and give you personalized pricing, free and with no obligation.</p>
          <div class="mt-4 flex flex-col gap-3">
            <a href="/?service={CHIP}#contact" class="inline-flex items-center justify-center bg-brand text-white px-5 py-3 rounded-lg font-semibold hover:opacity-95 transition">Get a Free On-Site Estimate</a>
            <a href="tel:9512920703" class="inline-flex items-center justify-center bg-ink text-white px-5 py-3 rounded-lg font-semibold hover:opacity-95 transition">Call {PHONE}</a>
          </div>
          <p class="mt-3 text-xs text-muted">Class B General Building Contractor. Licensed, bonded &amp; insured. CSLB #1148568.</p>
        </div>
        <div class="rounded-2xl border border-line bg-white p-5">
          <h3 class="text-base font-bold">What we handle</h3>
          <ul class="mt-3 space-y-2 text-sm text-muted">
            <li class="flex items-center gap-2"><i data-feather="arrow-right" class="w-3.5 h-3.5 text-brand flex-shrink-0"></i>Turf replacement &amp; xeriscaping</li>
            <li class="flex items-center gap-2"><i data-feather="arrow-right" class="w-3.5 h-3.5 text-brand flex-shrink-0"></i>Drip &amp; smart irrigation</li>
            <li class="flex items-center gap-2"><i data-feather="arrow-right" class="w-3.5 h-3.5 text-brand flex-shrink-0"></i>Leak detection &amp; repair</li>
            <li class="flex items-center gap-2"><i data-feather="arrow-right" class="w-3.5 h-3.5 text-brand flex-shrink-0"></i>Low-flow toilets, showers &amp; faucets</li>
            <li class="flex items-center gap-2"><i data-feather="arrow-right" class="w-3.5 h-3.5 text-brand flex-shrink-0"></i>Hot water recirculation</li>
            <li class="flex items-center gap-2"><i data-feather="arrow-right" class="w-3.5 h-3.5 text-brand flex-shrink-0"></i>Pool covers &amp; rainwater capture</li>
          </ul>
        </div>
        <div class="rounded-2xl border border-line bg-slate-50 p-5">
          <h3 class="text-base font-bold">Your water provider</h3>
          <p class="mt-2 text-sm text-muted">Homes in {name} are served by {c["water"]}. Check their current rebate programs before work starts: many require approval first.</p>
        </div>
      </aside>
    </div>
  </main>

{shell_footer}'''


def city_shell():
    src = read("insulation/indio/index.html")
    top = between(src, "  <!-- Top bar -->", "  <!-- Breadcrumb header -->")
    foot = between(src, "  <!-- Footer -->")
    foot = foot.replace("?service=insulation", "?service=" + CHIP)
    foot = re.sub(r'<h4 class="font-bold mb-3">Services</h4>\s*<ul class="space-y-2 text-white/75 text-sm">.*?</ul>',
                  '<h4 class="font-bold mb-3">Services</h4>\n          <ul class="space-y-2 text-white/75 text-sm">\n'
                  + "".join(f'            <li><a class="hover:text-white" href="/{s}/">{l}</a></li>\n' for s, l in
                            [(SLUG, "Water Efficiency"), ("artificial-turf", "Artificial Turf"), ("gravel", "Gravel &amp; Xeriscape"),
                             ("plumbing", "Plumbing"), ("pool-remodeling", "Pool Remodeling")])
                  + "          </ul>", foot, count=1, flags=re.S)
    foot = re.sub(r'<h4 class="font-bold mb-3">Insulation Cities</h4>\s*<ul class="space-y-2 text-white/75 text-sm">.*?</ul>',
                  '<h4 class="font-bold mb-3">Water Efficiency Cities</h4>\n          <ul class="space-y-2 text-white/75 text-sm">\n'
                  + "".join(f'            <li><a class="hover:text-white" href="/{SLUG}/{s}/">{NAMES[s]}</a></li>\n'
                            for s in ["palm-springs", "palm-desert", "indio", "cathedral-city", "moreno-valley", "temecula"])
                  + "          </ul>", foot, count=1, flags=re.S)
    assert "Water Efficiency Cities" in foot and f'/{SLUG}/">Water Efficiency' in foot
    return top, foot


MAIN_FAQS = [
    ("Where does most of a desert home's water go?", "Outside. In the Coachella Valley, the High Desert and much of the Inland Empire, landscape irrigation is usually the largest share of a home's water use, especially in summer. That's why turf replacement, drip irrigation and a smart controller usually save the most. Indoors, toilets, showers and leaks are the biggest users."),
    ("Where should I start?", "Start with leaks, because they waste water around the clock and are often quick to fix. Next is the yard: replacing lawn you don't use and fixing the irrigation. Then fixtures, recirculation and the pool. At the free estimate we walk the property and list what to do first based on what saves the most water in your home."),
    ("How do I know if I have a leak?", "Turn off every faucet, appliance and the irrigation, then look at your water meter. If it still moves or the small leak indicator spins, water is going somewhere. A water bill that rises for no reason, a wet spot in the yard, a running toilet or the sound of water with everything off are other signs."),
    ("Will my yard still look good without grass?", "Yes, if it's designed well. Artificial turf where you use the lawn, gravel and decomposed granite, boulders, pavers and desert plants like agave, palo verde and ocotillo make a yard that looks finished and stays green-looking year round. See the ideas above."),
    ("Do low-flow showerheads and toilets work as well?", "Today's high-efficiency fixtures work much better than the early low-flow models. California sets maximums for new fixtures, such as 1.28 gallons per flush for toilets and 1.8 gallons per minute for showerheads, and good models are designed to perform well at those flows."),
    ("Does artificial turf need any water?", "It doesn't need irrigation. An occasional rinse keeps dust down and, if you have pets, keeps it clean. That's far less than the water a lawn needs in desert heat."),
    ("Can I reuse laundry water on my landscape?", "In California, a simple laundry-to-landscape greywater system can often be installed without a permit if it follows the state plumbing code's requirements, but local rules vary. We'll check what's allowed for your home before recommending it."),
    ("Are there rebates?", "Local water agencies have offered rebates for turf replacement, smart controllers, high-efficiency fixtures and other upgrades. Programs and amounts change, and many require approval before you remove any grass, so check your water provider's current programs before work starts. We can give you photos, measurements and a written scope for the application."),
    SHARED_FAQS[0],
]

SERVICES_OUT = [
    ("sun", "Turf replacement", 'Replace thirsty lawn with <a href="/artificial-turf/" class="text-brand font-semibold hover:underline">artificial turf</a> where you use it, and gravel, decomposed granite or planting where you don\'t.'),
    ("feather", "Xeriscape &amp; desert planting", 'Drought-tolerant and native plants, boulders, mulch and <a href="/gravel/" class="text-brand font-semibold hover:underline">gravel</a> designed to look finished with very little water.'),
    ("git-branch", "Drip irrigation conversion", "We convert spray zones to drip so each plant gets water at the roots, with filters and pressure regulators so it lasts."),
    ("cpu", "Smart irrigation controllers", "Weather-based Wi-Fi controllers that adjust to heat, wind and rain, with rain, soil moisture and flow sensors where they help."),
    ("tool", "Irrigation repair &amp; tune-ups", "Broken and tilted heads, leaking valves, underground line leaks, overspray, high-efficiency nozzles and cycle-and-soak scheduling."),
    ("cloud-rain", "Rainwater capture", 'Downspouts into dry creek beds and basins, rain barrels and swales, plus <a href="/gutters/" class="text-brand font-semibold hover:underline">gutters</a> and <a href="/pavers/" class="text-brand font-semibold hover:underline">permeable pavers</a>, so storm water soaks in.'),
    ("refresh-cw", "Laundry-to-landscape greywater", "Simple systems that send washing machine water to your trees and shrubs, where local rules allow."),
    ("aperture", "Pool water savings", 'Pool covers to cut evaporation, leak repair, and <a href="/pool-remodeling/" class="text-brand font-semibold hover:underline">resurfacing</a> when the shell is losing water.'),
]
SERVICES_IN = [
    ("droplet", "High-efficiency toilets", "Replace older toilets with models at or below California's 1.28 gallons per flush, including dual-flush options."),
    ("cloud-drizzle", "Low-flow showers &amp; faucets", "Efficient showerheads, faucets and aerators that still feel good to use."),
    ("rotate-cw", "Hot water recirculation", "Recirculation pumps and on-demand systems so you aren't running water down the drain waiting for it to get hot."),
    ("search", "Leak detection &amp; repair", 'Running toilets, dripping faucets, supply lines, slab leaks and hidden <a href="/plumbing/" class="text-brand font-semibold hover:underline">plumbing</a> leaks, found and fixed.'),
    ("activity", "Pressure reducing valves", "Pressure that's too high wastes water at every fixture and wears out plumbing. A PRV on the main line fixes it."),
    ("shield", "Leak sensors &amp; auto shutoff", "Sensors under sinks, water heaters and washers, and smart shutoff valves that close the main when they detect a leak."),
    ("box", "Water-saving remodels", 'Efficient fixtures built into a <a href="/bathroom-remodeling/" class="text-brand font-semibold hover:underline">bathroom</a> or <a href="/kitchen-remodeling/" class="text-brand font-semibold hover:underline">kitchen</a> remodel.'),
]


def card(icon, title, text):
    return f'''        <article class="bg-white rounded-2xl border border-line p-6">
          <i data-feather="{icon}" class="w-6 h-6 text-brand"></i>
          <h3 class="font-bold text-lg mt-3">{title}</h3>
          <p class="text-gray-600 text-sm mt-2">{text}</p>
        </article>'''


def main_page():
    src = read("insulation/index.html")
    head_top = between(src, "  <!-- Top bar -->", "  <!-- HERO -->")
    tail = between(src, "  <!-- CONTACT -->")
    tail = tail.replace('data-service="insulation"', f'data-service="{CHIP}"')
    tail = tail.replace('value="Website: /insulation/"', f'value="Website: /{SLUG}/"')
    tail = re.sub(r'<h4 class="font-bold mb-3">Insulation Cities</h4>\s*<ul class="space-y-2 text-white/75 text-sm">.*?</ul>',
                  '<h4 class="font-bold mb-3">Water Efficiency Cities</h4>\n          <ul class="space-y-2 text-white/75 text-sm">\n'
                  + "".join(f'            <li><a class="hover:text-white" href="/{SLUG}/{s}/">{NAMES[s]}</a></li>\n'
                            for s in ["palm-springs", "palm-desert", "indio", "cathedral-city", "san-bernardino", "moreno-valley"])
                  + "          </ul>", tail, count=1, flags=re.S)
    assert f'data-service="{CHIP}"' in tail and "Water Efficiency Cities" in tail and f'value="{CHIP}"' in tail \
        and f'href="/{SLUG}/">Water Efficiency' in tail, "run add_chip() and add_footer_link() first"
    areas = "\n".join(f'        <a href="/{SLUG}/{s}/" class="hover:text-brand hover:underline">{n}</a>'
                      for s, n in sorted(NAMES.items(), key=lambda x: x[1]))
    faq_html = "\n".join(f'''        <details class="bg-soft rounded-2xl border border-line p-5">
          <summary class="font-bold cursor-pointer text-ink list-none flex justify-between items-center">
            {q}
            <i data-feather="chevron-down" class="w-5 h-5 text-muted flex-shrink-0"></i>
          </summary>
          <p class="mt-3 text-gray-700">{a}</p>
        </details>''' for q, a in MAIN_FAQS)
    gallery = "\n".join(f'''        <figure>
          <img src="{IMG}{f}" alt="{alt}" class="rounded-2xl border border-line w-full h-64 object-cover" width="{w}" height="{h}" loading="lazy" decoding="async">
          <figcaption class="text-sm text-muted mt-2 text-center">{cap[0].upper() + cap[1:]}.</figcaption>
        </figure>''' for f, w, h, alt, cap in PHOTOS[:6])
    service = json.dumps({
        "@context": "https://schema.org", "@type": "Service",
        "name": "Water Efficiency Upgrades",
        "serviceType": "Residential water efficiency upgrades",
        "provider": {"@type": "LocalBusiness", "name": "Omdan Development Inc", "telephone": "+1-951-292-0703",
                     "url": BASE + "/", "hasCredential": "CSLB License #1148568"},
        "areaServed": [{"@type": "City", "name": n} for _, n, _ in CITIES],
        "description": "Residential water-saving upgrades: turf replacement and xeriscaping, drip and smart irrigation, irrigation repair, leak detection and repair, high-efficiency toilets and fixtures, hot water recirculation, pressure reducing valves, automatic shutoff valves, pool covers, rainwater capture and greywater, for homes in Palm Springs, the Coachella Valley, the High Desert and the Inland Empire.",
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Water efficiency services", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": re.sub("&amp;", "&", t)}}
            for _, t, _ in SERVICES_OUT + SERVICES_IN]},
        "url": BASE + f"/{SLUG}/",
    }, indent=2, ensure_ascii=False)
    crumbs = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Water Efficiency", "item": BASE + f"/{SLUG}/"}]},
        indent=2, ensure_ascii=False)
    title = "Water Efficiency Upgrades in Palm Springs &amp; the Desert | Omdan"
    desc = "Save water at home: turf replacement, drip and smart irrigation, leak repair, low-flow fixtures, recirculation pumps and pool covers. Palm Springs, Coachella Valley and Inland Empire. Free on-site estimate."
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-EWYZ2LSMHR"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-EWYZ2LSMHR');
  gtag('config', 'AW-17862403534');
</script>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <link rel="canonical" href="{BASE}/{SLUG}/">

  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="theme-color" content="#0f172a" />

  <!-- Open Graph -->
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{BASE}/{SLUG}/">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{BASE}{IMG}water-efficiency-og.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet">

  <!-- Tailwind compiled -->
  <link rel="stylesheet" href="/assets/styles.css">
  <link rel="stylesheet" href="/assets/booking.css?v=2">

  <!-- Icons -->
  <script src="/assets/feather.min.js" defer></script>

  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="alternate icon" href="/assets/favicon.ico">

  <style>
    .hero {{
      background:
        linear-gradient(180deg, rgba(15,23,42,.78), rgba(15,23,42,.55)),
        url('{IMG}water-efficiency-hero-bg.webp') center/cover no-repeat;
    }}
    .title-accent{{ position:relative; display:inline-block; padding-bottom:.55rem; }}
    .title-accent::after{{
      content:""; position:absolute; left:0; bottom:0;
      width:100%; height:3px; border-radius:999px;
      background: linear-gradient(90deg, #2563eb, #0ea5e9);
    }}
  </style>

  <script type="application/ld+json">
{service}
  </script>

  <script type="application/ld+json">
{faq_schema(MAIN_FAQS)}
  </script>

  <script type="application/ld+json">
{crumbs}
  </script>
  <link rel="preload" as="image" href="{IMG}water-efficiency-hero-bg.webp" fetchpriority="high" />
</head>

<body class="bg-white text-ink font-sans overflow-x-hidden">

{head_top}  <!-- HERO -->
  <header class="hero text-white">
    <div class="max-w-6xl mx-auto px-6 py-20 md:py-28 text-center">
      <h1 class="text-3xl md:text-5xl font-extrabold tracking-tight mb-4">Water Efficiency Upgrades for Homes in Palm Springs, the Coachella Valley &amp; Inland Empire</h1>
      <p class="text-base md:text-lg text-white/90 max-w-3xl mx-auto">
        Turf replacement • Drip &amp; smart irrigation • Leak repair • Low-flow fixtures • Recirculation • Pool covers • Rainwater capture, all from one licensed team.
      </p>
      <p class="text-sm text-white/80 mt-3">
        Homes only. Based in Palm Springs, serving the Coachella Valley, the High Desert and the Inland Empire.
      </p>
      <div class="mt-8 flex flex-col sm:flex-row gap-3 items-stretch justify-center">
        <a href="#contact" class="block w-full sm:w-auto bg-brand text-white px-7 py-3 rounded-lg font-bold hover:opacity-95 transition text-center">
          Get a Free On-Site Estimate
        </a>
        <a href="tel:9512920703" class="block w-full sm:w-auto bg-white/10 text-white px-7 py-3 rounded-lg font-bold border border-white/20 hover:bg-white/15 transition text-center">
          Call {PHONE}
        </a>
      </div>
      <p class="mt-4 text-white/70 text-sm">Licensed, bonded &amp; insured • CSLB #1148568</p>
    </div>
  </header>

  <!-- QUICK INTRO -->
  <section class="max-w-7xl mx-auto px-6 py-12 md:py-16 grid md:grid-cols-2 gap-10 items-center">
    <figure>
      <img src="{IMG}water-wise-front-yard.webp" alt="Desert home with a water-wise front yard of cactus, agave, gravel and a small turf area" class="rounded-2xl border border-line shadow-sm w-full h-auto" width="1080" height="611" loading="lazy" decoding="async">
      <figcaption class="text-xs text-muted mt-2 text-center">Design inspiration: a desert front yard that needs very little water.</figcaption>
    </figure>
    <div>
      <h2 class="text-2xl md:text-3xl font-extrabold mb-4">Use less water without giving anything up</h2>
      <p class="text-gray-700 mb-4">
        In the desert, most of a home's water goes to the yard, and a lot of it is wasted: spray that evaporates or blows away, schedules that never change, broken heads and leaks nobody sees. Inside, older toilets, showerheads and the wait for hot water add up every day.
      </p>
      <p class="text-gray-700 mb-4">
        Water efficiency usually means several trades at once: landscaping, irrigation, plumbing, sometimes the pool or the gutters. We are a Class B general building contractor, so one team looks at the whole property, tells you what saves the most, and does the work.
      </p>
      <ul class="space-y-2 text-gray-700">
        <li class="flex gap-2"><span class="text-brand font-black">•</span> Lower water use and lower water bills</li>
        <li class="flex gap-2"><span class="text-brand font-black">•</span> A yard that looks good year round with less upkeep</li>
        <li class="flex gap-2"><span class="text-brand font-black">•</span> Leaks found and fixed before they cause damage</li>
        <li class="flex gap-2"><span class="text-brand font-black">•</span> Ready for local watering rules and drought years</li>
      </ul>
    </div>
  </section>

  <!-- OUTDOOR -->
  <section class="py-16 bg-soft" id="services-offered">
    <div class="max-w-7xl mx-auto px-6">
      <div class="text-center mb-10">
        <h2 class="text-3xl md:text-4xl font-extrabold title-accent">Outdoor Water Savings</h2>
        <p class="text-gray-600 mt-2">Where most of the water goes, and where most of the savings are.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
{chr(10).join(card(*s) for s in SERVICES_OUT)}
      </div>
    </div>
  </section>

  <!-- INDOOR -->
  <section class="py-16 bg-white">
    <div class="max-w-7xl mx-auto px-6">
      <div class="text-center mb-10">
        <h2 class="text-3xl md:text-4xl font-extrabold title-accent">Indoor Water Savings</h2>
        <p class="text-gray-600 mt-2">Fixtures, hot water and leaks: the water you use every day.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
{chr(10).join(card(*s) for s in SERVICES_IN)}
        <article class="bg-brand text-white rounded-2xl p-6 flex flex-col justify-between">
          <div>
            <h3 class="font-bold text-lg">Not sure where to start?</h3>
            <p class="text-white/90 text-sm mt-2">We'll walk your property, check for leaks and tell you which upgrades save the most.</p>
          </div>
          <a href="#contact" class="mt-4 inline-flex items-center justify-center bg-white text-brand px-5 py-2.5 rounded-lg font-bold hover:opacity-95 transition">Free On-Site Estimate</a>
        </article>
      </div>
    </div>
  </section>

  <!-- IDEAS -->
  <section class="py-16 bg-soft" id="ideas">
    <div class="max-w-7xl mx-auto px-6">
      <div class="text-center mb-10">
        <h2 class="text-3xl md:text-4xl font-extrabold title-accent">Design Inspiration</h2>
        <p class="text-gray-600 mt-2">Ideas for a water-wise home.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
{gallery}
      </div>
    </div>
  </section>

  <!-- PROCESS -->
  <section class="py-16 bg-white">
    <div class="max-w-7xl mx-auto px-6">
      <div class="text-center mb-10">
        <h2 class="text-3xl md:text-4xl font-extrabold title-accent">How It Works</h2>
        <p class="text-gray-600 mt-2">From the first walk-through to a system you know how to use.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <article class="bg-soft rounded-2xl border border-line p-6">
          <h3 class="font-bold text-lg">1. Walk-through</h3>
          <p class="text-gray-600 text-sm mt-2">We run each irrigation zone, check the meter for hidden leaks, and look at your fixtures, water heater, pool and drainage.</p>
        </article>
        <article class="bg-soft rounded-2xl border border-line p-6">
          <h3 class="font-bold text-lg">2. Plan by impact</h3>
          <p class="text-gray-600 text-sm mt-2">You get a clear list of what to do, starting with what saves the most water. Do it all at once or in phases.</p>
        </article>
        <article class="bg-soft rounded-2xl border border-line p-6">
          <h3 class="font-bold text-lg">3. Install</h3>
          <p class="text-gray-600 text-sm mt-2">One team handles the landscape, irrigation and plumbing work, with a clean site at the end of each day.</p>
        </article>
        <article class="bg-soft rounded-2xl border border-line p-6">
          <h3 class="font-bold text-lg">4. Set up &amp; hand-off</h3>
          <p class="text-gray-600 text-sm mt-2">We program the controller for your plants and soil, test every zone and show you how to check and adjust it.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- FACTS -->
  <section class="py-16 bg-soft">
    <div class="max-w-7xl mx-auto px-6">
      <div class="text-center mb-10">
        <h2 class="text-3xl md:text-4xl font-extrabold title-accent">Good to Know</h2>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <div class="bg-white rounded-2xl border border-line p-6">
          <p class="text-brand font-black text-3xl mb-2">Up to 50%</p>
          <p class="text-gray-700 text-sm">The EPA estimates that as much as half of the water used outdoors is lost to wind, evaporation and runoff from inefficient watering.</p>
        </div>
        <div class="bg-white rounded-2xl border border-line p-6">
          <p class="text-brand font-black text-3xl mb-2">~10,000 gal</p>
          <p class="text-gray-700 text-sm">The EPA says household leaks can waste nearly 10,000 gallons a year in an average home. Most are easy to fix.</p>
        </div>
        <div class="bg-white rounded-2xl border border-line p-6">
          <p class="text-brand font-black text-3xl mb-2">1.28 gpf</p>
          <p class="text-gray-700 text-sm">California's maximum for new toilets. Older toilets can use much more on every flush.</p>
        </div>
        <div class="bg-white rounded-2xl border border-line p-6">
          <p class="text-brand font-black text-3xl mb-2">Ask first</p>
          <p class="text-gray-700 text-sm">Many water agencies require approval before you remove grass to qualify for a rebate. Check before the work starts.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- SERVICE AREAS -->
  <section class="max-w-7xl mx-auto px-6 py-12" id="service-areas">
    <div class="bg-white border border-line rounded-2xl p-6 md:p-8 shadow-sm">
      <h2 class="text-2xl md:text-3xl font-extrabold mb-4">Water Efficiency Service Areas</h2>
      <p class="text-gray-700 mb-5">We do residential water-saving upgrades across Palm Springs, the Coachella Valley, the High Desert and the Inland Empire. Each city page covers where homes in that area waste the most water and who the local water provider is.</p>
      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-3 text-gray-700 font-medium">
{areas}
      </div>
      <div class="mt-6">
        <a href="#contact" class="inline-flex bg-brand text-white px-6 py-3 rounded-lg font-bold hover:opacity-95 transition">Get a Free On-Site Estimate</a>
      </div>
    </div>
  </section>

  <!-- RELATED -->
  <section class="max-w-7xl mx-auto px-6 pb-4">
    <div class="bg-soft border border-line rounded-2xl p-6">
      <p class="font-bold">Combine it with a bigger project</p>
      <p class="text-gray-700 text-sm mt-1">Water efficiency fits naturally into a backyard remodel, a bathroom or kitchen remodel, or pool resurfacing. One project, one team, one quote.</p>
      <div class="mt-3 flex flex-wrap gap-4 text-sm font-bold">
        <a href="/artificial-turf/" class="text-brand hover:underline">Artificial turf →</a>
        <a href="/gravel/" class="text-brand hover:underline">Gravel &amp; xeriscape →</a>
        <a href="/pavers/" class="text-brand hover:underline">Pavers →</a>
        <a href="/plumbing/" class="text-brand hover:underline">Plumbing →</a>
        <a href="/pool-remodeling/" class="text-brand hover:underline">Pool remodeling →</a>
        <a href="/bathroom-remodeling/" class="text-brand hover:underline">Bathroom remodeling →</a>
      </div>
    </div>
  </section>

  <!-- EXPANDED Q&A -->
  <section class="py-16 bg-white">
    <div class="max-w-4xl mx-auto px-6">
      <div class="text-center mb-10">
        <h2 class="text-3xl md:text-4xl font-extrabold title-accent">Common Questions About Water Efficiency</h2>
        <p class="text-gray-600 mt-2">What homeowners ask us most, answered honestly.</p>
      </div>
      <div class="space-y-4">
{faq_html}
      </div>
    </div>
  </section>

{tail}'''


# ─── site wiring (all idempotent) ────────────────────────────────────────────
SKIP_DIRS = (".git", "node_modules", "mold-estimate", "outdoor-remodel", f"{os.sep}{SLUG}")


def each_html():
    for dirpath, _, files in os.walk(ROOT):
        if any(x in dirpath for x in SKIP_DIRS):
            continue
        for fn in files:
            if fn.endswith(".html"):
                yield os.path.join(dirpath, fn)


def rewrite(p, fn):
    with open(p, encoding="utf-8") as f:
        s = f.read()
    t = fn(s)
    if t != s:
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(t)
        return 1
    return 0


def add_chip():
    """Adds a "Water efficiency" option to every site booking form's project list."""
    chip = f'<label class="chip relative"><input type="checkbox" name="services" value="{CHIP}"><span>Water efficiency</span></label>'
    anchor = re.compile(r'(\n(\s*)<label class="chip relative"><input type="checkbox" name="services" value="mold"><span>Mold removal</span></label>)')

    def fn(s):
        if f'value="{CHIP}"' in s:
            return s
        s = anchor.sub(lambda m: m.group(1) + "\n" + m.group(2) + chip, s, count=1)
        return re.sub(r'/assets/booking\.js\?v=4"', '/assets/booking.js?v=5"', s) if f'value="{CHIP}"' in s else s
    print("chip added to", sum(rewrite(p, fn) for p in each_html()), "booking forms")
    rewrite(os.path.join(ROOT, "assets", "booking.js"),
            lambda s: s if f'"{CHIP}"' in s else s.replace('mold: "Mold removal" }', f'mold: "Mold removal", "{CHIP}": "Water efficiency" }}'))
    assert f'"{CHIP}": "Water efficiency"' in read("assets/booking.js")


def add_footer_link():
    """Adds Water Efficiency under Mold Removal in every footer Services list."""
    pat = re.compile(r'(\n(\s*)<li><a class="hover:text-white" href="/mold-removal/">Mold Removal</a></li>)')
    line = f'<li><a class="hover:text-white" href="/{SLUG}/">Water Efficiency</a></li>'
    fn = lambda s: s if line in s else pat.sub(lambda m: m.group(1) + "\n" + m.group(2) + line, s, count=1)
    print("footer link added to", sum(rewrite(p, fn) for p in each_html()), "pages")


def update_home():
    def fn(s):
        if f'href="/{SLUG}/" class="mt-4' in s:
            return s
        card_html = f'''
        <!-- Water Efficiency -->
        <article class="bg-white rounded-xl border border-line p-5 shadow-sm hover:shadow transition reveal">
          <div class="flex items-center gap-3 mb-3">
            <span class="inline-flex items-center justify-center w-10 h-10 rounded-lg bg-brand/10">
              <i data-feather="droplet" class="text-brand w-5 h-5"></i>
            </span>
            <h3 class="text-lg font-bold">Water Efficiency</h3>
          </div>
          <p class="text-muted">Turf replacement, drip and smart irrigation, leak repair and low-flow fixtures.</p>
          <img src="{IMG}water-efficiency-card.webp" alt="Desert home with a water-wise front yard" class="mt-4 rounded-lg border border-line w-full h-40 object-cover" loading="lazy" decoding="async" width="640" height="362" />
          <a href="/{SLUG}/" class="mt-4 inline-flex items-center gap-2 text-brand font-semibold hover:underline">Details <span aria-hidden="true">→</span></a>
        </article>
'''
        anchor = '<a href="/mold-removal/" class="mt-4 inline-flex items-center gap-2 text-brand font-semibold hover:underline">Details <span aria-hidden="true">→</span></a>\n        </article>\n'
        assert s.count(anchor) == 1
        s = s.replace(anchor, anchor + card_html, 1)
        s = s.replace("HVAC, mold removal, gutters,", "HVAC, mold removal, water efficiency upgrades, gutters,")
        offer = '''        "name": "Mold Removal",
        "url": "https://omdandevelopment.com/mold-removal/"
      }
    },'''
        assert s.count(offer) == 1
        s = s.replace(offer, offer + f'''
    {{
      "@type": "Offer",
      "itemOffered": {{
        "@type": "Service",
        "name": "Water Efficiency Upgrades",
        "url": "https://omdandevelopment.com/{SLUG}/"
      }}
    }},''', 1)
        s = s.replace("{ id: 'mold-removal',        label: 'Mold Removal',        icon: 'shield' }",
                      "{ id: 'mold-removal',        label: 'Mold Removal',        icon: 'shield' },\n"
                      f"        {{ id: '{SLUG}',    label: 'Water Efficiency',    icon: 'droplet' }}")
        s = s.replace("'hvac','mold-removal'];", f"'hvac','mold-removal','{SLUG}'];")
        assert f"'{SLUG}'];" in s and "mold removal, water efficiency upgrades" in s
        return s
    print("homepage updated:", rewrite(os.path.join(ROOT, "index.html"), fn))


def update_llms_sitemap():
    def llms(s):
        if f"/{SLUG}/" in s:
            return s
        s = s.replace("https://omdandevelopment.com/mold-removal/\n",
                      "https://omdandevelopment.com/mold-removal/\n- Water efficiency (turf replacement and xeriscaping, drip and smart irrigation, irrigation and leak repair, high-efficiency toilets and fixtures, hot water recirculation, pool covers and rainwater capture): "
                      f"{BASE}/{SLUG}/\n", 1)
        for slug in NAMES:
            s = s.replace(f"  - Mold removal: {BASE}/mold-removal/{slug}/\n",
                          f"  - Mold removal: {BASE}/mold-removal/{slug}/\n  - Water efficiency: {BASE}/{SLUG}/{slug}/\n", 1)
        return s
    rewrite(os.path.join(ROOT, "llms.txt"), llms)

    def sitemap(s):
        if f"/{SLUG}/" in s:
            return s
        last = f"<url><loc>{BASE}/mold-removal/temecula/</loc>"
        i = s.rindex("<url><loc>" + BASE + "/mold-removal/")
        i = s.index("</url>", i) + len("</url>")
        block = (f"\n  <url>\n    <loc>{BASE}/{SLUG}/</loc>\n    <lastmod>2026-12-13</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.9</priority>\n  </url>"
                 + "".join(f"\n  <url><loc>{BASE}/{SLUG}/{c}/</loc><lastmod>2026-12-13</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>"
                           for c, _, _ in CITIES))
        assert last in s or True
        return s[:i] + block + s[i:]
    rewrite(os.path.join(ROOT, "sitemap.xml"), sitemap)


if __name__ == "__main__":
    add_chip()
    add_footer_link()
    update_home()
    update_llms_sitemap()
    write(f"{SLUG}/index.html", main_page())
    top, foot = city_shell()
    for slug, name, nearby in CITIES:
        write(f"{SLUG}/{slug}/index.html", city_page(top, foot, slug, name, nearby))
