"""Page content for HokkaidoVisitorGuide.com.

Each page: path, title, h1, kicker, description, lead, facts, body (HTML), faq [(q, a)],
sources [(name, url)], related [paths], checked (ISO date facts were last checked).

House rules: British/Canadian spelling. Every price, date and rule comes from a source listed
on the page, checked on the date shown; where a 2026-27 figure is not published yet, say so.
Affiliate links use {AFF}. GetYourGuide cmp=hokkaidovisitorguide, Viator campaign=hokkaidovisitorguide.
Travelpayouts links still to generate are marked <!-- AFFILIATE: hvg-<page>-<brand> --> next to a plain official link.
No hotel affiliate links until a hotel programme approves the site.
"""

AFF = 'rel="sponsored nofollow noopener" target="_blank"'
CHECKED = "2026-11-29"

from insurance import insurance_table

from urllib.parse import quote as _q

# Travelpayouts full links (project Hokkaidovisitorguide, trs 608666); tracking.py sets sub_id hvg-<page>-<brand>.
_TPF = {"qeeq": (172, 4845), "economybookings": (10, 2018), "saily": (629, 8979), "yesim": (224, 5998)}


def _tpf(brand, url, label):
    c, p = _TPF[brand]
    return (f'<a href="https://tp.media/r?campaign_id={c}&marker=796656&p={p}&trs=608666'
            f'&u={_q(url, safe="")}" rel="sponsored nofollow noopener" target="_blank">{label}</a>')



def gyg(q, label):
    from urllib.parse import quote
    return (f'<a href="https://www.getyourguide.com/s/?q={quote(q)}&partner_id=FSCTQJQ&utm_medium=online_publisher'
            f'&cmp=hokkaidovisitorguide" {AFF}>{label}</a>')


def viator(q, label):
    from urllib.parse import quote
    return (f'<a href="https://www.viator.com/searchResults/all?text={quote(q)}&pid=P00334768&mcid=42383&medium=link'
            f'&campaign=hokkaidovisitorguide" {AFF}>{label}</a>')


def tours(q, what):
    return f'<p class="book">{gyg(q, what + " on GetYourGuide")} &middot; {viator(q, "on Viator")}</p>'


SRC_NISEKO = ("Niseko United: 2026-27 season pass", "https://www.niseko.ne.jp/en/all-mountain-season-pass")
SRC_NISEKO_HOME = ("Niseko United (official)", "https://www.niseko.ne.jp/en/")
SRC_JRH_PASS = ("JR Hokkaido: Hokkaido Rail Pass", "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/")
SRC_JRH_AIRPORT = ("JR Hokkaido: New Chitose Airport, Sapporo and Otaru", "https://www.jrhokkaido.co.jp/global/english/travel/airport.html")
SRC_SNOWFEST = ("Sapporo Travel: event list", "https://www.sapporo.travel/en/event/event-list/")
SRC_RUSUTSU = ("Rusutsu Resort: winter lift tickets", "https://rusutsu.com/en/winter-lift-tickets/")
SRC_FURANO = ("Furano Ski Resort (Prince Hotels)", "https://www.princehotels.com/en/ski/furano/")
SRC_KIRORO = ("Kiroro Resort (official)", "https://www.kiroro.co.jp/")
SRC_TOMAMU = ("Hoshino Resorts Tomamu: lift tickets", "https://www.snowtomamu.jp/winter/en/ski/ticket/")
SRC_TEINE = ("Sapporo Teine (official)", "https://sapporo-teine.com/snow/lang/en")
SRC_KOKUSAI = ("Sapporo Kokusai Ski Resort (official)", "https://www.sapporo-kokusai.jp/en/")
SRC_CHUO = ("Hokkaido Chuo Bus: Chitose and Sapporo to Niseko", "https://teikan.chuo-bus.co.jp/en/course/7768")
SRC_LAVENDER = ("Furano Tourism Association: lavender bloom", "https://furanotourism.com/en/bigkey/flower/lavender_kaika.php")
SRC_TOMITA = ("Farm Tomita (official)", "https://farm-tomita.co.jp/en/")
SRC_AURORA = ("Abashiri icebreaker Aurora (official)", "https://www.ms-aurora.com/abashiri/en/")

PAGES = [
# ------------------------------------------------------------------ PLAN
{
"path": "/plan/best-time-to-visit/",
"title": "Best Time to Visit Hokkaido: Month by Month for Skiing, Snow Festival and Lavender",
"h1": "The best time to visit Hokkaido",
"kicker": "Plan your trip",
"description": "When to go to Hokkaido: January and February for powder and the Snow Festival, July for Furano's lavender, and late September to October for autumn colour.",
"lead": "For skiing, go from late December to February, when the snow is deepest and lightest. For the Sapporo Snow Festival, go in early February (4 to 11 February 2027). For Furano's lavender, go in mid to late July. Late September and October bring autumn colour and fewer crowds.",
"checked": CHECKED,
"facts": [
    ("Ski season", "Late Nov to early May (2026-27: Niseko 28 Nov to 5 May)"),
    ("Best powder", "Late December to February"),
    ("Snow Festival", "4 to 11 February 2027, Sapporo"),
    ("Lavender peak", "Mid July to early August"),
],
"body": """
<h2 id="winter">Winter (December to March): powder and festivals</h2>
<p>Hokkaido's resorts open from late November. Niseko United's four areas are scheduled to open on 28 November 2026, with Grand Hirafu and Annupuri running to 5 May 2027. Early season depends on snow, so most skiers aim for late December to February, when storms off the Sea of Japan arrive almost daily. See the <a href="/ski/ski-season-dates/">2026-27 season dates</a> for every resort.</p>
<p>February brings the <a href="/things-to-do/sapporo-snow-festival/">Sapporo Snow Festival</a> and Otaru's Snow Light Path, and from late January the <a href="/things-to-do/drift-ice/">drift ice</a> reaches the Sea of Okhotsk coast. It is also the busiest and most expensive time to book, especially Chinese New Year and the Japanese New Year week.</p>
<h2 id="spring">Spring (April to June)</h2>
<p>Spring skiing continues at the bigger resorts into early May. Cherry blossom reaches Hokkaido in late April to mid May, weeks after Tokyo. June is green, quiet and a good time for road trips.</p>
<h2 id="summer">Summer (July and August): flowers and cool weather</h2>
<p>Hokkaido stays cooler than the rest of Japan in summer, which is why domestic visitors flock here. Furano's lavender peaks from mid July into early August; see <a href="/things-to-do/furano-lavender/">the lavender guide</a>. Book cars and rooms early for July and August.</p>
<h2 id="autumn">Autumn (September to November)</h2>
<p>Autumn colour starts in the Daisetsuzan mountains in mid September and works down to Sapporo by late October. November is the quietest month: the colour is over and the ski season has not started.</p>
<p>Looking for beach weather instead? Okinawa, at the far south of Japan, is warm when Hokkaido is snowy: see <a href="https://okinawaislandguide.com/plan/best-time-to-visit/" rel="noopener" target="_blank">the best time to visit Okinawa</a>.</p>
<p>For temperatures and snowfall, see <a href="/plan/weather/">Hokkaido weather by month</a>; for a first winter trip, try <a href="/plan/hokkaido-winter-itinerary/">our 7-day itinerary</a>.</p>
""",
"faq": [
    ("What is the best month to ski in Hokkaido?", "January and February have the most reliable powder. Late December is good too, but the New Year week is the most expensive."),
    ("When is the Sapporo Snow Festival in 2027?", "4 to 11 February 2027, at Odori Park, Susukino and Tsudome."),
    ("When is lavender season in Furano?", "Early varieties bloom from late June; the main peak is mid July to early August."),
],
"sources": [SRC_NISEKO_HOME, SRC_SNOWFEST, SRC_LAVENDER],
"related": ["/ski/ski-season-dates/", "/things-to-do/sapporo-snow-festival/", "/things-to-do/furano-lavender/"],
},
{
"path": "/plan/getting-there/",
"title": "How to Get to Hokkaido: Flights to New Chitose and the Train from Tokyo",
"h1": "How to get to Hokkaido",
"kicker": "Plan your trip",
"description": "Getting to Hokkaido: fly into New Chitose Airport near Sapporo (about 90 minutes from Tokyo), or take the Shinkansen to Hakodate and a limited express on to Sapporo.",
"lead": "Most visitors fly into New Chitose Airport (CTS), about 40 minutes by train from Sapporo. From Tokyo the flight takes about an hour and a half. You can also take the Hokkaido Shinkansen to Shin-Hakodate-Hokuto, but Sapporo is still a limited-express ride beyond that, so the full train trip takes nearly eight hours.",
"checked": CHECKED,
"facts": [
    ("Main airport", "New Chitose (CTS), near Sapporo"),
    ("Tokyo flight", "About 1 h 30 min"),
    ("Train Tokyo to Sapporo", "About 7 h 45 min, via Shin-Hakodate-Hokuto"),
    ("Airport to Sapporo", "Rapid Airport train, fastest 33 min"),
],
"body": """
<h2 id="fly">Flying in</h2>
<p>New Chitose Airport has direct international flights from across East and Southeast Asia, and very frequent domestic flights from Tokyo (Haneda and Narita), Osaka and other cities. Travellers from North America, Europe and Australia usually connect through Tokyo or another Asian hub. <a href="/destinations/hakodate/">Hakodate</a>, Asahikawa, Kushiro and Memanbetsu (for Abashiri) also have airports with domestic flights.</p>
<p class="book"><!-- TP hvg-getting-there-aviasales --><a href="https://aviasales.tpx.lu/vPBiwPBH" {AFF}>Search flights to Sapporo (New Chitose) on Aviasales</a></p>
<p>Japan's national health insurance doesn't cover visitors, so buy travel medical insurance before you fly, especially for a ski trip; check that skiing and snowboarding are included. Our <a href="/plan/travel-insurance/">Hokkaido travel insurance guide</a> compares the options. <a href="https://genki.world/products/traveler?with=panamaexpatlife" {AFF}>Genki Traveler</a> is travel health insurance sold monthly for people up to 69.</p>
<p>Winter storms regularly delay and cancel flights in and out of New Chitose. If you fly several times a year, an annual <a href="https://airhelp.tpx.lu/55XVXs4l" {AFF}>AirHelp+ or TravelPass membership</a> pays set amounts for covered disruptions and lowers or removes AirHelp's fee when you claim airline compensation. It isn't a replacement for travel insurance.</p>
<h2 id="train">By train from Tokyo</h2>
<p>The Hokkaido Shinkansen runs from Tokyo through the undersea Seikan Tunnel to Shin-Hakodate-Hokuto, outside Hakodate. The extension to Sapporo has been delayed well beyond its original 2030 target, so for now you change to a limited express for the last stretch. It is a scenic trip but a long one: about 7 hours 45 minutes to Sapporo. The Japan Rail Pass covers it; the <a href="/plan/getting-around/">Hokkaido Rail Pass</a> does not cover the Shinkansen.</p>
<h2 id="okinawa">Combining Hokkaido and Okinawa</h2>
<p>Peach runs a direct flight between New Chitose and Naha, about three and a half to four hours, so you can pair snow or summer flowers in Hokkaido with beaches in Okinawa without going back through Tokyo. See <a href="https://okinawaislandguide.com/plan/getting-there/" rel="noopener" target="_blank">getting to Okinawa</a> on our sister site, Okinawa Island Guide.</p>
<h2 id="airport">From New Chitose to Sapporo and the ski resorts</h2>
<p>JR's Rapid Airport trains run to Sapporo several times an hour, the fastest taking 33 minutes, and some continue to Otaru. For Niseko and the other resorts, see <a href="/ski/new-chitose-to-niseko/">New Chitose to Niseko</a>.</p>
""",
"faq": [
    ("Which airport is closest to Niseko?", "New Chitose (CTS). The resort buses take about 3 hours to 3 hours 30 minutes to Hirafu."),
    ("Does the Shinkansen go to Sapporo?", "Not yet. It ends at Shin-Hakodate-Hokuto; the Sapporo extension has been delayed."),
],
"sources": [("FlightConnections: Sapporo to Okinawa flights", "https://www.flightconnections.com/flights-from-cts-to-oka"), SRC_JRH_AIRPORT, ("New Chitose Airport", "https://www.new-chitose-airport.jp/en/")],
"related": ["/plan/getting-around/", "/ski/new-chitose-to-niseko/", "/destinations/sapporo/", "/plan/tokyo-to-sapporo/", "/plan/new-chitose-airport/"],
},
{
"path": "/plan/getting-around/",
"title": "Getting Around Hokkaido: Hokkaido Rail Pass Prices, Trains, Buses and Driving",
"h1": "Getting around Hokkaido",
"kicker": "Plan your trip",
"description": "How to get around Hokkaido: Hokkaido Rail Pass prices for 2026, the airport train, ski buses, and whether to drive in winter.",
"lead": "Trains link Sapporo, Otaru, Hakodate, Asahikawa, Furano and the east, and the Hokkaido Rail Pass gives foreign visitors unlimited JR travel for 5, 7 or 10 consecutive days from &yen;22,000. Ski resorts are mostly reached by bus or transfer. A car is the best way to see the countryside in summer; in winter, drive only if you are confident on snow and ice.",
"checked": CHECKED,
"facts": [
    ("Rail Pass 5 days", "&yen;22,000 bought in advance (&yen;23,000 at a station)"),
    ("Rail Pass 7 days", "&yen;28,000 (&yen;29,000)"),
    ("Rail Pass 10 days", "&yen;37,000 (&yen;38,000)"),
    ("Not covered", "Hokkaido Shinkansen"),
],
"body": """
<h2 id="rail-pass">The Hokkaido Rail Pass</h2>
<p>The pass covers JR Hokkaido trains (but not the Hokkaido Shinkansen) for consecutive days. Children aged 6 to 11 pay half. It is sold to non-Japanese passport holders visiting as temporary visitors, and you show your passport when you collect it.</p>
<div class="table-wrap"><table><thead><tr><th>Pass</th><th>Adult, in advance</th><th>Adult, at a station</th></tr></thead><tbody>
<tr><td>5 consecutive days</td><td>&yen;22,000</td><td>&yen;23,000</td></tr>
<tr><td>7 consecutive days</td><td>&yen;28,000</td><td>&yen;29,000</td></tr>
<tr><td>10 consecutive days</td><td>&yen;37,000</td><td>&yen;38,000</td></tr></tbody></table></div>
<p>It pays off on long trips, such as Sapporo to Hakodate and back, or a loop through Asahikawa, Furano and the east. For a stay based in Sapporo with a day trip to Otaru, single tickets are cheaper.</p>
<p class="book"><!-- TP hvg-getting-around-klook-railpass --><a href="https://klook.tpx.lu/Ikz8E4LD" {AFF}>Hokkaido Rail Pass on Klook</a> &middot; <a href="https://www.jrhokkaido.co.jp/global/english/ticket/railpass/" rel="noopener" target="_blank">or direct from JR Hokkaido</a></p>
<h2 id="airport">The airport train</h2>
<p>From New Chitose Airport, JR Rapid Airport trains run to Sapporo several times an hour. The fastest Special Rapid takes 33 minutes and the regular Rapid about 37 minutes; some trains continue to Otaru.</p>
<h2 id="driving">Driving</h2>
<p>Outside the cities, Hokkaido is built for driving: long, quiet roads and towns far apart. You need an International Driving Permit (or a translation for some licences) to rent a car in Japan. In winter, rental cars come with winter tyres, but roads can be icy and mountain passes close in storms. If you have not driven on snow before, take the bus to the ski resorts. More in <a href="/plan/driving-in-hokkaido/">driving in Hokkaido</a>.</p>
<p class="book"><a href="https://www.discovercars.com/japan?a_aid=panamaexpatlife&amp;data1=hokkaidovisitorguide" {AFF}>Compare car rental in Hokkaido on Discover Cars</a> &middot; """ + _tpf("qeeq", "https://www.qeeq.com/", "on QEEQ") + " &middot; " + _tpf("economybookings", "https://www.economybookings.com/", "on EconomyBookings") + """</p>
<h2 id="data">Mobile data</h2>
<p>A Japan eSIM is the easiest way to stay online for maps and bus times; set it up before you fly.</p>
<p class="book"><!-- TP hvg-plan-airalo --><a href="https://airalo.tpx.lu/XH5IR2ud" {AFF}>Japan eSIMs on Airalo</a> &middot; """ + _tpf("saily", "https://saily.com/esim-japan/", "on Saily") + " &middot; " + _tpf("yesim", "https://yesim.app/", "on Yesim") + """</p>
""",
"faq": [
    ("Is the Hokkaido Rail Pass worth it?", "Yes for long trips around the island; no if you mostly stay in Sapporo and Otaru."),
    ("Does the Hokkaido Rail Pass cover the Shinkansen?", "No. It covers JR Hokkaido's conventional trains and most JR buses in Hokkaido."),
    ("Should I drive in Hokkaido in winter?", "Only if you are experienced on snow and ice. Ski buses and transfers are the easier choice."),
],
"sources": [SRC_JRH_PASS, SRC_JRH_AIRPORT],
"related": ["/plan/getting-there/", "/ski/new-chitose-to-niseko/", "/destinations/hakodate/"],
},
# ------------------------------------------------------------------ SKI
{
"path": "/ski/best-ski-resorts-hokkaido/",
"title": "Best Ski Resorts in Hokkaido Compared: Niseko, Rusutsu, Kiroro, Furano, Tomamu",
"h1": "The best ski resorts in Hokkaido, compared",
"kicker": "Skiing",
"description": "Hokkaido's main ski resorts compared: Niseko for size and nightlife, Rusutsu for tree runs, Kiroro for deep snow, Furano and Tomamu for dry powder, and Sapporo's city hills.",
"lead": "Niseko is the biggest name, with four linked areas, the most English spoken and the liveliest village. Rusutsu is quieter with great tree skiing. Kiroro gets some of the heaviest snowfall. Furano and Tomamu in central Hokkaido have colder, drier powder and a more Japanese feel. Sapporo Teine and Kokusai are easy day trips from the city.",
"checked": CHECKED,
"facts": [
    ("Biggest", "Niseko United (four areas, one pass)"),
    ("Closest to Sapporo", "Teine, about 40-45 min by road"),
    ("Driest snow", "Furano and Tomamu, inland"),
    ("Kids ski free", "Furano, 12 and under"),
],
"body": """
<h2 id="compare">At a glance</h2>
<div class="table-wrap"><table><thead><tr><th>Resort</th><th>Best for</th><th>From New Chitose</th></tr></thead><tbody>
<tr><td><a href="/ski/niseko/">Niseko United</a></td><td>Size, nightlife, ski schools in English</td><td>About 3 h by bus</td></tr>
<tr><td><a href="/ski/rusutsu/">Rusutsu</a></td><td>Tree runs, families, fewer crowds</td><td>About 2 h</td></tr>
<tr><td><a href="/ski/kiroro/">Kiroro</a></td><td>Deep snow, combine with Otaru</td><td>About 1 h 30 min</td></tr>
<tr><td><a href="/ski/furano/">Furano</a></td><td>Dry powder, a real town, kids ski free</td><td>About 2 h 30 min</td></tr>
<tr><td><a href="/ski/tomamu/">Tomamu</a></td><td>All-in-one resort, Ice Village</td><td>About 1 h 30 min by train</td></tr>
<tr><td><a href="/ski/sapporo-ski-resorts/">Teine and Kokusai</a></td><td>Day trips from Sapporo</td><td>Under 2 h</td></tr></tbody></table></div>
<p>Travel times are approximate and longer in heavy snow.</p>
<h2 id="choose">How to choose</h2>
<p>First trip, mixed group, or want bars and restaurants on foot: Niseko. Skiing every day and want less of a scene: Rusutsu or Kiroro. Want colder snow and a Japanese town: Furano. Want everything in one resort with no driving: Tomamu or Rusutsu. Many skiers combine two, such as Niseko and Rusutsu, which are close together. Step-by-step planning: <a href="/ski/planning-a-ski-trip/">how to plan a Hokkaido ski trip</a>.</p>
<h2 id="passes">Ikon and Mountain Collective</h2>
<p>Niseko United is on both the Ikon Pass and the Mountain Collective. Ikon holders can use their pass as the All Mountain pass for the days their tier allows, with no reservation needed.</p>
""",
"faq": [
    ("Which Hokkaido ski resort is best for beginners?", "Niseko (Grand Hirafu and Hanazono) and Rusutsu have big ski schools teaching in English; Furano lets children 12 and under ski free."),
    ("Is Niseko on the Ikon Pass?", "Yes, and on the Mountain Collective."),
],
"sources": [SRC_NISEKO_HOME, SRC_RUSUTSU, SRC_FURANO, SRC_KIRORO, SRC_TOMAMU, SRC_TEINE],
"related": ["/ski/niseko/", "/ski/ski-season-dates/", "/where-to-stay/niseko/", "/ski/skiing-with-kids/"],
},
{
"path": "/ski/ski-season-dates/",
"title": "Hokkaido Ski Season Dates 2026-27: When Each Resort Opens and Closes",
"h1": "Hokkaido ski season dates for 2026-27",
"kicker": "Skiing",
"description": "Opening and closing dates for the 2026-27 season at Niseko, Rusutsu, Kiroro, Furano, Tomamu and Sapporo's ski hills, from each resort's own announcements.",
"lead": "Most Hokkaido resorts open in late November or early December 2026 and close between late March and early May 2027. Niseko's four areas open on 28 November 2026; Grand Hirafu and Annupuri run to 5 May 2027. All dates are scheduled and depend on snow.",
"checked": CHECKED,
"facts": [
    ("Niseko", "28 Nov 2026 to 5 May 2027"),
    ("Tomamu", "1 Dec 2026 to 5 Apr 2027"),
    ("Rusutsu regular season", "19 Dec 2026 to 14 Mar 2027"),
    ("Kiroro", "28 Nov 2026 to 5 May 2027 (tentative)"),
],
"body": """
<h2 id="dates">2026-27 season dates</h2>
<div class="table-wrap"><table><thead><tr><th>Resort</th><th>Opens</th><th>Closes</th></tr></thead><tbody>
<tr><td>Niseko: Grand Hirafu, Annupuri</td><td>28 Nov 2026</td><td>5 May 2027</td></tr>
<tr><td>Niseko: Hanazono</td><td>28 Nov 2026</td><td>11 Apr 2027</td></tr>
<tr><td>Niseko Village</td><td>28 Nov 2026</td><td>4 Apr 2027</td></tr>
<tr><td>Kiroro</td><td>28 Nov 2026</td><td>5 May 2027 (tentative)</td></tr>
<tr><td>Tomamu ski area</td><td>1 Dec 2026</td><td>5 Apr 2027</td></tr>
<tr><td>Rusutsu (regular season)</td><td>19 Dec 2026</td><td>14 Mar 2027</td></tr>
<tr><td>Sapporo Teine</td><td>Late Nov 2026</td><td>5 May 2027</td></tr></tbody></table></div>
<p>Niseko's night skiing runs from 12 December 2026 to 22 March 2027. Rusutsu's night skiing runs 16:00 to 20:00 from mid December to 30 March 2027. Resorts often open with only a few runs, so check each resort's lift status before you go.</p>
<h2 id="when">When the snow is best</h2>
<p>Opening day is not the same as good skiing. In most seasons the base builds through December, and January and February have the most frequent fresh snow. March brings longer days and spring conditions.</p>
""",
"faq": [
    ("When does Niseko open for 2026-27?", "28 November 2026, weather permitting."),
    ("When does the Hokkaido ski season end?", "Between late March and early May, depending on the resort; Niseko's Grand Hirafu and Annupuri plan to close on 5 May 2027."),
],
"sources": [SRC_NISEKO_HOME, SRC_KIRORO, SRC_TOMAMU, SRC_RUSUTSU, SRC_TEINE],
"related": ["/ski/best-ski-resorts-hokkaido/", "/plan/best-time-to-visit/", "/ski/niseko/"],
},
{
"path": "/ski/niseko/",
"title": "Niseko Ski Guide 2026-27: All Mountain Pass, Season Dates and the Four Areas",
"h1": "Skiing in Niseko",
"kicker": "Skiing",
"description": "Niseko United for 2026-27: the four linked areas, season dates, the All Mountain pass, night skiing, Ikon access and how to get there from New Chitose.",
"lead": "Niseko United is four ski areas on one mountain, Mount Niseko Annupuri: Grand Hirafu, Hanazono, Niseko Village and Annupuri. One All Mountain pass covers all four and the shuttle bus between them. The 2026-27 season opens on 28 November 2026, with Grand Hirafu and Annupuri scheduled to close on 5 May 2027.",
"checked": CHECKED,
"facts": [
    ("Season", "28 Nov 2026 to 5 May 2027 (Hirafu, Annupuri)"),
    ("Night skiing", "12 Dec 2026 to 22 Mar 2027"),
    ("Adult season pass", "&yen;184,400"),
    ("Passes", "Ikon and Mountain Collective accepted"),
],
"body": """
<h2 id="areas">The four areas</h2>
<p><strong>Grand Hirafu</strong> is the largest, with the village of bars, restaurants and most of the accommodation at its base. <strong>Hanazono</strong> is next door, with a newer base area and family facilities. <strong>Niseko Village</strong> has the Hilton and Green Leaf hotels. <strong>Annupuri</strong>, on the far side, is quieter with gentler runs. You can ski between them over the top when the upper lifts are running. Off-piste access is through the official gates: see <a href="/ski/niseko-backcountry-gates/">the Niseko Rules</a>.</p>
<h2 id="passes">Lift passes</h2>
<p>The All Mountain pass covers all four areas and the Niseko United shuttle. There is also a cheaper pass for Hirafu and Hanazono only. The adult All Mountain season pass for 2026-27 is &yen;184,400. Niseko United had not published 2026-27 day pass prices on its pass page when we checked, so check the official site before you buy. Ikon Pass holders can use their pass as the All Mountain pass for their tier's days; Mountain Collective holders get two days.</p>
<h2 id="lessons">Ski school and rentals</h2>
<p>All four areas have ski schools teaching in English, and peak weeks (Christmas, New Year and Chinese New Year) book out early.</p>
""" + tours("Niseko", "Niseko lessons and tours") + """
<h2 id="getting-there">Getting there</h2>
<p>Resort buses run from New Chitose Airport to Hirafu, Niseko Village and Annupuri in about 3 hours to 3 hours 30 minutes. See <a href="/ski/new-chitose-to-niseko/">New Chitose to Niseko</a>, and <a href="/where-to-stay/niseko/">where to stay in Niseko</a> for choosing a base.</p>
""",
"faq": [
    ("How much is the Niseko All Mountain pass in 2026-27?", "The adult season pass is &yen;184,400. Day pass prices had not been published on the official pass page when we checked."),
    ("Can I use my Ikon Pass at Niseko?", "Yes. No reservation is needed."),
    ("When is night skiing at Niseko?", "From 12 December 2026 to 22 March 2027."),
],
"sources": [SRC_NISEKO, SRC_NISEKO_HOME],
"related": ["/where-to-stay/niseko/", "/ski/new-chitose-to-niseko/", "/ski/rusutsu/", "/ski/niseko-snow/", "/ski/niseko-vs-rusutsu/"],
},
{
"path": "/ski/new-chitose-to-niseko/",
"title": "New Chitose Airport to Niseko: Bus, Private Transfer, Train or Car",
"h1": "Getting from New Chitose Airport to Niseko",
"kicker": "Skiing",
"description": "How to get from New Chitose Airport to Niseko in winter: resort buses (about 3 hours), private transfers, the train via Otaru, or a rental car over the mountain pass.",
"lead": "The usual way is a reserved resort bus from New Chitose Airport, which takes about 3 hours to 3 hours 30 minutes to Hirafu. Private transfers are faster and door to door. The train involves two changes, and driving means crossing a mountain pass that can close in storms.",
"checked": CHECKED,
"facts": [
    ("Bus", "About 3 h to 3 h 30 min, book ahead"),
    ("Online booking", "Chuo Bus: by 18:00 the day before"),
    ("Driving", "About 2 h 30 min in good conditions"),
    ("Train", "Via Sapporo and Otaru, two changes"),
],
"body": """
<h2 id="bus">Resort buses</h2>
<p>In winter, several companies run buses from the domestic terminal at New Chitose to Hirafu, Niseko Village, Annupuri and Hanazono, and some from Sapporo hotels. Hokkaido Chuo Bus timetabled about 3 hours 33 minutes to the Hirafu Welcome Center in the 2025-26 season; its online reservations close at 18:00 the day before. Fares for 2026-27 were not all published when we checked, so check the operator.</p>
<h2 id="private">Private transfers</h2>
<p>A private car or van picks you up at arrivals and drops you at your accommodation. It costs more but suits groups with lots of gear, and late arrivals after the last bus.</p>
<p class="book"><!-- TP hvg-niseko-transfer-kiwitaxi --><a href="https://kiwitaxi.tpx.lu/UEQNRjDI" {AFF}>Book a private airport transfer on Kiwitaxi</a> &middot; <!-- TP hvg-niseko-klook --><a href="https://klook.tpx.lu/8Bpt3Y9j" {AFF}>Niseko buses and lift deals on Klook</a></p>
<h2 id="train">By train</h2>
<p>Take the Rapid Airport to Otaru (some trains run through), then a local train to Kutchan or Niseko station, then a bus or taxi. It works, but with skis and luggage the bus is easier.</p>
<h2 id="drive">Driving</h2>
<p>The quickest road crosses Nakayama Pass. In heavy snow it can be slow or closed, so leave plenty of time and drive only if you are used to winter roads.</p>
""",
"faq": [
    ("How long is the bus from New Chitose to Niseko?", "About 3 hours to 3 hours 30 minutes, depending on the stop."),
    ("Do I need to book the Niseko bus?", "Yes. Most winter buses are reservation only."),
],
"sources": [SRC_CHUO, SRC_JRH_AIRPORT, SRC_NISEKO_HOME],
"related": ["/ski/niseko/", "/where-to-stay/niseko/", "/plan/getting-around/", "/plan/new-chitose-airport/"],
},
{
"path": "/ski/rusutsu/",
"title": "Rusutsu Ski Guide 2026-27: Lift Tickets, Season Dates and Tree Runs",
"h1": "Skiing at Rusutsu",
"kicker": "Skiing",
"description": "Rusutsu Resort for 2026-27: three mountains of tree runs, the 25-hour lift ticket, regular season dates, night skiing and the Rusutsu app.",
"lead": "Rusutsu is a single big resort across three mountains, known for its tree skiing and shorter lift lines than Niseko. Its 2026-27 regular season runs from 19 December 2026 to 14 March 2027. Tickets are sold by the hour: an adult 25-hour ticket costs &yen;39,000, and online sales go through the Rusutsu app.",
"checked": CHECKED,
"facts": [
    ("Regular season", "19 Dec 2026 to 14 Mar 2027"),
    ("25-hour ticket", "&yen;39,000 adult"),
    ("Night skiing", "16:00 to 20:00, mid Dec to 30 Mar"),
    ("Buy online", "Through the Rusutsu app"),
],
"body": """
<h2 id="mountain">The mountain</h2>
<p>Rusutsu spreads over West Mountain, East Mountain and Mount Isola, linked by gondola. Isola has long groomed runs and much of the tree skiing. The resort hotel and its amusement park building sit at the base.</p>
<h2 id="tickets">Lift tickets</h2>
<p>Rusutsu sells time-based tickets used in one-hour steps. The adult 25-hour ticket is &yen;39,000 in the regular season; buy online in the Rusutsu app and collect from a pick-up machine, or at the Resort Center counter. Unused 5-hour and point tickets expire on 31 March 2027 and cannot be carried into next season.</p>
<h2 id="night">Night skiing</h2>
<p>Night skiing runs from 16:00 to 20:00 (last lift 19:45) from mid December to 30 March 2027.</p>
<h2 id="getting-there">Getting there</h2>
<p>Rusutsu is about two hours by road from New Chitose and about 30 to 40 minutes from Niseko, so many skiers do both in one trip. Winter buses run from the airport and Sapporo.</p>
""" + tours("Rusutsu", "Rusutsu tours"),
"faq": [
    ("How much is a Rusutsu lift ticket?", "The adult 25-hour ticket is &yen;39,000 for 2026-27, used in one-hour steps."),
    ("Is Rusutsu near Niseko?", "Yes, about 30 to 40 minutes by road."),
],
"sources": [SRC_RUSUTSU],
"related": ["/ski/niseko/", "/ski/best-ski-resorts-hokkaido/", "/ski/ski-season-dates/", "/ski/niseko-vs-rusutsu/"],
},
{
"path": "/ski/furano/",
"title": "Furano Ski Guide 2026-27: Lift Ticket Prices, Kids Ski Free and Season Dates",
"h1": "Skiing in Furano",
"kicker": "Skiing",
"description": "Furano Ski Resort for 2026-27: dry central-Hokkaido powder, day ticket prices, the free kids' lift ticket, night skiing and getting there.",
"lead": "Furano Ski Resort sits right above Furano town in central Hokkaido, where the snow is colder and drier than on the coast. Children 12 and under ski free with a free lift ticket from the ticket office. The adult day ticket for the main 2026-27 season is &yen;9,000, from 5 December 2026 to 22 March 2027.",
"checked": CHECKED,
"facts": [
    ("Main season day ticket", "&yen;9,000 adult (5 Dec to 22 Mar)"),
    ("Early and late season", "&yen;7,500 adult"),
    ("Kids 12 and under", "Free lift ticket"),
    ("Zones", "Kitanomine and Furano"),
],
"body": """
<h2 id="mountain">The resort</h2>
<p>Furano has two zones, Kitanomine and Furano, linked on the mountain, with a ropeway and gondola. The Kitanomine base is a short walk from town restaurants and izakaya, which gives Furano a more local feel than the purpose-built resorts.</p>
<h2 id="tickets">Lift tickets</h2>
<p>The adult day ticket is &yen;9,000 in the main season (5 December 2026 to 22 March 2027) and &yen;7,500 in early and spring season. Children 12 and under get a free lift ticket at the ticket office. Night skiing runs from mid December into March, 16:00 to 18:00 on weekdays and to 19:30 at weekends, public holidays and New Year. Furano is in Hokkaido Ski Season Net, so its season pass holders get discounts at Tomamu, Kamui Ski Links and other members.</p>
<h2 id="getting-there">Getting there</h2>
<p>Furano is about 2 hours 30 minutes by road from New Chitose, and closer to Asahikawa Airport. By train, change in Takikawa or Asahikawa. In summer the same town is the base for <a href="/things-to-do/furano-lavender/">the lavender fields</a>.</p>
""" + tours("Furano ski", "Furano ski tours"),
"faq": [
    ("Do kids ski free at Furano?", "Yes. Children 12 and under get a free lift ticket at the ticket office."),
    ("How much is a Furano lift ticket in 2026-27?", "&yen;9,000 for an adult day in the main season; &yen;7,500 early and late season."),
],
"sources": [SRC_FURANO],
"related": ["/ski/tomamu/", "/destinations/furano-and-biei/", "/ski/best-ski-resorts-hokkaido/"],
},
{
"path": "/ski/kiroro/",
"title": "Kiroro Ski Guide 2026-27: Season Dates, Passes and Getting There",
"h1": "Skiing at Kiroro",
"kicker": "Skiing",
"description": "Kiroro for 2026-27: one of Hokkaido's snowiest resorts, close to Otaru and Sapporo, with season dates, passes and transport.",
"lead": "Kiroro is a compact resort in the mountains behind Otaru, known for very heavy snowfall and for being closer to New Chitose and Sapporo than Niseko. Its 2026-27 season is scheduled from 28 November 2026 to 5 May 2027.",
"checked": CHECKED,
"facts": [
    ("Season", "28 Nov 2026 to 5 May 2027 (tentative)"),
    ("Adult season pass", "&yen;103,000 regular price"),
    ("Near", "Otaru, about 40 min by road"),
    ("Hokkaido Ski Season Net", "Member"),
],
"body": """
<h2 id="resort">The resort</h2>
<p>Kiroro has two peaks, Nagamine and Asari, with a gondola and fast quads, plus two large hotels at the base. It is smaller than Niseko but far less crowded, and its snowfall is among the heaviest in Hokkaido.</p>
<h2 id="tickets">Lift tickets</h2>
<p>Kiroro sells cheaper tickets on its webstore than at the counter. Its official price list shows the 2026-27 adult season pass at &yen;103,000; check the webstore for day ticket prices before your trip.</p>
<h2 id="getting-there">Getting there</h2>
<p>Kiroro is about 1 hour 30 minutes by road from New Chitose and about 40 minutes from Otaru, so you can stay in <a href="/destinations/otaru/">Otaru</a> and ski by day.</p>
""" + tours("Kiroro", "Kiroro tours"),
"faq": [
    ("Can I ski Kiroro from Otaru?", "Yes. It is about 40 minutes by road, and winter buses run."),
],
"sources": [SRC_KIRORO],
"related": ["/destinations/otaru/", "/ski/niseko/", "/ski/sapporo-ski-resorts/"],
},
{
"path": "/ski/tomamu/",
"title": "Tomamu Ski Guide 2026-27: Lift Tickets, Season Dates and the Ice Village",
"h1": "Skiing at Hoshino Resorts Tomamu",
"kicker": "Skiing",
"description": "Hoshino Resorts Tomamu for 2026-27: season dates, early-season lift prices, the Ice Village, and why it suits families who don't want to drive.",
"lead": "Tomamu is a self-contained resort in central Hokkaido, with towers, ski runs, the Mina-Mina Beach wave pool and an Ice Village all in one place, plus its own JR station. The ski area runs from 1 December 2026 to 5 April 2027; an early-season adult day ticket costs &yen;5,000 from 1 to 20 December 2026.",
"checked": CHECKED,
"facts": [
    ("Ski season", "1 Dec 2026 to 5 Apr 2027"),
    ("Early-season day ticket", "&yen;5,000 adult (1 to 20 Dec)"),
    ("Hotel-guest day ticket", "&yen;9,000 adult"),
    ("Station", "JR Tomamu, on the Sapporo to Obihiro line"),
],
"body": """
<h2 id="resort">The resort</h2>
<p>Tomamu has two mountains, with groomed runs, tree areas and the Unkai Gondola. The resort's hotels (Tomamu The Tower and RISONARE) are linked by shuttle, so families can stay all week without a car.</p>
<h2 id="tickets">Lift tickets</h2>
<p>An adult early-season day ticket is &yen;5,000 from 1 to 20 December 2026, and again from 29 March to 5 April 2027. Guests at Tomamu The Tower or RISONARE pay &yen;9,000 for an adult day ticket. A Hokkaido Ski Season Net day ticket costs &yen;7,600. Check the official ticket page for mid-season public prices.</p>
<h2 id="ice-village">The Ice Village</h2>
<p>The Ice Village of ice domes, an ice bar and an ice chapel opens later than the slopes, from late December into March.</p>
<h2 id="getting-there">Getting there</h2>
<p>Limited express trains from Sapporo and New Chitose stop at Tomamu station, and the resort runs a shuttle from the station.</p>
""" + tours("Tomamu", "Tomamu tours"),
"faq": [
    ("Can you get to Tomamu by train?", "Yes. Limited expresses on the Sapporo to Obihiro line stop at JR Tomamu."),
],
"sources": [SRC_TOMAMU],
"related": ["/ski/furano/", "/ski/best-ski-resorts-hokkaido/", "/ski/ski-season-dates/"],
},
{
"path": "/ski/sapporo-ski-resorts/",
"title": "Skiing from Sapporo: Teine, Kokusai and Day Trips from the City",
"h1": "Skiing from Sapporo: Teine and Kokusai",
"kicker": "Skiing",
"description": "Ski day trips from Sapporo: Sapporo Teine (the 1972 Olympic hill), Sapporo Kokusai, and how to get there by bus from the city.",
"lead": "You can stay in Sapporo and ski by day. Sapporo Teine is about 40 to 45 minutes from the city and has views over Sapporo and Ishikari Bay. Sapporo Kokusai, further into the mountains, gets more snow and charges &yen;7,000 for an adult day pass in 2026-27 (&yen;6,700 online).",
"checked": CHECKED,
"facts": [
    ("Teine from Sapporo", "About 40-45 min by road"),
    ("Kokusai day pass", "&yen;7,000 (&yen;6,700 online)"),
    ("Kokusai season", "20 Nov 2026 to 5 May 2027"),
    ("Buses", "From central Sapporo hotels"),
],
"body": """
<h2 id="teine">Sapporo Teine</h2>
<p>Teine has two zones: the lower Olympia zone with wider, gentler runs and a family park, and the steeper Highland zone up to the 1,023-metre summit. Buses run from Sapporo hotels, and packages bundle the bus with a lift pass. Check Teine's own site for 2026-27 day prices.</p>
<h2 id="kokusai">Sapporo Kokusai</h2>
<p>Kokusai sits on the road to Jozankei and gets deeper snow than Teine. For 2026-27, an adult day pass is &yen;7,000 at the window or &yen;6,700 online. The season is planned from 20 November 2026 to 5 May 2027.</p>
<h2 id="plan">Combining city and ski</h2>
<p>A Sapporo base works well for a first trip, a mixed group, or a visit timed for the <a href="/things-to-do/sapporo-snow-festival/">Snow Festival</a>. For a week of powder, the bigger resorts are worth the trip.</p>
""" + tours("Sapporo ski day trip", "Ski day trips from Sapporo"),
"faq": [
    ("Can you ski near Sapporo?", "Yes. Teine and Kokusai are both day trips by bus from the city."),
],
"sources": [SRC_TEINE, ("Sapporo Kokusai: season tickets 2026-27", "https://www.sapporo-kokusai.jp/en/price/seasonmembers.php")],
"related": ["/destinations/sapporo/", "/ski/kiroro/", "/things-to-do/sapporo-snow-festival/"],
},
# ------------------------------------------------------------------ DESTINATIONS
{
"path": "/destinations/sapporo/",
"title": "Sapporo Travel Guide: What to See, Where to Eat and Day Trips",
"h1": "Sapporo travel guide",
"kicker": "Destinations",
"description": "A practical guide to Sapporo, Hokkaido's capital: Odori Park, Susukino, the Snow Festival, food to try, getting in from New Chitose and the best day trips.",
"lead": "Sapporo is Hokkaido's capital and the base for most trips: about 40 minutes by train from New Chitose Airport, with Odori Park, the Susukino food and nightlife district, ramen, soup curry and seafood. It hosts the Snow Festival every February and makes an easy base for Otaru and the city ski hills.",
"checked": CHECKED,
"facts": [
    ("From the airport", "Rapid Airport train, fastest 33 min"),
    ("Snow Festival", "4 to 11 February 2027"),
    ("Day trips", "Otaru, Jozankei, Teine and Kokusai"),
    ("Getting around", "Subway, streetcar and walking"),
],
"body": """
<h2 id="see">What to see</h2>
<p><strong>Odori Park</strong> runs through the centre and is the main site of the Snow Festival. <strong>Susukino</strong>, just south, is the food and nightlife district. The <strong>Sapporo TV Tower</strong> gives a view down the park, and the <strong>Sapporo Beer Museum</strong> covers the city's brewing history. Mount Moiwa's ropeway is the classic night view.</p>
<h2 id="eat">What to eat</h2>
<p>Miso ramen, soup curry, Genghis Khan (grilled lamb), and seafood from the morning markets at Nijo and the Central Wholesale Market. More in <a href="/things-to-do/hokkaido-food/">what to eat in Hokkaido</a>.</p>
""" + tours("Sapporo food tour", "Sapporo food tours") + """
<h2 id="day-trips">Day trips</h2>
<p><a href="/destinations/otaru/">Otaru</a> is about 30 to 45 minutes by train. Jozankei hot springs are an hour by bus. In winter, <a href="/ski/sapporo-ski-resorts/">Teine and Kokusai</a> are day-trip ski hills.</p>
""" + tours("Sapporo day trip", "Day trips from Sapporo") + '<p class="book"><!-- TP hvg-sapporo-klook --><a href="https://klook.tpx.lu/3wZUQAib" {AFF}>Sapporo tours and tickets on Klook</a></p>',
"faq": [
    ("How many days do you need in Sapporo?", "Two or three days covers the city with a day trip to Otaru."),
],
"sources": [SRC_JRH_AIRPORT, SRC_SNOWFEST],
"related": ["/things-to-do/sapporo-snow-festival/", "/destinations/otaru/", "/ski/sapporo-ski-resorts/", "/things-to-do/sapporo/", "/where-to-stay/sapporo/"],
},
{
"path": "/destinations/otaru/",
"title": "Otaru Day Trip from Sapporo: Canal, Snow Light Path and Getting There",
"h1": "Otaru: a day trip from Sapporo",
"kicker": "Destinations",
"description": "Otaru guide: the canal, glassworks, sushi and the Otaru Snow Light Path (6 to 13 February 2027), with trains from Sapporo and New Chitose.",
"lead": "Otaru is a port town on the coast west of Sapporo, known for its old canal, glass workshops, music boxes and sushi. JR trains run from Sapporo, and some go straight through from New Chitose Airport. In February the Otaru Snow Light Path fills the canal and old railway line with lanterns: 6 to 13 February 2027.",
"checked": CHECKED,
"facts": [
    ("From Sapporo", "JR train, about 30 to 45 min"),
    ("Snow Light Path", "6 to 13 February 2027"),
    ("Known for", "Canal, glass, sushi, music boxes"),
    ("Nearby skiing", "Kiroro, Asarigawa Onsen"),
],
"body": """
<h2 id="see">What to see</h2>
<p>Walk the <strong>Otaru Canal</strong>, lined with old stone warehouses, then <strong>Sakaimachi street</strong> for glass shops and the music box museum. Sushi street (Sushiya-dori) is the place for lunch.</p>
<h2 id="snow-light-path">Otaru Snow Light Path</h2>
<p>From 6 to 13 February 2027, candles and snow lanterns line the canal, the former Temiya railway line and Asarigawa Onsen. It overlaps with the <a href="/things-to-do/sapporo-snow-festival/">Sapporo Snow Festival</a>, so you can see both in one trip.</p>
<h2 id="getting-there">Getting there</h2>
<p>JR trains run frequently from Sapporo, and some Rapid Airport trains run directly from New Chitose to Otaru. For skiing, <a href="/ski/kiroro/">Kiroro</a> is about 40 minutes away.</p>
""" + tours("Otaru", "Otaru tours"),
"faq": [
    ("Is Otaru worth a day trip?", "Yes. It is close to Sapporo and easy by train, and you can see the main sights in half a day."),
    ("When is the Otaru Snow Light Path in 2027?", "6 to 13 February 2027."),
],
"sources": [SRC_JRH_AIRPORT, ("Sapporo Travel: February events", "https://www.sapporo.travel/en/event/event-list/?cssn%5B%5D=m-02")],
"related": ["/destinations/sapporo/", "/ski/kiroro/", "/things-to-do/sapporo-snow-festival/"],
},
{
"path": "/destinations/hakodate/",
"title": "Hakodate Travel Guide: Night View, Morning Market and Getting There",
"h1": "Hakodate travel guide",
"kicker": "Destinations",
"description": "Hakodate, Hokkaido's southern port: the Mount Hakodate night view, the morning market, Goryokaku fort and how to get there by Shinkansen or from Sapporo.",
"lead": "Hakodate is Hokkaido's southern port and the end of the Hokkaido Shinkansen line from Tokyo. It is known for the night view from Mount Hakodate, the morning market's seafood, the star-shaped Goryokaku fort and the old foreign quarter of Motomachi. From Sapporo it is a limited-express ride of several hours.",
"checked": CHECKED,
"facts": [
    ("From Tokyo", "Shinkansen to Shin-Hakodate-Hokuto, about 4 h"),
    ("Known for", "Night view, morning market, Goryokaku"),
    ("Rail Pass", "Hokkaido Rail Pass covers the limited express from Sapporo"),
    ("Stay", "One or two nights"),
],
"body": """
<h2 id="see">What to see</h2>
<p>Take the ropeway up <strong>Mount Hakodate</strong> after dark for one of Japan's best-known night views. Go early to the <strong>Hakodate Morning Market</strong> for seafood bowls. <strong>Goryokaku</strong> is a star-shaped fort with a tower beside it. The <strong>Motomachi</strong> slopes have old churches and consulates, and the red-brick warehouses line the bay.</p>
<h2 id="getting-there">Getting there</h2>
<p>From Tokyo, the Hayabusa Shinkansen reaches Shin-Hakodate-Hokuto in about four hours; a local train runs into the city. From Sapporo, the limited express is covered by the <a href="/plan/getting-around/">Hokkaido Rail Pass</a>. Hakodate also has its own airport.</p>
""" + tours("Hakodate", "Hakodate tours"),
"faq": [
    ("How do you get from Sapporo to Hakodate?", "By JR limited express, or fly. The Shinkansen does not reach Sapporo yet."),
],
"sources": [SRC_JRH_PASS, ("JR Hokkaido (English)", "https://www.jrhokkaido.co.jp/global/english/")],
"related": ["/plan/getting-there/", "/plan/getting-around/", "/destinations/sapporo/"],
},
{
"path": "/destinations/furano-and-biei/",
"title": "Furano and Biei Guide: Flower Fields, Blue Pond and When to Go",
"h1": "Furano and Biei: flower fields and farm country",
"kicker": "Destinations",
"description": "Furano and Biei in central Hokkaido: lavender and flower fields in summer, Biei's patchwork hills, the Blue Pond, and skiing in winter.",
"lead": "Furano and Biei are neighbouring farm towns in central Hokkaido. In summer they are known for Farm Tomita's lavender and flower fields and Biei's patchwork hills; in winter, Furano is a ski town. A car is the easiest way to get between the farms, though summer sightseeing buses and a seasonal train run in peak season.",
"checked": CHECKED,
"facts": [
    ("Lavender peak", "Mid July to early August"),
    ("Farm Tomita", "Free to enter"),
    ("Best base", "Furano or Asahikawa"),
    ("Winter", "Furano Ski Resort"),
],
"body": """
<h2 id="summer">Summer</h2>
<p>Farm Tomita is the best-known lavender farm and is free to enter. Its Lavender East field, about four kilometres away, is the largest in Furano. The Furano-Biei Norokko sightseeing train runs in summer and stops at the seasonal Lavender Farm station, a short walk from Farm Tomita. See <a href="/things-to-do/furano-lavender/">the lavender guide</a> for timing.</p>
<h2 id="biei">Biei</h2>
<p>Biei's rolling fields, the Patchwork Road and Panorama Road, and the Blue Pond (Shirogane) are best seen by car or on a tour. The fields are working farms, so stay on the roads.</p>
""" + tours("Furano Biei", "Furano and Biei tours") + """
<h2 id="winter">Winter</h2>
<p>From December, Furano becomes a ski town; see <a href="/ski/furano/">skiing in Furano</a>. Outside summer, public transport to the farms is very limited. Nearby <a href="/destinations/asahikawa/">Asahikawa</a> is a good winter base.</p>
""",
"faq": [
    ("Can you visit Furano without a car?", "In summer, yes, with sightseeing buses and the Norokko train. Outside summer it is much harder."),
],
"sources": [SRC_TOMITA, SRC_LAVENDER],
"related": ["/things-to-do/furano-lavender/", "/ski/furano/", "/plan/getting-around/"],
},
# ------------------------------------------------------------------ THINGS TO DO
{
"path": "/things-to-do/sapporo-snow-festival/",
"title": "Sapporo Snow Festival 2027: Dates, Venues and Planning Tips",
"h1": "Sapporo Snow Festival 2027",
"kicker": "Things to do",
"description": "The 77th Sapporo Snow Festival runs 4 to 11 February 2027 at Odori Park, Susukino and Tsudome. Venues, what to see, where to stay and nearby events.",
"lead": "The Sapporo Snow Festival runs from 4 to 11 February 2027 across three sites: Odori Park, with the giant snow sculptures; Susukino, with ice sculptures; and Tsudome, the snow-play site. Entry to the main sites is free. Book accommodation early, because Sapporo fills up for festival week.",
"checked": CHECKED,
"facts": [
    ("Dates", "4 to 11 February 2027"),
    ("Sites", "Odori Park, Susukino, Tsudome"),
    ("Entry", "Free"),
    ("Same week", "Otaru Snow Light Path, 6 to 13 February"),
],
"body": """
<h2 id="sites">The three sites</h2>
<p><strong>Odori Park</strong> is the main site, with the large snow sculptures, some over 25 metres wide, plus smaller sculptures and evening light shows. <strong>Susukino</strong>, on the main street from Minami 4-jo to Minami 7-jo, has ice sculptures. <strong>Tsudome</strong>, in Higashi-ku, is the snow-play site with slides and activities, aimed at families.</p>
<h2 id="tips">Planning tips</h2>
<p>Go to Odori after dark for the lighting and again in daylight for the detail. Wear boots with grip: the pavements are icy. Combine with the <a href="/destinations/otaru/">Otaru Snow Light Path</a>, 6 to 13 February 2027, and with a ski day at <a href="/ski/sapporo-ski-resorts/">Teine or Kokusai</a>. See all <a href="/things-to-do/winter-festivals/">Hokkaido winter festivals</a>.</p>
""" + tours("Sapporo Snow Festival", "Snow Festival tours") + """
<h2 id="history">A little history</h2>
<p>The festival started in 1950, when local high school students built a few snow statues in Odori Park.</p>
""",
"faq": [
    ("When is the Sapporo Snow Festival in 2027?", "4 to 11 February 2027."),
    ("Is the Sapporo Snow Festival free?", "Yes, entry to the main sites is free."),
],
"sources": [("Sapporo Travel: January and February events", "https://www.sapporo.travel/en/event/event-list/?cssn%5B%5D=m-01"), SRC_SNOWFEST],
"related": ["/destinations/sapporo/", "/destinations/otaru/", "/plan/best-time-to-visit/", "/things-to-do/odori-park/"],
},
{
"path": "/things-to-do/drift-ice/",
"title": "Hokkaido Drift Ice: Abashiri Icebreaker Aurora and When to See It",
"h1": "Seeing the drift ice in Hokkaido",
"kicker": "Things to do",
"description": "When and where to see drift ice in Hokkaido: the Abashiri icebreaker Aurora, the usual late-January to March season, and how to get to Abashiri.",
"lead": "Every winter, sea ice from the Amur River drifts down the Sea of Okhotsk to Hokkaido's north-east coast. The usual season is late January to March, but the ice comes and goes with the wind. The classic way to see it is the icebreaker Aurora from Abashiri, a cruise of about an hour.",
"checked": CHECKED,
"facts": [
    ("Usual season", "Late January to March"),
    ("Cruise", "Icebreaker Aurora, about 1 hour"),
    ("Boarding", "Roadside station Ryuhyo-Kaido Abashiri"),
    ("Nearest airport", "Memanbetsu"),
],
"body": """
<h2 id="when">When to go</h2>
<p>The ice usually arrives off Abashiri in late January and is most reliable from February to early March. It is a natural event, so there is no guarantee on any given day: wind can push the ice offshore overnight. Allow two days in the area if you can; in summer the same area is the gateway to <a href="/destinations/shiretoko/">Shiretoko</a>. The 2027 sailing schedule had not been published when we checked.</p>
<h2 id="aurora">The icebreaker Aurora</h2>
<p>The Aurora pushes through the ice with its weight, and you watch from heated cabins or the open deck. It boards at the Ryuhyo-Kaido Abashiri roadside station, a five-minute drive from JR Abashiri station. When there is no ice, the ship still sails a sea course.</p>
""" + tours("Abashiri drift ice", "Drift ice tours") + """
<h2 id="getting-there">Getting there</h2>
<p>Fly to Memanbetsu Airport; in the drift ice season a direct bus runs to the Aurora terminal in about 40 minutes. By train, Abashiri is a long trip from Sapporo, covered by the <a href="/plan/getting-around/">Hokkaido Rail Pass</a>.</p>
""",
"faq": [
    ("When is drift ice season in Abashiri?", "Usually late January to March, most reliably in February."),
    ("Is drift ice guaranteed?", "No. It depends on wind and temperature, and can move offshore overnight."),
],
"sources": [SRC_AURORA],
"related": ["/plan/best-time-to-visit/", "/plan/getting-around/", "/things-to-do/sapporo-snow-festival/", "/destinations/kushiro-cranes/"],
},
{
"path": "/things-to-do/furano-lavender/",
"title": "Furano Lavender Season: When It Peaks, Farm Tomita and Getting There",
"h1": "Furano lavender season",
"kicker": "Things to do",
"description": "When Furano's lavender blooms (peak mid July to early August), Farm Tomita and Lavender East, and how to get there by car, bus or the seasonal train.",
"lead": "Furano's lavender usually starts colouring in late June and peaks from mid July to early August, depending on the weather; later varieties last into mid August. Farm Tomita is the best-known farm and is free to enter. Go early in the morning to beat the crowds and the tour buses.",
"checked": CHECKED,
"facts": [
    ("First bloom", "Late June"),
    ("Peak", "Mid July to early August"),
    ("Farm Tomita", "Free entry"),
    ("Train", "Seasonal Lavender Farm station"),
],
"body": """
<h2 id="when">When it blooms</h2>
<p>Lavender varieties flower one after another, so the season lasts several weeks. Okamurasaki, the variety with the most acreage in Furano, peaks in mid July. The Furano Tourism Association posts bloom reports through the season.</p>
<h2 id="farms">Where to see it</h2>
<p><strong>Farm Tomita</strong> in Nakafurano has several flower fields, including the rainbow-striped Irodori field, plus cafés and shops. <strong>Lavender East</strong>, about four kilometres away, is the largest single field in Furano and opens only in the lavender season.</p>
""" + tours("Furano lavender", "Lavender tours from Sapporo") + '<p class="book"><!-- TP hvg-furano-klook --><a href="https://klook.tpx.lu/EYou785R" {AFF}>Furano and Biei tours on Klook</a></p>' + """
<h2 id="getting-there">Getting there</h2>
<p>In summer the Furano-Biei Norokko train stops at the seasonal Lavender Farm station, about seven minutes' walk from Farm Tomita. Day tours run from Sapporo, and a car gives you the most freedom to add <a href="/destinations/furano-and-biei/">Biei's hills</a>.</p>
""",
"faq": [
    ("When is the best time to see lavender in Furano?", "Mid to late July is usually the peak."),
    ("Does Farm Tomita charge admission?", "No, the farm is free to enter."),
],
"sources": [SRC_LAVENDER, SRC_TOMITA],
"related": ["/destinations/furano-and-biei/", "/plan/best-time-to-visit/", "/ski/furano/"],
},
# ------------------------------------------------------------------ WHERE TO STAY
{
"path": "/where-to-stay/niseko/",
"title": "Where to Stay in Niseko: Hirafu, Hanazono, Niseko Village, Annupuri or Kutchan",
"h1": "Where to stay in Niseko",
"kicker": "Where to stay",
"description": "Choosing a base in Niseko: Grand Hirafu for restaurants and nightlife, Hanazono and Niseko Village for ski-in, ski-out, Annupuri for quiet, and Kutchan for value.",
"lead": "For a first trip, stay in Grand Hirafu: it has most of the restaurants, bars, shops and ski schools within walking distance. Choose Hanazono or Niseko Village for ski-in, ski-out hotels, Annupuri for a quieter stay, and Kutchan town for lower prices and a supermarket, with a bus or taxi to the lifts.",
"checked": CHECKED,
"facts": [
    ("First trip", "Grand Hirafu"),
    ("Ski-in, ski-out", "Hanazono, Niseko Village"),
    ("Quiet", "Annupuri"),
    ("Budget", "Kutchan town"),
],
"body": """
<h2 id="hirafu">Grand Hirafu</h2>
<p>The main village, on a slope below the lifts. Upper Hirafu is closest to the gondola; lower Hirafu is cheaper and a longer walk, with a village shuttle. Nightlife and restaurants are here.</p>
<h2 id="hanazono">Hanazono</h2>
<p>Next to Hirafu, with a newer base area, family facilities and luxury hotels. Quieter in the evenings.</p>
<h2 id="village">Niseko Village</h2>
<p>A resort area built around the Hilton and Green Leaf hotels, with ski-in, ski-out access and its own restaurants.</p>
<h2 id="annupuri">Annupuri and Kutchan</h2>
<p>Annupuri is the quietest of the four areas, with gentle terrain. Kutchan is the real town below, with supermarkets and local restaurants; it suits budget trips and people with a car.</p>
<h2 id="book">Booking</h2>
<p>Christmas, New Year and Chinese New Year book out early, often a year ahead. Check whether your accommodation includes a shuttle to the lifts. Getting there: <a href="/ski/new-chitose-to-niseko/">New Chitose to Niseko</a>.</p>
""",
"faq": [
    ("What is the best area to stay in Niseko?", "Grand Hirafu for a first trip; Hanazono or Niseko Village for ski-in, ski-out; Kutchan for value."),
],
"sources": [SRC_NISEKO_HOME],
"related": ["/ski/niseko/", "/ski/new-chitose-to-niseko/", "/ski/best-ski-resorts-hokkaido/"],
},
{
"path": "/plan/travel-insurance/",
"title": "Travel Insurance for Hokkaido and Ski Trips to Japan: What to Check",
"h1": "Travel insurance for Hokkaido",
"kicker": "Plan your trip",
"description": "Travel insurance for Hokkaido: why visitors need medical cover in Japan, what ski and off-piste cover to look for, backcountry rescue costs, and the main options side by side.",
"lead": "Japan strongly recommends that every visitor has travel insurance, because you pay the full cost of any treatment yourself. For Hokkaido, check the skiing rules first: many policies cover marked runs but not off-piste, and a rescue in Niseko's backcountry costs at least &yen;100,000.",
"checked": "2026-12-21",
"facts": [
    ("Required", "No, but strongly recommended"),
    ("Check first", "Off-piste and backcountry skiing"),
    ("Niseko backcountry rescue", "From &yen;100,000"),
    ("Ambulance", "Call 119"),
],
"body": """
<h2 id="why">Why you need it in Japan</h2>
<p>Medical care in Japan is very good but can be expensive, and Japan's national health insurance doesn't cover visitors. Since 2021, foreigners with unpaid medical bills in Japan may be refused entry on a later trip.</p>
<h2 id="skiing">Skiing and snowboarding cover</h2>
<p>Most skiers come to Hokkaido for powder, and that is where policies differ most.</p>
<ul>
<li><b>Marked runs:</b> usually covered, but confirm that skiing and snowboarding are on the policy's list.</li>
<li><b>Off-piste and backcountry:</b> often excluded. Neither SafetyWing's Nomad Insurance Essential nor Genki Traveler covers off-piste skiing, and SafetyWing's adventure sports add-on doesn't change that. If you plan to use <a href="/ski/niseko-backcountry-gates/">Niseko's gates</a> or ski <a href="/ski/asahidake/">Asahidake</a>, look for a specialist ski policy that names off-piste or backcountry skiing.</li>
<li><b>Search and rescue:</b> a separate cost from medical treatment. Niseko charges at least &yen;100,000 for search and rescue in the backcountry, and SafetyWing excludes it.</li>
</ul>
<h2 id="what">What else to look for</h2>
<ul>
<li><b>Cashless treatment,</b> where the insurer pays the hospital directly. Otherwise you may have to pay up front, and some clinics don't take credit cards.</li>
<li><b>Delays and cancellation:</b> winter storms regularly disrupt flights at New Chitose. Travel medical plans may cover only a little of this, so check if you've prepaid a ski package. See <a href="/plan/getting-there/">getting to Hokkaido</a> for flight disruption cover.</li>
<li><b>Ski gear and rentals:</b> check the limits for lost or damaged equipment.</li>
<li><b>Your credit card:</b> some include travel insurance, so see what you already have.</li>
</ul>
<h2 id="options">Insurance options compared</h2>
<p>The first two are for trips. The last two are for people moving to Japan or staying long term.</p>
""" + insurance_table("moving to Japan") + """
<p>Read the full policy wording before you buy, especially the sports, age and pre-existing condition rules.</p>
<h2 id="when">When to buy</h2>
<p>Buy when you book, so that any cancellation cover starts early. If you're already in Japan, the national tourism organization lists policies you can buy after arrival.</p>
""",
"faq": [
    ("Do I need travel insurance to visit Hokkaido?", "It isn't mandatory, but Japan strongly recommends it. Visitors pay the full cost of medical treatment themselves."),
    ("Does travel insurance cover off-piste skiing in Niseko?", "Often not. SafetyWing's Nomad Insurance Essential and Genki Traveler both exclude off-piste skiing, so look for a specialist ski policy if you plan to leave the marked runs."),
    ("How much does a backcountry rescue cost in Niseko?", "At least &yen;100,000, according to the official Niseko Rules."),
],
"sources": [("JNTO: travel insurance (official)", "https://www.japan.travel/en/plan/travel-insurance-in-japan/"), ("Niseko United: Niseko Rules", "https://www.niseko.ne.jp/en/niseko-rules/"), ("SafetyWing: Nomad Insurance policy wording", "https://safetywing.com/nomad-insurance/policy"), ("Genki: what Genki Traveler covers", "https://help.genki.world/en/articles/10769959-what-is-covered-by-genki-traveler"), ("Genki: sports cover", "https://help.genki.world/en/articles/10770036-sports-with-genki-traveler")],
"related": ["/ski/planning-a-ski-trip/", "/ski/niseko-backcountry-gates/", "/plan/getting-there/"],
},
]

from mail_vpn import add_mail_vpn  # noqa: E402
PAGES = add_mail_vpn(PAGES)

for _p in PAGES:
    _p["body"] = _p["body"].replace("{AFF}", AFF)
