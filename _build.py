#!/usr/bin/env python3
"""Build every page of lockdirect.co.uk.

    python3 _build.py

Edit the text here (or in _content/ for the legal pages), run the script, and
commit the result. Do not edit the .html files by hand: they get overwritten.
Styles are in assets/site.css, the form and tracking in assets/site.js.

The contact email shows in the footer, legal pages and business data. To use another:

    CONTACT_EMAIL=... python3 _build.py
"""

import json
import os
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
SITE = "https://www.lockdirect.co.uk"   # the live site redirects to www

PHONE = "07397 389234"
PHONE_LINK = "tel:+447397389234"
PHONE_E164 = "+447397389234"
WHATSAPP = "447397389234"
EMAIL = os.environ.get("CONTACT_EMAIL", "lockdirect1@gmail.com").strip()
GA_ID = "G-6XH4X9V6SV"
TODAY = date.today()

PRICES = [
    ("Locked out of home", 79),
    ("Locked out of a car", 89),
    ("Lock changed", 99),
    ("uPVC door repaired", 89),
]

# ── Areas ─────────────────────────────────────────────────────────────

AREAS = [
    {"slug": "manchester", "name": "Manchester", "group": "Manchester and Salford",
     "postcodes": "M1 to M9, M14, M20", "lat": 53.4808, "lng": -2.2426, "eta": 20,
     "streets": ["Deansgate", "King Street", "Oldham Street", "Tib Street", "Stevenson Square", "Portland Street", "Cross Street", "Mosley Street"],
     "lede": "City centre and inner suburbs, from Castlefield and Deansgate to Ancoats and the Northern Quarter.",
     "intel": "Most city centre lockouts are flats. In newer blocks around M1 and M2 the flat door usually has a cylinder and a multipoint strip, and the building's front door is on a fob. Tell us the floor, the building name and whether the concierge or main entrance is open, and it saves time when the locksmith arrives.",
     "near": ["salford", "chorlton", "withington", "prestwich"]},
    {"slug": "salford", "name": "Salford", "group": "Manchester and Salford",
     "postcodes": "M3, M5, M6, M7, M27, M28", "lat": 53.4875, "lng": -2.2902, "eta": 20,
     "streets": ["Chapel Street", "The Crescent", "Liverpool Road", "Trinity Way", "Adelphi Street", "Frederick Road", "Cross Lane", "Hope Street"],
     "lede": "Salford Quays, Pendleton, Swinton and out to Worsley.",
     "intel": "Salford runs from modern apartments at the Quays to terraces and estates further out. At the Quays the problem is often a dead or lost fob, which your building manager may need to replace, so ring us before you pay for a visit. Inner Salford is mostly uPVC and timber front doors.",
     "near": ["manchester", "eccles", "prestwich", "bolton"]},
    {"slug": "eccles", "name": "Eccles", "group": "Manchester and Salford",
     "postcodes": "M30, M44", "lat": 53.4842, "lng": -2.3403, "eta": 25,
     "streets": ["Church Street", "Liverpool Road", "Bridgewater Street", "Half Edge Lane", "Monton Road", "Wellington Road", "Barton Lane", "Park Road"],
     "lede": "Eccles, Monton, Patricroft, Winton and Irlam.",
     "intel": "Eccles mixes older terraces with post-war houses and newer flats near the centre. After a house move here, changing the front and back door cylinders is the job to do first, because you can't know who still has a key.",
     "near": ["salford", "manchester", "sale", "bolton"]},
    {"slug": "prestwich", "name": "Prestwich", "group": "Manchester and Salford",
     "postcodes": "M25, M45", "lat": 53.5375, "lng": -2.2849, "eta": 25,
     "streets": ["Bury New Road", "Heys Road", "Fairfax Road", "Heaton Park Road", "Bishops Road", "Park Lane", "Sedgley Park Road", "Scholes Lane"],
     "lede": "Prestwich village, Sedgley Park, Heaton Park and Whitefield.",
     "intel": "Prestwich has a lot of 1930s semis. Many still have a timber front door with a night latch and a mortice lock, and a uPVC door at the back. If you're locked out, tell us which doors you have and which one you normally use.",
     "near": ["bury", "salford", "manchester", "oldham"]},
    {"slug": "didsbury", "name": "Didsbury", "group": "South",
     "postcodes": "M19, M20, M21", "lat": 53.4163, "lng": -2.2300, "eta": 20,
     "streets": ["Wilmslow Road", "Barlow Moor Road", "Burton Road", "School Lane", "Lapwing Lane", "Palatine Road", "Parrs Wood Road", "Fog Lane"],
     "lede": "Didsbury Village, West Didsbury, East Didsbury and Parrs Wood.",
     "intel": "Plenty of Didsbury's large Victorian houses are now flats, so there can be two locked doors between you and home: the shared front door and your own. Let us know if a neighbour can open the first one.",
     "near": ["withington", "chorlton", "cheadle", "stockport"]},
    {"slug": "withington", "name": "Withington", "group": "South",
     "postcodes": "M14, M19, M20", "lat": 53.4364, "lng": -2.2350, "eta": 20,
     "streets": ["Wilmslow Road", "Burton Road", "Old Moat Lane", "Copson Street", "Davenport Avenue", "Whitchurch Road", "Mauldeth Road", "Princess Road"],
     "lede": "Withington, Fallowfield, Ladybarn and Old Moat.",
     "intel": "Withington has many student and shared houses. If you rent, try your landlord or letting agent first, as they may have a spare key. If they need a lock changed or have to approve the work, we can speak to them directly.",
     "near": ["didsbury", "chorlton", "manchester", "stockport"]},
    {"slug": "chorlton", "name": "Chorlton", "group": "South",
     "postcodes": "M16, M21", "lat": 53.4429, "lng": -2.2715, "eta": 20,
     "streets": ["Wilbraham Road", "Beech Road", "Manchester Road", "Barlow Moor Road", "Albany Road", "High Lane", "Keppel Road", "Sandy Lane"],
     "lede": "Chorlton, Whalley Range, Chorlton Park and Firswood.",
     "intel": "Chorlton's Edwardian and Victorian terraces have all sorts of locks: original mortice locks, night latches fitted over the years, and newer uPVC doors. Older timber doors move with the weather, so a lock that sticks is sometimes a door that needs adjusting.",
     "near": ["didsbury", "withington", "sale", "manchester"]},
    {"slug": "sale", "name": "Sale", "group": "South",
     "postcodes": "M33", "lat": 53.4239, "lng": -2.3219, "eta": 25,
     "streets": ["School Road", "Cross Street", "Northenden Road", "Marsland Road", "Tatton Road", "Springfield Road", "Washway Road", "Brooklands Road"],
     "lede": "Sale, Sale Moor, Brooklands and Ashton on Mersey.",
     "intel": "Sale is mostly semis and terraces from the first half of the last century, many with replacement uPVC doors. A handle that has to be pulled up hard is an early sign that the door has dropped. Getting it adjusted then costs less than waiting for the mechanism to fail.",
     "near": ["altrincham", "chorlton", "eccles", "didsbury"]},
    {"slug": "altrincham", "name": "Altrincham", "group": "South",
     "postcodes": "WA14, WA15", "lat": 53.3838, "lng": -2.3550, "eta": 25,
     "streets": ["Stamford New Road", "George Street", "Greenwood Street", "Railway Street", "Goose Green", "The Downs", "Oxford Road", "Ashley Road"],
     "lede": "Altrincham, Hale, Bowdon and Timperley.",
     "intel": "Altrincham, Hale and Bowdon have many period houses with timber doors. Home insurers often ask for a British Standard five-lever mortice lock (BS 3621) on these. Check your policy wording before you order new locks, and read it out to us if you're not sure.",
     "near": ["sale", "cheadle", "chorlton", "didsbury"]},
    {"slug": "cheadle", "name": "Cheadle", "group": "South",
     "postcodes": "SK7, SK8", "lat": 53.4015, "lng": -2.2200, "eta": 20,
     "streets": ["High Street", "Stockport Road", "Wilmslow Road", "Manchester Road", "Schools Hill", "Ashfield Road", "Brown Lane", "Mill Lane"],
     "lede": "Cheadle, Cheadle Hulme, Gatley, Heald Green and Bramhall.",
     "intel": "Many homes in Cheadle and Cheadle Hulme have several outside doors: front, back, patio and garage. When you change locks it's worth asking for keyed-alike cylinders, so one key opens every door.",
     "near": ["stockport", "didsbury", "altrincham", "withington"]},
    {"slug": "stockport", "name": "Stockport", "group": "South",
     "postcodes": "SK1 to SK8, SK12", "lat": 53.4106, "lng": -2.1575, "eta": 25,
     "streets": ["Wellington Road", "Princes Street", "Petersgate", "Underbank", "Middle Hillgate", "Higher Hillgate", "St Petersgate", "Greek Street"],
     "lede": "Stockport town centre, Edgeley, the Heatons, Bramhall and Hazel Grove.",
     "intel": "Many Stockport homes have uPVC doors that are now 20 or 30 years old. On doors of that age the gearbox inside the door is often what wears out. It can usually be replaced without buying a new door.",
     "near": ["cheadle", "didsbury", "hyde", "withington"]},
    {"slug": "bury", "name": "Bury", "group": "North and east",
     "postcodes": "BL8, BL9, M26, M45", "lat": 53.5933, "lng": -2.2978, "eta": 25,
     "streets": ["The Rock", "Bolton Street", "Manchester Road", "Bell Lane", "Walmersley Road", "Knowsley Street", "Market Street", "Crostons Road"],
     "lede": "Bury town centre, Radcliffe, Whitefield, Tottington and Ramsbottom.",
     "intel": "Bury covers a busy town centre and spread-out villages up the Irwell valley. If you're in Ramsbottom or Holcombe Brook, allow a little longer than for the centre. We'll give you a time on the phone.",
     "near": ["prestwich", "bolton", "rochdale", "salford"]},
    {"slug": "rochdale", "name": "Rochdale", "group": "North and east",
     "postcodes": "OL10, OL11, OL12, OL15, OL16", "lat": 53.6097, "lng": -2.1561, "eta": 30,
     "streets": ["Yorkshire Street", "Drake Street", "Spotland Road", "Manchester Road", "Edenfield Road", "Whitworth Road", "Bury Road", "Halifax Road"],
     "lede": "Rochdale, Heywood, Milnrow, Littleborough and Wardle.",
     "intel": "Rochdale takes in the town and several villages, so arrival times vary more than they do closer to Manchester. Stone terraces are common, often with timber doors and traditional locks.",
     "near": ["oldham", "bury", "prestwich", "ashton"]},
    {"slug": "oldham", "name": "Oldham", "group": "North and east",
     "postcodes": "OL1 to OL4, OL8, OL9", "lat": 53.5408, "lng": -2.1114, "eta": 25,
     "streets": ["Yorkshire Street", "High Street", "Manchester Street", "Union Street", "Mumps", "Henshaw Street", "King Street", "George Street"],
     "lede": "Oldham, Royton, Chadderton, Lees and Saddleworth.",
     "intel": "Oldham has a lot of terraced and inter-war houses, with mortice locks and traditional cylinders alongside uPVC. If your key turns but the door won't open, stop turning it. A snapped key makes the job longer.",
     "near": ["rochdale", "ashton", "manchester", "prestwich"]},
    {"slug": "ashton", "name": "Ashton-under-Lyne", "short": "Ashton", "group": "North and east",
     "postcodes": "OL6, OL7", "lat": 53.4901, "lng": -2.0978, "eta": 30,
     "streets": ["Old Street", "Stamford Street", "Henry Square", "Market Avenue", "Penny Meadow", "Wellington Road", "Crickets Lane", "Albion Way"],
     "lede": "Ashton town centre, Ashton Moss, Hurst and Hartshead.",
     "intel": "Ashton is the centre of Tameside, with houses, shops and the retail parks at Ashton Moss. If you've locked your keys in the car at one of the car parks, tell us which shop you're nearest to and the car's make and registration.",
     "near": ["hyde", "oldham", "stockport", "manchester"]},
    {"slug": "hyde", "name": "Hyde", "group": "North and east",
     "postcodes": "SK14", "lat": 53.4505, "lng": -2.0820, "eta": 30,
     "streets": ["Market Street", "Clarendon Square", "Lumn Road", "Throstle Bank Street", "Mottram Road", "Talbot Road", "Greenfield Street", "Manchester Road"],
     "lede": "Hyde, Gee Cross, Newton, Godley and Hattersley.",
     "intel": "Hyde has Victorian terraces near the centre and post-war semis towards Gee Cross. It's towards the edge of the area we cover, so ring early if you can and we'll tell you honestly how long it will be.",
     "near": ["ashton", "stockport", "cheadle", "oldham"]},
    {"slug": "bolton", "name": "Bolton", "group": "West",
     "postcodes": "BL1 to BL7", "lat": 53.5786, "lng": -2.4282, "eta": 35,
     "streets": ["Bradshawgate", "Deansgate", "Knowsley Street", "Newport Street", "Crook Street", "Bradford Street", "Chorley Old Road", "Manchester Road"],
     "lede": "Bolton town centre, Farnworth, Horwich, Westhoughton and Bromley Cross.",
     "intel": "Bolton stretches from a dense town centre to villages on the edge of the West Pennine Moors. BL1, BL2 and BL3 are the quickest to reach. Allow longer for Horwich (BL6) and Bromley Cross (BL7) at busy times.",
     "near": ["bury", "wigan", "salford", "eccles"]},
    {"slug": "wigan", "name": "Wigan", "group": "West",
     "postcodes": "WN1 to WN6", "lat": 53.5450, "lng": -2.6326, "eta": 40,
     "streets": ["Standishgate", "Wallgate", "Market Street", "Mesnes Street", "King Street", "Library Street", "Hallgate", "Dorning Street"],
     "lede": "Wigan, Standish, Pemberton, Hindley and Ashton-in-Makerfield.",
     "intel": "Wigan is the furthest west we go. The town centre, Standish and Pemberton are quickest, and WN5 can take longer. Many of the newer estates have uPVC or composite doors with multipoint locks.",
     "near": ["bolton", "eccles", "salford", "bury"]},
]
BY_SLUG = {a["slug"]: a for a in AREAS}
GROUPS = ["Manchester and Salford", "South", "North and east", "West"]

# ── Services ──────────────────────────────────────────────────────────

SERVICES = [
    {"slug": "house-lockout", "name": "House and flat lockouts", "price": 79,
     "title": "Locked Out of Your House in Manchester? From £79",
     "h1": "Locked out of your house or flat?",
     "summary": "Lost keys, keys left inside, a key that has snapped or won't turn.",
     "lede": "We'll get you back in, without damaging the door wherever that's possible. Ring us for a fixed price and an arrival time.",
     "body": """
<h2>Before you ring</h2>
<p>Try the back door, the patio door and any ground-floor windows. Check whether someone you live with, your landlord or your letting agent has a spare. It sounds obvious, but it could save you £79.</p>
<p>Don't try to force the door. On a uPVC door the locking strip and frame can cost far more to put right than a lockout.</p>
<h2>What to tell us</h2>
<ul>
<li>Your postcode, and the floor if you're in a flat</li>
<li>What the door is made of: uPVC, composite, timber or aluminium</li>
<li>Whether the keys are inside, lost or stolen</li>
<li>Whether anyone is inside, especially a child or someone unwell. If someone is in danger, ring 999 first.</li>
</ul>
<h2>How the door gets opened</h2>
<p>Most doors that have been pulled shut can be opened without drilling. If a door is fully locked, the lock may need to be picked. Drilling is the last option, and you'll be told and given a price before it happens.</p>
<h2>If your keys were lost or stolen</h2>
<p>If the keys could be linked to your address, change the lock as well. Ask about doing it on the same visit. See <a href="/services/lock-change">lock changes</a>.</p>""",
     "faq": [
         ("How much does it cost to get into a locked house?", "House and flat lockouts start from £79. We ask about the door and the lock on the phone, then give you a fixed price before anyone sets off."),
         ("Will I need to prove I live there?", "Expect to be asked for ID or something with your address on it. If it's locked inside, you can show it once the door is open."),
         ("Can I get help at night?", "Yes. You can ring at any time, and standard home lockouts are the same price at night."),
     ]},
    {"slug": "car-lockout", "name": "Car and van lockouts", "price": 89,
     "title": "Keys Locked in Car? Manchester Locksmith From £89",
     "h1": "Keys locked in the car?",
     "summary": "Keys locked inside, lost keys, a snapped key or a dead fob.",
     "lede": "Cars and vans opened across Greater Manchester, at home, at work or in a car park. Fixed price on the phone before anyone sets off.",
     "table": [("Car unlocked", 89), ("Van unlocked", 95), ("Snapped key removed", 70), ("Replacement key", 120)],
     "body": """
<h2>What to tell us</h2>
<ul>
<li>Make, model and year, or just the registration</li>
<li>Where the car is. In a car park, give us the nearest shop or entrance</li>
<li>Where the keys are: on the seat, in the boot, lost or snapped</li>
</ul>
<p>If a child or pet is locked in the car, ring 999 first.</p>
<h2>How the car gets opened</h2>
<p>Locksmiths use air wedges, long-reach tools and lock picks made for cars. They open the door without breaking glass. If a lock has already failed and can't be opened cleanly, you'll be told and given a price before anything else is done.</p>
<h2>Lost or broken keys</h2>
<p>A replacement key can be cut and programmed at the roadside for many cars. It depends on the make, the year and the type of key, so ask when you ring. Have your ID and proof that the car is yours ready.</p>
<h2>Check your breakdown cover first</h2>
<p>Some breakdown and insurance policies include lost or locked-in keys. If yours does and you can wait, it may cost you nothing. If you can't wait, ring us.</p>
<h2>Watch out for very cheap adverts</h2>
<p>With some £15 adverts, the price climbs once someone has arrived. Ask any locksmith for the full price before they set off, and get it in a text message.</p>""",
     "faq": [
         ("Will opening the car damage it?", "It shouldn't. The tools are made for opening cars without marking the paint or breaking glass. If there's any risk of damage, you'll be told before work starts."),
         ("Can you open a keyless car?", "Usually. Most keyless cars still have a hidden key slot in the driver's door, so they can often be opened even if the fob is dead or locked inside."),
         ("My keys are locked in the boot. Can you help?", "Usually, yes. On most cars the cabin is opened first and the boot is released from inside. Some cars deadlock the boot, so tell us the make and model."),
     ]},
    {"slug": "lock-change", "name": "Lock changes and upgrades", "price": 99,
     "title": "Lock Change Manchester: Locks Replaced From £99",
     "h1": "Lock changes and upgrades",
     "summary": "Moving house, lost keys, a tenant leaving, or a better lock.",
     "lede": "New locks fitted for homeowners, tenants and landlords across Greater Manchester, with a fixed price before work starts.",
     "body": """
<h2>When to change your locks</h2>
<ul>
<li>You've just moved in and don't know who has keys</li>
<li>Keys have been lost or stolen</li>
<li>A tenant or lodger has moved out</li>
<li>The key sticks, or only works if you jiggle it</li>
<li>Your insurer has asked for a particular type of lock</li>
</ul>
<h2>You may only need a new cylinder</h2>
<p>On most uPVC and composite doors, the part the key goes into is a separate cylinder. It can be swapped without touching the rest of the lock, and the old keys stop working. That's usually the cheapest way to make a door safe again.</p>
<h2>Anti-snap cylinders</h2>
<p>Basic euro cylinders can be snapped from outside in seconds. If yours sticks out past the handle, it's worth upgrading. Look for a cylinder with three stars under the TS 007 standard, or one marked SS 312 Diamond.</p>
<h2>Timber doors and insurance</h2>
<p>Many insurers ask for a five-lever mortice lock to BS 3621 on timber outside doors. The standard is stamped on the metal plate on the edge of the door. Have your policy to hand when you ring and we'll go through what it asks for.</p>
<h2>Renting?</h2>
<p>Check with your landlord or agent before you change a lock. Your tenancy agreement may say you need permission or have to give them a key.</p>""",
     "faq": [
         ("How much does it cost to change a lock?", "Lock changes start from £99. The price depends on the type of lock and the grade you choose. You'll have a fixed price before any work starts."),
         ("Can one key open all my doors?", "Yes, if the doors take the same type of cylinder. Ask for keyed-alike cylinders when you ring."),
         ("Is the work guaranteed?", "Yes. Parts we supply and workmanship are covered for 12 months."),
     ]},
    {"slug": "upvc-door-repair", "name": "uPVC door repairs", "price": 89,
     "title": "uPVC Door Lock Repair Manchester, From £89",
     "h1": "uPVC door won't lock?",
     "summary": "Stiff handle, dropped door, or a mechanism that has jammed.",
     "lede": "Most uPVC door faults are in the mechanism or the hinges, so you rarely need a whole new door. Repairs start from £89.",
     "body": """
<h2>What's probably wrong</h2>
<h3>You have to lift the handle hard</h3>
<p>The door has probably dropped on its hinges, so the hooks and bolts no longer line up with the frame. It needs adjusting. Keep forcing it and the gearbox can break.</p>
<h3>The handle goes up and down but nothing happens</h3>
<p>The gearbox inside the door has most likely failed. It can often be replaced on its own, without changing the full locking strip.</p>
<h3>The key won't turn</h3>
<p>Try it with the door open. If it turns, the door is out of line with the frame. If it still won't turn, the cylinder or gearbox is probably at fault.</p>
<h3>The handle is floppy</h3>
<p>That's usually a broken spring in the handle, which is a small repair.</p>
<h2>If the door is stuck shut</h2>
<p>Don't lever it. Use another door if you can, and ring us. Tell us what the handle does and whether the key turns.</p>
<h2>If it won't lock tonight</h2>
<p>Ring us and describe what the handle and key are doing. We may be able to talk you through getting it locked until someone can come out.</p>""",
     "faq": [
         ("Do I need a new door?", "Rarely. Mechanisms, handles, hinges and cylinders can all be replaced separately. If the door itself is beyond repair, you'll be told."),
         ("How much does a uPVC door repair cost?", "Repairs start from £89. The price depends on whether the door needs adjusting or needs a new part. You'll be given a fixed price before any work starts."),
         ("Can you get parts for an old door?", "Usually. Even when the original make is no longer sold, there's often a mechanism that fits the same space."),
     ]},
    {"slug": "burglary-repair", "name": "Burglary repairs", "price": None,
     "title": "Burglary Repair and Board-Up Manchester, 24/7",
     "h1": "Been broken into?",
     "summary": "Boarding up, new locks, and frame repairs after a break-in.",
     "lede": "We'll help you make the place secure again, day or night. Ring us and tell us what's been damaged.",
     "body": """
<h2>What to do first</h2>
<ol>
<li>If someone might still be inside, stay out and ring 999.</li>
<li>If they've gone, report it to the police on 101 and ask for a crime reference number.</li>
<li>Take photos of the damage before anything is moved or repaired.</li>
<li>Ring your insurer. Ask whether they need to approve emergency repairs first.</li>
<li>Ring us to get the door or window secured.</li>
</ol>
<h2>What we can do</h2>
<ul>
<li>Board up a broken door or window</li>
<li>Fit new locks, so any stolen keys no longer work</li>
<li>Repair a split frame or a damaged strike plate</li>
</ul>
<h2>Paperwork for your claim</h2>
<p>You'll get an itemised invoice for the work done. Keep it with your photos and your crime reference number.</p>
<h2>Stopping it happening again</h2>
<p>If they got in by snapping the cylinder, replace it with an <a href="/services/lock-change">anti-snap one</a>, and check the back door too. It often has the same lock.</p>""",
     "faq": [
         ("How much does it cost?", "It depends on the damage, so we don't advertise one price. Tell us what's broken and we'll give you a price on the phone. If it turns out to be different on site, you'll get a new price before work starts."),
         ("Can I claim it on my insurance?", "Many home policies cover locks and repairs after a break-in. Check yours, and ask about emergency repairs before work begins."),
         ("Should I wait for the police before fixing the door?", "Ask when you report it. If they want to look for fingerprints, they'll tell you what to leave alone."),
     ]},
    {"slug": "commercial-locksmith", "name": "Shops, offices and landlords", "price": None,
     "title": "Commercial Locksmith Manchester, 24 Hours",
     "h1": "Commercial locksmith in Manchester",
     "summary": "Locked premises, master keys, panic bars and tenancy changeovers.",
     "lede": "For shops, offices, industrial units and landlords across Greater Manchester. Ring for emergencies, or to book work in.",
     "body": """
<h2>Can't open up?</h2>
<p>Tell us the type of door, and whether staff or customers are waiting. Expect to be asked for proof that you're allowed to be there, such as company ID or a call to the keyholder.</p>
<h2>Staff changes and lost keys</h2>
<p>When someone leaves without handing back their keys, the cylinder can be changed so the old keys stop working. If you have several doors, ask about a master key system: each person's key opens only the doors they need, and yours opens them all.</p>
<h2>Fire exits</h2>
<p>Doors on an escape route have to open easily from inside without a key. We can repair or replace panic bars and push pads. Your fire risk assessment should say what each door needs.</p>
<h2>Landlords and letting agents</h2>
<p>We handle lock changes between tenancies and repairs reported by tenants. We can arrange access with the tenant and send the invoice to you or your agent.</p>""",
     "faq": [
         ("How much do you charge businesses?", "It depends on the doors and the work. You'll have a fixed price before work starts. Specialist commercial jobs outside normal hours can cost more, and we'll tell you if that applies."),
         ("Can you invoice us?", "Yes, with a VAT receipt if you need one."),
         ("Can you work outside opening hours?", "Yes. Tell us when suits you and we'll book it in."),
     ]},
]

HOME_FAQ = [
    ("How much will it cost?", "Home lockouts start from £79, car lockouts from £89 and lock changes from £99. You'll get a fixed price on the phone before anyone sets off, and there's no call-out fee on top."),
    ("How quickly can someone get to me?", "Usually 30 to 60 minutes. The city centre and south Manchester are often quicker, while Wigan, Bolton and Rochdale can take 45 to 75 minutes. We'll give you a time when you ring."),
    ("Are you open all night?", "Yes, 24 hours a day, every day of the year. Standard home and car lockouts cost the same at night. Specialist commercial jobs outside normal hours can cost more."),
    ("Will you damage my door?", "Not if it can be avoided. Most locks can be picked or bypassed. If one has to be drilled, you'll be told and given a price first."),
    ("Who will turn up?", "A DBS-checked, insured locksmith from our network, carrying photo ID. Ask to see it before you let them in."),
    ("How do I pay?", "By card, cash or bank transfer once the job is done. You don't pay anything up front, and you can have a VAT receipt."),
    ("Can you help with an insurance claim?", "Yes. You'll get an itemised invoice suitable for most home insurance claims. If your insurer has to approve the work first, tell us when you ring."),
]

REVIEWS = [
    ("Locked out at 11pm after a long shift. James was here in 35 minutes, picked the lock without breaking anything, fair price. Honestly a lifesaver.", "Sarah M., Didsbury"),
    ("Keys locked in the van on a job site. Called LockDirect, the guy turned up 40 mins later, sorted it in 5. Saved my entire day.", "David T., Stockport"),
    ("Burglary on a Sunday morning. They had someone on-site in under an hour, boarded the door, fitted new locks. Calm, professional, fair price.", "Priya R., Manchester"),
    ("UPVC door stopped locking. Two other firms said I needed a whole new door. LockDirect fixed the gearbox in 30 mins for under a hundred quid.", "Andrew H., Oldham"),
    ("Lost the only key to our shop on a Saturday morning. They rekeyed the cylinder rather than replacing it. Saved us a fortune and we were trading by lunchtime.", "Fatima E., Cheetham Hill"),
    ("Couldn't get the front door to lock at midnight, three kids inside. They were here in 28 minutes, calm, friendly, fixed it on the spot.", "James K., Sale"),
]

# ── Shared parts ──────────────────────────────────────────────────────

WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.6 6.32A7.85 7.85 0 0 0 12.05 4a7.95 7.95 0 0 0-6.9 11.93L4 20l4.15-1.09a7.94 7.94 0 0 0 3.9 1h.01a7.95 7.95 0 0 0 7.95-7.94 7.9 7.9 0 0 0-2.41-5.65zM12.05 18.6a6.6 6.6 0 0 1-3.36-.92l-.24-.14-2.5.66.67-2.44-.16-.25a6.6 6.6 0 0 1 10.27-8.18 6.55 6.55 0 0 1 1.93 4.68 6.61 6.61 0 0 1-6.61 6.59zm3.62-4.94c-.2-.1-1.18-.58-1.36-.65-.18-.07-.31-.1-.45.1-.13.2-.51.65-.63.78-.12.13-.23.15-.43.05-.2-.1-.84-.31-1.6-.99a6 6 0 0 1-1.1-1.37c-.12-.2-.01-.31.09-.41.09-.09.2-.23.3-.35.1-.12.13-.2.2-.33.07-.13.03-.25-.02-.35-.05-.1-.45-1.09-.62-1.49-.16-.39-.33-.34-.45-.34l-.39-.01a.74.74 0 0 0-.54.25c-.18.2-.7.69-.7 1.67 0 .99.72 1.94.82 2.07.1.13 1.42 2.17 3.45 3.04 1.21.52 1.68.57 2.29.48.37-.06 1.18-.48 1.34-.95.17-.46.17-.86.12-.95-.05-.08-.18-.13-.38-.23z"/></svg>'

# The cut edge of a key, along the bottom of the red panel.
KEY_EDGE = '<svg class="hero__key" viewBox="0 0 1440 36" preserveAspectRatio="none" aria-hidden="true"><path fill="#fff" d="M0 36V30H150L176 8H214L238 24H300L332 3H372L392 16H452L480 33H540L566 12H612L634 26H704L738 5H782L800 18H868L894 32H946L976 9H1018L1042 25H1112L1140 2H1186L1206 15H1270L1300 30H1440V36Z"/></svg>'


def short(a):
    return a.get("short", a["name"])


def wa_link(text):
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


def area_links(areas):
    links = [f'<a href="/areas/{a["slug"]}">{a["name"]}</a>' for a in areas]
    return ", ".join(links[:-1]) + " and " + links[-1]


def ld(obj):
    body = json.dumps({"@context": "https://schema.org", **obj}, ensure_ascii=False, indent=1)
    return f'<script type="application/ld+json">\n{body}\n</script>'


def faq_ld(items):
    return ld({"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]})


def crumbs_ld(items):
    return ld({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items, 1)]})


ADDRESS = {"@type": "PostalAddress", "addressLocality": "Manchester", "addressRegion": "Greater Manchester", "addressCountry": "GB"}


def from_price(p):
    return {"@type": "PriceSpecification", "priceCurrency": "GBP", "minPrice": p}


def service_ld(name, desc, path, area, price):
    out = {"@type": "Service", "name": name, "serviceType": name, "description": desc, "url": SITE + path,
           "provider": {"@type": "Locksmith", "@id": f"{SITE}/#business", "name": "LockDirect", "url": f"{SITE}/",
                        "telephone": PHONE_E164, "image": f"{SITE}/assets/share.png", "address": ADDRESS},
           "areaServed": area}
    if price:
        out["offers"] = {"@type": "Offer", "priceCurrency": "GBP", "priceSpecification": from_price(price)}
    return ld(out)


def hero(h1, lede, wa_text, rows=PRICES, crumbs="", heading="Prices"):
    prices = "".join(f'<tr><th scope="row">{n}</th><td>from <b>£{p}</b></td></tr>' for n, p in rows)
    return f"""<section class="hero">
  <div class="wrap hero__in">
    <div>
      {crumbs}<h1>{h1}</h1>
      <p class="hero__say">{lede}</p>
      <a class="hero__tel" href="{PHONE_LINK}" data-where="hero"><small>Ring us, day or night</small><span>{PHONE}</span></a>
      <div class="hero__btns">
        <a class="btn btn--wa" href="{wa_link(wa_text)}" target="_blank" rel="noopener" data-where="hero">{WA_ICON}WhatsApp us</a>
        <a class="btn btn--line" href="#call-back">Ask for a call back</a>
      </div>
    </div>
    <div class="board">
      <h2>{heading}</h2>
      <table>{prices}</table>
      <p>You'll get a fixed price on the phone. There's no call-out fee, and you pay when the job is done.</p>
    </div>
  </div>
  {KEY_EDGE}
</section>"""


def crumbs_html(items):
    links = " / ".join(f'<a href="{p}">{n}</a>' for n, p in items[:-1])
    return f'<nav class="crumbs" aria-label="You are here">{links} / {items[-1][0]}</nav>\n      '


FACTS = """<div class="wrap">
  <dl class="facts">
    <div><dt>DBS checked and insured</dt><dd>Every locksmith carries photo ID. Ask to see it.</dd></div>
    <div><dt>Usually 30 to 60 minutes</dt><dd>We'll tell you how long when you ring.</dd></div>
    <div><dt>Pay when it's done</dt><dd>Card, cash or bank transfer.</dd></div>
    <div><dt>12-month guarantee</dt><dd>On parts and workmanship.</dd></div>
  </dl>
</div>"""


def jobs_list(skip=None):
    rows = []
    for s in SERVICES:
        if s["slug"] == skip:
            continue
        price = f"from £{s['price']}" if s["price"] else "Ring for a price"
        rows.append(f'<li><a href="/services/{s["slug"]}"><h3>{s["name"]}</h3><span>{s["summary"]}</span><span class="jobs__price">{price}</span></a></li>')
    return '<ul class="jobs">\n' + "\n".join(rows) + "\n</ul>"


def faq_html(items):
    return '<div class="faq">\n' + "\n".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "\n</div>"


FORM = f"""<form class="form" id="callback" novalidate>
  <h2 id="call-back">Ask for a call back</h2>
  <p>If you're locked out now, <a href="{PHONE_LINK}" data-where="form">ringing</a> is quicker.</p>
  <label for="f-problem">What's happened?</label>
  <select id="f-problem" name="problem">
    <option>Locked out of home</option>
    <option>Locked out of a car or van</option>
    <option>Lost or stolen keys</option>
    <option>Lock or door won't work</option>
    <option>Change or upgrade a lock</option>
    <option>After a break-in</option>
    <option>Shop, office or landlord job</option>
    <option>Something else</option>
  </select>
  <div class="form__two">
    <div><label for="f-postcode">Postcode</label><input id="f-postcode" name="postcode" autocomplete="postal-code" autocapitalize="characters" required></div>
    <div><label for="f-phone">Phone number</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>
  </div>
  <label for="f-name">Name <span>(optional)</span></label>
  <input id="f-name" name="name" autocomplete="name">
  <div class="form__trap" aria-hidden="true"><label>Leave this empty <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>
  <div class="h-captcha" data-captcha="true"></div>
  <button class="btn btn--red" type="submit">Ask for a call back</button>
  <p class="form__msg" id="callbackMsg" role="status" aria-live="polite"></p>
</form>"""

STEPS = """<div>
  <h2>What happens when you ring</h2>
  <ol class="steps">
    <li><h3>You tell us what's wrong</h3><p>We'll ask for your postcode, the type of door or car, and what happened. If you can fix it yourself, we'll say so.</p></li>
    <li><h3>We give you a price and a time</h3><p>If you're happy with both, the nearest available locksmith sets off.</p></li>
    <li><h3>The job gets done</h3><p>If anything is different from what you described, you'll get a new price before work starts, and you're free to say no.</p></li>
    <li><h3>You pay</h3><p>By card, cash or bank transfer, once the work is finished.</p></li>
  </ol>
</div>"""

HEAD_SCRIPTS = f"""<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  (function () {{
    var yes = false;
    try {{ yes = localStorage.getItem('ld-cookies') === 'yes'; }} catch (e) {{}}
    var s = yes ? 'granted' : 'denied';
    gtag('consent', 'default', {{ad_storage: s, ad_user_data: s, ad_personalization: s, analytics_storage: s}});
  }})();
  gtag('js', new Date());
  gtag('config', '{GA_ID}');
  window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script defer src="/_vercel/insights/script.js"></script>"""


def page(path, title, desc, main, schema=(), wa_text="Hi LockDirect, I need a locksmith", index=True, form=True):
    t, d = escape(f"{title} | LockDirect"), escape(desc)
    areas = "".join(f'<li><a href="/areas/{a["slug"]}">{short(a)}</a></li>' for a in AREAS)
    services = "".join(f'<li><a href="/services/{s["slug"]}">{s["name"]}</a></li>' for s in SERVICES)
    robots = "index,follow,max-image-preview:large" if index else "noindex,follow"
    captcha = '\n<script src="https://web3forms.com/client/script.js" async defer></script>' if form else ""
    call_back = "#call-back" if form else "/#call-back"
    email = f'\n        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>' if EMAIL else ""
    schema_html = "\n".join(schema)
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#d3111a">
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48 96x96">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:site_name" content="LockDirect">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{schema_html}
{HEAD_SCRIPTS}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="head">
  <div class="wrap head__in">
    <a class="head__logo" href="/"><img src="/assets/logo.png" alt="LockDirect home" width="395" height="112"></a>
    <nav class="head__nav" aria-label="Main">
      <a href="/#services">Services</a>
      <a href="/#areas">Areas</a>
      <a href="/#questions">Questions</a>
      <a href="{call_back}">Call back</a>
    </nav>
    <a class="head__tel" href="{PHONE_LINK}" data-where="header">{PHONE}</a>
  </div>
</header>
<main id="main">
{main}
</main>
<footer class="foot">
  <div class="wrap">
    <div class="foot__call">
      <h2>Need a locksmith now?</h2>
      <a class="foot__tel" href="{PHONE_LINK}" data-where="footer">{PHONE}</a>
      <a class="btn btn--wa" href="{wa_link(wa_text)}" target="_blank" rel="noopener" data-where="footer">{WA_ICON}WhatsApp us</a>
    </div>
    <div class="foot__cols">
      <div>
        <a href="/"><img src="/assets/logo-white.png" alt="LockDirect home" width="395" height="112" loading="lazy"></a>
        <p>Emergency locksmiths across Greater Manchester, 24 hours a day. We send vetted, independent locksmiths from our network.</p>{email}
      </div>
      <div><h3>Services</h3><ul>{services}</ul></div>
      <div><h3>Areas</h3><ul class="foot__areas">{areas}</ul></div>
      <div><h3>Information</h3><ul><li><a href="/#questions">Questions</a></li><li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li><li><a href="/cookies">Cookies</a></li></ul></div>
    </div>
    <p class="foot__legal">© {TODAY.year} LockDirect Dispatch Ltd</p>
  </div>
</footer>
<div class="bar">
  <a class="btn btn--red" href="{PHONE_LINK}" data-where="bar">Ring us now</a>
  <a class="btn btn--wa" href="{wa_link(wa_text)}" target="_blank" rel="noopener" data-where="bar">{WA_ICON}WhatsApp</a>
</div>
<div class="ask" id="cookieAsk" role="region" aria-label="Cookies" hidden>
  Can we use cookies to see which pages and adverts bring people here? <a href="/cookies">More about cookies</a>
  <div><button type="button" data-cookies="no">No</button><button type="button" data-cookies="yes">Yes</button></div>
</div>
<script src="/assets/site.js" defer></script>{captcha}
</body>
</html>
"""


def write(rel, html):
    out = ROOT / rel
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", rel)


GM = [{"@type": "City", "name": a["name"]} for a in AREAS]
sitemap = [("/", "1.0")]

# ── Homepage ──────────────────────────────────────────────────────────

area_cols = "\n".join(
    f"<div><h3>{g}</h3>" + "".join(
        f'<a href="/areas/{a["slug"]}">{a["name"]} <span>{a["postcodes"]}</span></a>' for a in AREAS if a["group"] == g) + "</div>"
    for g in GROUPS)
quotes = "\n".join(f"<figure><blockquote><p>“{q}”</p></blockquote><figcaption>{who}</figcaption></figure>" for q, who in REVIEWS)

business = ld({
    "@type": "Locksmith", "@id": f"{SITE}/#business", "name": "LockDirect", "legalName": "LockDirect Dispatch Ltd",
    "url": f"{SITE}/", "logo": f"{SITE}/assets/lockdirect-logo.png", "image": f"{SITE}/assets/share.png",
    "description": "24-hour emergency locksmiths across Greater Manchester for homes, cars and businesses.",
    **({"email": EMAIL} if EMAIL else {}),
    "telephone": PHONE_E164, "priceRange": "From £79", "address": ADDRESS,
    "geo": {"@type": "GeoCoordinates", "latitude": 53.4808, "longitude": -2.2426},
    "areaServed": GM,
    "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "opens": "00:00", "closes": "23:59",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]},
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Locksmith services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{SITE}/services/{s['slug']}"},
         **({"priceSpecification": from_price(s["price"])} if s["price"] else {})}
        for s in SERVICES]},
})
website = ld({"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "LockDirect",
              "alternateName": ["Lock Direct", "lockdirect.co.uk"], "publisher": {"@id": f"{SITE}/#business"}, "inLanguage": "en-GB"})

HOME_WA = "Hi LockDirect, I'm locked out"
home = f"""{hero("Emergency locksmith in Manchester",
      "Locked out of your house, car or shop? Ring us and we'll give you a price and an arrival time before anyone sets off.",
      HOME_WA)}
{FACTS}
<section class="band" id="services">
  <div class="wrap">
    <h2>What we do</h2>
    {jobs_list()}
  </div>
</section>
<section class="band band--grey">
  <div class="wrap split">
    {STEPS}
    {FORM}
  </div>
</section>
<section class="band" id="areas">
  <div class="wrap">
    <h2>Where we cover</h2>
    <p class="band__intro">All of Greater Manchester. If your town isn't listed, ring us and ask.</p>
    <div class="areas">
{area_cols}
    </div>
  </div>
</section>
<section class="band band--grey" id="reviews">
  <div class="wrap">
    <h2>What customers say</h2>
    <div class="quotes">
{quotes}
    </div>
  </div>
</section>
<section class="band" id="questions">
  <div class="wrap split split--faq">
    <h2>Questions people ask</h2>
    {faq_html(HOME_FAQ)}
  </div>
</section>"""

write("index.html", page("/", "Emergency Locksmith Manchester, 24/7 From £79",
    f"Locked out in Manchester? 24-hour locksmiths for homes, cars and shops, usually with you in 30 to 60 minutes. From £79, no call-out fee. Ring {PHONE}.",
    home, [business, website, faq_ld(HOME_FAQ)], HOME_WA))

# ── Service pages ─────────────────────────────────────────────────────

for s in SERVICES:
    path = f"/services/{s['slug']}"
    wa = f"Hi LockDirect, I need help. {s['name']}."
    trail = crumbs_html([("Home", "/"), ("Services", "/#services"), (s["name"], path)])
    main = f"""{hero(s["h1"], s["lede"], wa, s.get("table", PRICES), trail)}
{FACTS}
<section class="band">
  <div class="wrap split">
    <div class="prose">{s["body"]}</div>
    {FORM}
  </div>
</section>
<section class="band band--grey">
  <div class="wrap split split--faq">
    <h2>Questions people ask</h2>
    {faq_html(s["faq"])}
  </div>
</section>
<section class="band">
  <div class="wrap">
    <h2>Other jobs we do</h2>
    {jobs_list(s["slug"])}
    <p class="band__intro">We cover {area_links(AREAS)}.</p>
  </div>
</section>"""
    price = f"From £{s['price']}, no call-out fee." if s["price"] else "Fixed price before work starts."
    desc = f"{s['summary']} {price} 24-hour locksmiths in Greater Manchester. Ring {PHONE}."
    write(f"services/{s['slug']}.html", page(path, s["title"], desc, main,
        [service_ld(s["name"], s["summary"], path, GM, s["price"]), crumbs_ld([("Home", "/"), (s["name"], path)]), faq_ld(s["faq"])], wa))
    sitemap.append((path, "0.9"))

# ── Area pages ────────────────────────────────────────────────────────

for a in AREAS:
    n, path = a["name"], f"/areas/{a['slug']}"
    wa = f"Hi LockDirect, I need a locksmith in {n}"
    trail = crumbs_html([("Home", "/"), ("Areas", "/#areas"), (n, path)])
    faq = [
        (f"How long will it take to reach me in {n}?", f"Allow around {a['eta']} minutes for most of {n}. It depends on traffic, the time of day and who's free, so we'll give you a proper estimate when you ring."),
        (f"How much does a locksmith cost in {n}?", f"Home lockouts in {n} start from £79, car lockouts from £89 and lock changes from £99. You'll get a fixed price on the phone, with no call-out fee."),
        (f"Which {n} postcodes do you cover?", f"{a['postcodes']}. If you're just outside, ring us anyway."),
    ]
    w, h = 0.032, 0.020
    bbox = f"{a['lng'] - w:.4f}%2C{a['lat'] - h:.4f}%2C{a['lng'] + w:.4f}%2C{a['lat'] + h:.4f}"
    main = f"""{hero(f"Locksmith in {n}", f"{a['lede']} Ring us any time for a price and an arrival time.", wa, PRICES, trail, f"Prices in {short(a)}")}
{FACTS}
<section class="band">
  <div class="wrap split">
    <div class="prose">
      <h2>Getting to you in {n}</h2>
      <p>Allow around <strong>{a['eta']} minutes</strong> for most of {n}. We cover {a['postcodes']}.</p>
      <p>{a['intel']}</p>
      <p>Streets we cover include {", ".join(a["streets"][:-1])} and {a["streets"][-1]}.</p>
      <p>We also cover nearby {area_links([BY_SLUG[x] for x in a["near"]])}.</p>
    </div>
    <iframe class="map" loading="lazy" title="Map of {n}" src="https://www.openstreetmap.org/export/embed.html?bbox={bbox}&amp;layer=mapnik"></iframe>
  </div>
</section>
<section class="band band--grey">
  <div class="wrap split">
    {STEPS}
    {FORM}
  </div>
</section>
<section class="band">
  <div class="wrap">
    <h2>What we do in {n}</h2>
    {jobs_list()}
  </div>
</section>
<section class="band band--grey">
  <div class="wrap split split--faq">
    <h2>Questions from {n}</h2>
    {faq_html(faq)}
  </div>
</section>"""
    desc = f"Locked out in {n}? 24-hour locksmiths covering {a['postcodes']}. From £79, no call-out fee, fixed price on the phone. Ring {PHONE}."
    write(f"areas/{a['slug']}.html", page(path, f"Locksmith {n}, 24/7 From £79", desc, main,
        [service_ld(f"Emergency locksmith in {n}", desc, path, {"@type": "City", "name": n}, 79),
         crumbs_ld([("Home", "/"), (n, path)]), faq_ld(faq)], wa))
    sitemap.append((path, "0.8"))

# ── Legal pages ───────────────────────────────────────────────────────

LEGAL = [
    ("privacy", "Privacy Policy", "24 December 2026", "How LockDirect Dispatch Ltd handles your personal data when you ask for a locksmith."),
    ("terms", "Terms of Service", "21 May 2026", "The terms on which LockDirect Dispatch Ltd arranges locksmiths across Greater Manchester."),
    ("cookies", "Cookie Policy", "24 December 2026", "The cookies and outside services used on the LockDirect website."),
]
email_line = f'Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>' if EMAIL else ""
for slug, name, updated, desc in LEGAL:
    text = (ROOT / "_content" / f"{slug}.html").read_text(encoding="utf-8")
    text = text.replace("{{PHONE}}", PHONE).replace("{{PHONE_LINK}}", PHONE_LINK).replace("{{EMAIL_LINE}}", email_line)
    main = f"""<div class="wrap legal"><h1>{name}</h1><p class="legal__date">Last updated {updated}</p><div class="prose">
{text}</div></div>"""
    write(f"{slug}.html", page(f"/{slug}", name, desc, main, index=False, form=False))

# ── Sitemap ───────────────────────────────────────────────────────────

xml = "\n".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{TODAY.isoformat()}</lastmod><priority>{pr}</priority></url>" for p, pr in sitemap)
(ROOT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{xml}\n</urlset>\n', encoding="utf-8")
print(f"wrote sitemap.xml ({len(sitemap)} pages)")
