"""Second batch of guides for HokkaidoVisitorGuide.com (checked 29 November 2026)."""
from content import AFF, CHECKED, gyg, viator, tours

KLOOK_SAPPORO = f'<!-- TP hvg-sapporo-klook --><a href="https://klook.tpx.lu/3wZUQAib" {AFF}>Sapporo tours and tickets on Klook</a>'
KLOOK_FURANO = f'<!-- TP hvg-furano-klook --><a href="https://klook.tpx.lu/EYou785R" {AFF}>Furano and Biei tours on Klook</a>'
RAILPASS = f'<!-- TP hvg-getting-around-klook-railpass --><a href="https://klook.tpx.lu/Ikz8E4LD" {AFF}>Hokkaido Rail Pass on Klook</a>'
from urllib.parse import quote as _q

# Travelpayouts full links (project Hokkaidovisitorguide, trs 608666). tracking.py sets
# sub_id to hvg-<page>-<brand> at build time. Brand: (campaign_id, p).
TP_FULL = {"qeeq": (172, 4845), "economybookings": (10, 2018), "saily": (629, 8979), "yesim": (224, 5998),
           "radicalstorage": (209, 5867), "welcomepickups": (627, 8919)}


def tpf(brand, url, label):
    c, p = TP_FULL[brand]
    return (f'<a href="https://tp.media/r?campaign_id={c}&marker=796656&p={p}&trs=608666'
            f'&u={_q(url, safe="")}" {AFF}>{label}</a>')


CARS_MORE = (f' &middot; {tpf("qeeq", "https://www.qeeq.com/", "on QEEQ")}'
             f' &middot; {tpf("economybookings", "https://www.economybookings.com/", "on EconomyBookings")}')
ESIM_MORE = (f' &middot; {tpf("saily", "https://saily.com/esim-japan/", "on Saily")}'
             f' &middot; {tpf("yesim", "https://yesim.app/", "on Yesim")}')
CARS = f'<a href="https://www.discovercars.com/japan?a_aid=panamaexpatlife&amp;data1=hokkaidovisitorguide" {AFF}>Compare car rental in Hokkaido on Discover Cars</a>' + CARS_MORE
ESIM = f'<!-- TP hvg-plan-airalo --><a href="https://airalo.tpx.lu/XH5IR2ud" {AFF}>Japan eSIMs on Airalo</a>' + ESIM_MORE

SRC_NISEKO_RULES = ("Niseko United: Niseko Rules", "https://www.niseko.ne.jp/en/niseko/niseko-rules/")
SRC_NISEKO_BC = ("Niseko United: the backcountry system explained", "https://niseko.ne.jp/en/news/nisekos-backcountry-system-explained")
SRC_ASAHIDAKE = ("Asahidake Ropeway (official)", "https://www.asahidake.hokkaido.jp/")
SRC_ZOO = ("Asahiyama Zoo (Asahikawa City)", "https://www.city.asahikawa.hokkaido.jp/asahiyamazoo/")
SRC_TOYA = ("Toyako Onsen Tourist Association: fireworks", "https://www.laketoya.com/en/event/fireworks")
SRC_TOYA_W = ("Toyako Onsen Tourist Association: winter fireworks", "https://www.laketoya.com/en/event/winterfireworks")
SRC_GOKO = ("Shiretoko Goko Lakes (official)", "https://www.goko.go.jp/multilingual_eng/")
SRC_NOBORI = ("Noboribetsu Tourist Association", "https://noboribetsu-spa.jp/en/")
SRC_JNTO_CAR = ("Japan National Tourism Organization: renting a car", "https://www.japan.travel/en/plan/getting-around/cars/")
SRC_MPD_IDP = ("Tokyo Metropolitan Police: valid international driving permits (PDF)", "https://www.keishicho.metro.tokyo.lg.jp/multilingual/english/traffic_safety/drivers_licenses/index.files/kokusaimenkyo_english.pdf")
SRC_JMA = ("Japan Meteorological Agency: climate statistics", "https://www.data.jma.go.jp/stats/etrn/index.php")
SRC_SAPPORO_WINTER = ("Sapporo Travel: winter in Sapporo", "https://www.sapporo.travel/en/spot/feature/winter/")
SRC_EVENTS = ("Sapporo Travel: event list", "https://www.sapporo.travel/en/event/event-list/")

PAGES2 = [
{
"path": "/ski/niseko-backcountry-gates/",
"title": "Niseko Backcountry Gates and the Niseko Rules: What You Need to Know",
"h1": "Niseko's backcountry gates and the Niseko Rules",
"kicker": "Skiing",
"description": "How Niseko's backcountry gate system works, the Niseko Rules, the daily avalanche report, the gear you need and why you should go with a guide.",
"lead": "Niseko lets skiers leave the resort into the backcountry, but only through its official gates, and only when they are open. Ducking a boundary rope is banned, rescues outside the boundary are charged, and the daily Niseko Avalanche Information is the official word on conditions. Carry a beacon, probe and shovel, and go with a guide unless you know the terrain.",
"checked": CHECKED,
"facts": [
    ("Gates", "11 across Niseko United and Moiwa"),
    ("Closed gate", "No backcountry access"),
    ("Daily report", "Niseko Avalanche Information"),
    ("Gear", "Helmet, beacon, probe, shovel"),
],
"body": """
<h2 id="why">Why the rules exist</h2>
<p>Niseko once had more fatal avalanche accidents than anywhere else in Japan. Rather than ban off-piste skiing, the resorts and local bodies created the Niseko Rules and a system of gates, first installed in 1999, that give controlled access to the backcountry when conditions allow.</p>
<h2 id="rules">The Niseko Rules</h2>
<ul>
<li>Always use a gate to enter the backcountry.</li>
<li>Never duck a boundary rope. Off-limits areas are no entry at all times.</li>
<li>Wear a helmet and carry an avalanche beacon in the backcountry; a probe and shovel are very highly recommended.</li>
<li>When a gate is closed, backcountry skiing from it is prohibited.</li>
<li>The daily Niseko Avalanche Information is the official information for the rules.</li>
<li>Search and rescue outside the resort boundary is charged, and patrol instructions must be obeyed.</li>
</ul>
<h2 id="report">The daily avalanche report</h2>
<p>Local experts update the Niseko Avalanche Information every morning, and it is posted online and at the gates. Read it before you go, and remember that once you pass through a gate you have left the resort and are responsible for yourself.</p>
<h2 id="guide">Go with a guide</h2>
<p>Unless you know the terrain and have avalanche training, book a guide. They know which gates are open, where the snow is safe and how to get back to the lifts.</p>
<p>Many travel policies exclude off-piste skiing and rescue, so check yours first: see <a href="/plan/travel-insurance/">travel insurance for Hokkaido</a>.</p>
""" + tours("Niseko backcountry", "Niseko guided backcountry") + """
<p>See <a href="/ski/niseko/">skiing in Niseko</a> for passes and the four areas.</p>
""",
"faq": [
    ("Can you ski off-piste in Niseko?", "Yes, through the official backcountry gates when they are open, following the Niseko Rules."),
    ("What happens if you duck a rope in Niseko?", "It breaks the Niseko Rules; violators can lose their lift pass, and rescue outside the boundary is charged."),
],
"sources": [SRC_NISEKO_RULES, SRC_NISEKO_BC],
"related": ["/ski/niseko/", "/ski/asahidake/", "/ski/best-ski-resorts-hokkaido/"],
},
{
"path": "/ski/asahidake/",
"title": "Asahidake Skiing: Ropeway Fares, Powder and Getting There",
"h1": "Skiing Asahidake, Hokkaido's highest mountain",
"kicker": "Skiing",
"description": "Asahidake in the Daisetsuzan mountains: ropeway-served powder skiing on Hokkaido's highest peak, winter ropeway fares and how to get there from Asahikawa.",
"lead": "Asahidake is Hokkaido's highest mountain, and its ropeway carries skiers from Asahidake Onsen to about 1,600 metres. There are no groomed runs to speak of: this is cold, deep powder and tree skiing for strong skiers, often in poor visibility. A return ropeway ticket costs &yen;2,800 in the regular season (1 November to 31 May).",
"checked": CHECKED,
"facts": [
    ("Ropeway return", "&yen;2,800 adult, 1 Nov to 31 May"),
    ("One way", "&yen;1,700 adult"),
    ("Top station", "About 1,600 m"),
    ("Best for", "Advanced powder skiers"),
],
"body": """
<h2 id="skiing">What the skiing is like</h2>
<p>The ropeway climbs from Asahidake Onsen to Sugatami station at about 1,600 metres. From there, skiers take long runs back through the trees. Because it is high and inland, the snow stays very cold and light, but storms bring low visibility and some routes involve traversing. It suits strong skiers, ideally with a guide.</p>
<h2 id="fares">Ropeway fares</h2>
<div class="table-wrap"><table><thead><tr><th>Ticket</th><th>Regular season (1 Nov to 31 May)</th><th>Peak season (1 Jun to 31 Oct)</th></tr></thead><tbody>
<tr><td>Adult return</td><td>&yen;2,800</td><td>&yen;3,500</td></tr>
<tr><td>Adult one way</td><td>&yen;1,700</td><td>&yen;2,200</td></tr>
<tr><td>Elementary pupil return</td><td>&yen;1,750</td><td>&yen;1,750</td></tr></tbody></table></div>
<p>Operating hours change through the year; check the ropeway's site on the day.</p>
<h2 id="getting-there">Getting there</h2>
<p>Asahidake Onsen is about an hour by bus from Asahikawa Airport. Many skiers base themselves in Asahikawa and combine Asahidake with Kamui Ski Links and Furano. In summer the ropeway is the start of hikes in Daisetsuzan National Park.</p>
""" + tours("Asahidake", "Asahidake tours"),
"faq": [
    ("Is Asahidake good for beginners?", "No. It is ungroomed backcountry-style terrain for advanced skiers, ideally with a guide."),
    ("How much is the Asahidake ropeway in winter?", "&yen;2,800 return or &yen;1,700 one way for adults, from 1 November to 31 May."),
],
"sources": [SRC_ASAHIDAKE],
"related": ["/destinations/asahikawa/", "/ski/furano/", "/ski/niseko-backcountry-gates/"],
},
{
"path": "/ski/planning-a-ski-trip/",
"title": "Planning a Hokkaido Ski Trip: Passes, Rentals, Lessons and Budget",
"h1": "How to plan a Hokkaido ski trip",
"kicker": "Skiing",
"description": "A step-by-step plan for a Hokkaido ski trip: when to go, choosing a resort, lift passes, rentals, lessons, airport transfers and what to book first.",
"lead": "Book in this order: flights and accommodation first (peak weeks sell out a year ahead), then airport transfers, then ski school if you need it, then lift passes and rentals. Pick your resort by what your group needs, not by fame: Niseko for variety and nightlife, Rusutsu or Kiroro for quieter powder, Furano for a real town.",
"checked": CHECKED,
"facts": [
    ("Best snow", "Late December to February"),
    ("Book first", "Accommodation and flights"),
    ("Busiest", "Christmas, New Year, Chinese New Year"),
    ("Main airport", "New Chitose (CTS)"),
],
"body": """
<h2 id="when">1. Choose your dates</h2>
<p>January and February have the most reliable powder. Early December and late March are cheaper but less certain. Avoid the New Year week and Chinese New Year if you want space on the hill. See <a href="/ski/ski-season-dates/">2026-27 season dates</a>.</p>
<h2 id="resort">2. Choose your resort</h2>
<p>Compare them in <a href="/ski/best-ski-resorts-hokkaido/">the best Hokkaido ski resorts</a>. Mixed-ability groups and first-timers usually do best in Niseko or Rusutsu; strong skiers after deep snow look at Kiroro, Furano and Asahidake.</p>
<h2 id="book">3. Book accommodation and flights</h2>
<p>Peak weeks book out early. Check whether your accommodation has a shuttle to the lifts and whether it includes breakfast. Then fly into New Chitose: <a href="/plan/getting-there/">how to get to Hokkaido</a>.</p>
<h2 id="transfer">4. Book the airport transfer</h2>
<p>Most resort buses need a reservation. See <a href="/ski/new-chitose-to-niseko/">New Chitose to Niseko</a> for bus and private transfer options.</p>
<p>Sort out <a href="/plan/travel-insurance/">travel insurance</a> now too, and check that it covers the kind of skiing you plan to do. <a href="https://genki.world/products/traveler?with=panamaexpatlife" rel="sponsored nofollow noopener" target="_blank">Genki Traveler</a> covers resort skiing but not off-piste.</p>
<p>Staying for the whole season? Sort out <a href="/plan/getting-your-mail/">your mail</a> before you leave home.</p>
<h2 id="lessons">5. Lessons, rentals and passes</h2>
<p>Ski schools teaching in English fill up first in peak weeks. Rentals and lift passes can usually be bought on arrival, but online passes are often cheaper, and multi-day packages can be pre-booked.</p>
""" + tours("Niseko ski rental", "Ski rental and lessons") + """
<h2 id="data">6. Stay connected</h2>
<p>A Japan eSIM lets you check lift status, bus times and the avalanche report on the hill. <span class="book">""" + ESIM + """</span></p>
""",
"faq": [
    ("How far ahead should I book a Hokkaido ski trip?", "For Christmas, New Year or Chinese New Year, many skiers book accommodation a year ahead; for January and February, several months ahead."),
    ("Can I rent skis in Hokkaido?", "Yes. All the main resorts have rental shops, and many can be pre-booked online."),
],
"sources": [("Niseko United (official)", "https://www.niseko.ne.jp/en/")],
"related": ["/ski/best-ski-resorts-hokkaido/", "/ski/new-chitose-to-niseko/", "/plan/what-to-pack-for-winter/"],
},
{
"path": "/destinations/asahikawa/",
"title": "Asahikawa and Asahiyama Zoo: Penguin Walk, Hours and Getting There",
"h1": "Asahikawa and the Asahiyama Zoo penguin walk",
"kicker": "Destinations",
"description": "Asahikawa, Hokkaido's second city: Asahiyama Zoo's winter penguin walk, 2026-27 opening hours, admission, ramen, and access to Asahidake and Biei.",
"lead": "Asahikawa is Hokkaido's second-largest city and home to Asahiyama Zoo, famous for its winter penguin walk. The zoo's winter season runs from 11 November 2026 to 7 April 2027, open 10:30 to 15:30, closed 30 December to 1 January. The penguin walk itself needs snow and usually starts in late December. Children aged 15 and under get in free.",
"checked": CHECKED,
"facts": [
    ("Winter season", "11 Nov 2026 to 7 Apr 2027"),
    ("Winter hours", "10:30 to 15:30 (last entry 15:00)"),
    ("Closed", "30 Dec to 1 Jan"),
    ("Children 15 and under", "Free"),
],
"body": """
<h2 id="zoo">Asahiyama Zoo</h2>
<p>The zoo is known for exhibits that let you see animals as they naturally move: penguins swimming overhead in a tunnel, polar bears diving, seals in a vertical tube. In winter, king penguins are walked along a path through the snow, usually from late December when there is enough snow. Arrive early for the walk and stand along the route 20 to 30 minutes before it starts.</p>
<h2 id="hours">Opening hours and prices</h2>
<p>The 2026-27 winter season runs from 11 November 2026 to 7 April 2027, from 10:30 to 15:30 (last entry 15:00). The zoo is closed from 4 to 10 November 2026 and from 30 December 2026 to 1 January 2027. Admission is free for children aged 15 and under. The zoo has announced that the standard adult ticket will become &yen;1,400 from 29 April 2027; check the official site for the price on your date.</p>
""" + tours("Asahiyama Zoo", "Asahiyama Zoo tours from Sapporo") + """
<h2 id="city">Asahikawa city</h2>
<p>Asahikawa is known for its soy-sauce ramen and makes a practical base for <a href="/ski/asahidake/">Asahidake</a>, Kamui Ski Links, <a href="/destinations/furano-and-biei/">Biei and Furano</a>. Limited express trains run from Sapporo, covered by the <a href="/plan/getting-around/">Hokkaido Rail Pass</a>, and Asahikawa has its own airport.</p>
""",
"faq": [
    ("When is the Asahiyama Zoo penguin walk?", "In winter when there is snow, usually from late December into March."),
    ("Is Asahiyama Zoo open in winter?", "Yes, from 11 November 2026 to 7 April 2027, 10:30 to 15:30, except 30 December to 1 January."),
],
"sources": [SRC_ZOO],
"related": ["/ski/asahidake/", "/destinations/furano-and-biei/", "/plan/getting-around/"],
},
{
"path": "/destinations/noboribetsu/",
"title": "Noboribetsu Onsen: Hell Valley, Day Baths and Getting There from Sapporo",
"h1": "Noboribetsu Onsen and Hell Valley",
"kicker": "Destinations",
"description": "Noboribetsu, Hokkaido's best-known hot spring town: Jigokudani (Hell Valley), day-use baths, the Oyunuma footbath and buses from Sapporo.",
"lead": "Noboribetsu Onsen is Hokkaido's best-known hot spring town, built around Jigokudani (Hell Valley), a steaming volcanic crater you can walk through free. Several hotels sell day-use baths, the largest being Dai-ichi Takimotokan. A direct Donan Bus runs from Sapporo in about two hours, or take the train to Noboribetsu Station and a local bus.",
"checked": CHECKED,
"facts": [
    ("From Sapporo", "Direct bus, about 100 to 140 min"),
    ("Jigokudani", "Free to walk"),
    ("Best for", "Onsen, a night in a ryokan"),
    ("Combine with", "Lake Toya"),
],
"body": """
<h2 id="jigokudani">Jigokudani (Hell Valley)</h2>
<p>Boardwalks lead through a crater of sulphur vents and bubbling pools just above the town. A short walk further, the Oyunuma River has a natural hot footbath in the forest.</p>
<h2 id="baths">Day-use baths</h2>
<p>Several hotels let non-guests use their baths for a fee, typically between about &yen;1,200 and &yen;2,500 for an adult. Dai-ichi Takimotokan, founded in 1858, has dozens of baths fed by different spring waters. Read <a href="/things-to-do/onsen-etiquette/">onsen etiquette</a> before you go.</p>
<h2 id="getting-there">Getting there</h2>
<p>Donan Bus runs direct buses between Sapporo Station and Noboribetsu Onsen, taking about 100 to 140 minutes. By train, take a limited express to JR Noboribetsu Station, then a local bus up to the onsen town. Buses also run from New Chitose Airport.</p>
""" + tours("Noboribetsu", "Noboribetsu day trips") + """
<p class="book">""" + KLOOK_SAPPORO + """</p>
""",
"faq": [
    ("Can you do Noboribetsu as a day trip from Sapporo?", "Yes, though it is tight; staying a night in a ryokan is more relaxed."),
    ("Is Jigokudani free?", "Yes, the boardwalks are free to walk."),
],
"sources": [SRC_NOBORI],
"related": ["/destinations/lake-toya/", "/things-to-do/onsen-etiquette/", "/destinations/sapporo/"],
},
{
"path": "/destinations/lake-toya/",
"title": "Lake Toya: Nightly Fireworks, Showa Shinzan and Onsen",
"h1": "Lake Toya: fireworks, volcanoes and hot springs",
"kicker": "Destinations",
"description": "Lake Toya: the nightly Long-Run Fireworks from late April to October, winter fireworks, Showa Shinzan, Mount Usu and the lakeside onsen town.",
"lead": "Lake Toya is a round caldera lake south-west of Sapporo, with an onsen town on its southern shore. From 28 April to 31 October 2026, fireworks were launched over the lake every night at 20:45 for about 20 minutes, and a shorter winter fireworks show runs in early February. Nearby, Showa Shinzan is a volcano that rose out of farmland in the 1940s.",
"checked": CHECKED,
"facts": [
    ("Summer fireworks", "Nightly 28 Apr to 31 Oct (2026)"),
    ("Start time", "20:45, about 20 min"),
    ("Winter fireworks", "Early February, about 8 min"),
    ("From JR Toya Station", "About 20 min by bus"),
],
"body": """
<h2 id="fireworks">The fireworks</h2>
<p>The Long-Run Fireworks Festival is launched from boats on the lake every night through the season, weather permitting, from 20:45 for about 20 minutes. The 2026 season ran from 28 April to 31 October; the 2027 dates had not been announced when we checked. In winter, the Toyako Onsen Winter Fireworks give a shorter show from the dock in early February.</p>
<h2 id="volcanoes">Volcanoes</h2>
<p>Showa Shinzan grew out of a wheat field during eruptions between 1943 and 1945. The Usuzan Ropeway climbs Mount Usu next to it for views over the lake.</p>
<h2 id="getting-there">Getting there</h2>
<p>Take the limited express to JR Toya Station, then a bus of about 20 minutes to Toyako Onsen. Lake Toya pairs well with <a href="/destinations/noboribetsu/">Noboribetsu</a>, and Rusutsu and Niseko are not far away by road.</p>
""" + tours("Lake Toya", "Lake Toya tours"),
"faq": [
    ("When are the Lake Toya fireworks?", "Every night from late April to the end of October at 20:45, weather permitting; there is also a short winter show in early February."),
],
"sources": [SRC_TOYA, SRC_TOYA_W],
"related": ["/destinations/noboribetsu/", "/ski/rusutsu/", "/plan/getting-around/"],
},
{
"path": "/destinations/shiretoko/",
"title": "Shiretoko Five Lakes: Boardwalk, Bear Rules and When to Go",
"h1": "Shiretoko and the Five Lakes",
"kicker": "Destinations",
"description": "Shiretoko, Hokkaido's World Heritage peninsula: the free elevated boardwalk at the Five Lakes, ground-trail rules and fees for bear season, and getting there.",
"lead": "Shiretoko is a wild, World Heritage-listed peninsula in Hokkaido's far north-east. Its Five Lakes have a free 800-metre elevated boardwalk, fenced against brown bears, while the ground trail around all five lakes has seasonal rules: a short paid lecture in spring and autumn, and guided tours only in the peak bear season. The road to the lakes closes from late November to late April.",
"checked": CHECKED,
"facts": [
    ("Boardwalk", "800 m, free, fenced against bears"),
    ("Ground trail", "About 3 km around all five lakes"),
    ("Road to the lakes", "Closed late Nov to late Apr"),
    ("Base", "Utoro"),
],
"body": """
<h2 id="lakes">The Five Lakes</h2>
<p>The elevated wooden boardwalk runs about 800 metres from the car park to the first lake, with views of the Shiretoko mountains. It is free and fenced with an electric fence so bears cannot get on. The ground trail loops past all five lakes through forest.</p>
<h2 id="rules">Ground trail rules</h2>
<p>In 2026 the ground trail season ran from 20 April to 8 November. In spring (to 9 May) and from 1 August, walkers paid &yen;450 for a short bear-safety lecture before entering. From 10 May to 31 July, the main brown bear season, the ground trail was open only on tours with a certified guide. Check the official site for the 2027 periods.</p>
<h2 id="getting-there">Getting there</h2>
<p>Utoro is the base town; the lakes are about 14 km (20 minutes) away by road. Buses run in season from Utoro and from Shiretoko-Shari Station. Most visitors drive: see <a href="/plan/driving-in-hokkaido/">driving in Hokkaido</a>. In winter, nearby Abashiri is the place for <a href="/things-to-do/drift-ice/">drift ice</a>.</p>
""" + tours("Shiretoko", "Shiretoko tours and cruises"),
"faq": [
    ("Is the Shiretoko Five Lakes boardwalk free?", "Yes, the elevated boardwalk is free."),
    ("Can you visit Shiretoko Five Lakes in winter?", "The road closes from late November to late April, so access is limited to guided winter tours."),
],
"sources": [SRC_GOKO],
"related": ["/things-to-do/drift-ice/", "/plan/driving-in-hokkaido/", "/plan/best-time-to-visit/"],
},
{
"path": "/plan/weather/",
"title": "Hokkaido Weather by Month: Temperatures, Snow and What to Expect",
"h1": "Hokkaido weather, month by month",
"kicker": "Plan your trip",
"description": "What Hokkaido's weather is like through the year: winter temperatures and snowfall in Sapporo, cool summers, and how the east differs from the west.",
"lead": "Hokkaido has cold, snowy winters and cool summers. In Sapporo, January and February highs sit just below freezing and nights drop to around -7 to -10&deg;C, with snow on most days; the city averages several metres of snow a season. Summers are mild, with July and August the warmest months. The inland and the east are colder than Sapporo in winter.",
"checked": CHECKED,
"facts": [
    ("Coldest months", "January and February"),
    ("Sapporo, Jan", "Highs about -2&deg;C, lows about -8&deg;C"),
    ("Snow season", "Roughly November to April"),
    ("Warmest", "July and August"),
],
"body": """
<h2 id="winter">Winter (December to March)</h2>
<p>Winter is long. Sapporo's daytime temperatures in January and February usually stay at or just below freezing, nights fall to around -7 to -10&deg;C, and it snows on most days. Inland areas such as Furano, Asahikawa and Asahidake are colder still, which is why their snow is so dry. The Sea of Okhotsk coast around Abashiri is cold enough for drift ice.</p>
<h2 id="spring">Spring (April to June)</h2>
<p>Snow melts through April in the cities, later in the mountains. Cherry blossom arrives in late April to May. June is fresh and green, without the rainy season that hits the rest of Japan.</p>
<h2 id="summer">Summer (July and August)</h2>
<p>Warm, not hot: this is why Japanese visitors come here to escape the heat. August is the wettest month in Sapporo.</p>
<h2 id="autumn">Autumn (September to November)</h2>
<p>Crisp and clear, with autumn colour from mid September in the mountains to late October in Sapporo. The first snow on the peaks around Sapporo often comes in October.</p>
<p>Plan your clothing with <a href="/plan/what-to-pack-for-winter/">what to pack for winter</a>, and your timing with <a href="/plan/best-time-to-visit/">the best time to visit</a>.</p>
""",
"faq": [
    ("How cold is Hokkaido in January?", "In Sapporo, highs are around -2&deg;C and lows around -8&deg;C; inland is colder."),
    ("Does Hokkaido have a rainy season?", "Not the June rainy season that most of Japan has."),
],
"sources": [SRC_JMA, SRC_SAPPORO_WINTER],
"related": ["/plan/best-time-to-visit/", "/plan/what-to-pack-for-winter/", "/ski/ski-season-dates/", "/plan/sapporo-weather/"],
},
{
"path": "/plan/driving-in-hokkaido/",
"title": "Driving in Hokkaido: International Driving Permit, Winter Roads and Car Rental",
"h1": "Driving in Hokkaido",
"kicker": "Plan your trip",
"description": "What you need to drive in Hokkaido: a 1949 Geneva Convention International Driving Permit, winter tyres, road rules, and tips for snow and ice.",
"lead": "To rent a car in Japan you need your home licence plus an International Driving Permit issued under the 1949 Geneva Convention, obtained before you leave home. A few countries, including Germany, France, Switzerland, Belgium, Monaco and Taiwan, use an official Japanese translation instead. Japan drives on the left, and in winter rental cars come with snow tyres, but roads can be icy for months.",
"checked": CHECKED,
"facts": [
    ("Permit", "1949 Geneva Convention IDP"),
    ("Not valid", "1968 Vienna Convention IDPs"),
    ("Side of road", "Left"),
    ("Roadside help (JAF)", "#8139 from a mobile"),
],
"body": """
<h2 id="licence">Licence and permit</h2>
<p>Japan recognises only International Driving Permits issued under the 1949 Geneva Convention, in the booklet format; permits under other conventions, including the 1968 Vienna Convention, are not valid. Get it from your national automobile association before you travel, and carry it with your home licence. Drivers from Germany, France, Switzerland, Belgium, Monaco and Taiwan need an official Japanese translation of their licence instead.</p>
<h2 id="winter">Winter driving</h2>
<p>From November to March, expect snow-covered and icy roads, especially black ice early and late in the day. Drive slowly, brake gently and leave long gaps. Ask for a four-wheel-drive car if you are heading into the countryside, and check road closures before crossing mountain passes. If you have never driven on snow, take buses to the ski resorts instead.</p>
<h2 id="rental">Renting a car</h2>
<p>Book early for the ski season and summer holidays. Ask for an ETC card for expressway tolls and an English-language navigation system, and keep the tank topped up in rural areas where fuel stations close early.</p>
<p class="book">""" + CARS + """</p>
""",
"faq": [
    ("Can I drive in Japan with a US or Canadian licence?", "Only with a 1949 Geneva Convention International Driving Permit from your home country, carried with your licence."),
    ("Do rental cars in Hokkaido have winter tyres?", "Yes, in winter rental cars normally come with snow tyres."),
],
"sources": [SRC_MPD_IDP, SRC_JNTO_CAR],
"related": ["/plan/getting-around/", "/destinations/shiretoko/", "/plan/weather/", "/plan/renting-a-car/"],
},
{
"path": "/plan/what-to-pack-for-winter/",
"title": "What to Pack for Hokkaido in Winter: Clothing for the Snow and the City",
"h1": "What to pack for Hokkaido in winter",
"kicker": "Plan your trip",
"description": "A practical winter packing list for Hokkaido: layers, boots with grip, gloves and hats, ski gear, and what you can buy or rent when you arrive.",
"lead": "Pack layers rather than one huge coat: a thermal base layer, a warm mid layer and a windproof, waterproof outer layer. Boots with real grip matter more than anything, because Sapporo's pavements are icy for months. Add a warm hat, gloves, a neck warmer and lip balm. Indoors is heated, so you will be taking layers off often.",
"checked": CHECKED,
"facts": [
    ("Most important", "Boots with grip"),
    ("System", "Base, mid and outer layers"),
    ("Small extras", "Ice grips, heat packs, lip balm"),
    ("Can buy there", "Heat packs, thermals, ice grips"),
],
"body": """
<h2 id="clothing">Clothing</h2>
<ul>
<li>Thermal base layers (top and leggings).</li>
<li>A fleece or light down mid layer.</li>
<li>A windproof, waterproof jacket and, for the snow, waterproof trousers.</li>
<li>Warm hat, gloves or mittens, and a neck warmer or scarf.</li>
<li>Warm socks, plus spares.</li>
</ul>
<h2 id="feet">Footwear</h2>
<p>Choose insulated, waterproof boots with deep treads. Slip-on ice grips for your soles are sold cheaply in Sapporo shops and convenience stores, and are worth having for the Snow Festival.</p>
<h2 id="ski">For skiing</h2>
<p>Ski jackets and trousers, goggles, a helmet and gloves. Skis, boards, boots and even clothing can be rented at the resorts if you would rather travel light.</p>
<h2 id="other">Other useful things</h2>
<p>Disposable heat packs (kairo, sold everywhere), lip balm and moisturiser for the dry air, sunglasses for the glare off the snow, and a power bank, since phone batteries drain fast in the cold. Set up mobile data before you fly. <span class="book">""" + ESIM + """</span></p>
""",
"faq": [
    ("Do I need snow boots in Sapporo?", "Boots with good grip are strongly recommended; pavements stay icy through winter."),
],
"sources": [SRC_SAPPORO_WINTER],
"related": ["/plan/weather/", "/ski/planning-a-ski-trip/", "/things-to-do/sapporo-snow-festival/"],
},
{
"path": "/plan/hokkaido-winter-itinerary/",
"title": "Hokkaido Winter Itinerary: 7 Days of Snow, Skiing and Festivals",
"h1": "A 7-day Hokkaido winter itinerary",
"kicker": "Plan your trip",
"description": "A week in Hokkaido in winter: Sapporo and Otaru, three days in Niseko, and Asahikawa or Noboribetsu, with transport between each stop.",
"lead": "A good first winter week: two nights in Sapporo (with a day in Otaru), three nights in Niseko for skiing or snowshoeing, then two nights either in Noboribetsu for onsen or in Asahikawa for the zoo and Furano. Time it for early February and you also catch the Snow Festival and the Otaru Snow Light Path.",
"checked": CHECKED,
"facts": [
    ("Days 1-2", "Sapporo and Otaru"),
    ("Days 3-5", "Niseko"),
    ("Days 6-7", "Noboribetsu or Asahikawa"),
    ("Best timing", "Early February for festivals"),
],
"body": """
<h2 id="sapporo">Days 1 and 2: Sapporo and Otaru</h2>
<p>Fly into New Chitose and take the train to <a href="/destinations/sapporo/">Sapporo</a>. Spend the first evening in Susukino. On day 2, take the train to <a href="/destinations/otaru/">Otaru</a> for the canal and sushi. In early February, see the <a href="/things-to-do/sapporo-snow-festival/">Snow Festival</a> at night.</p>
<h2 id="niseko">Days 3 to 5: Niseko</h2>
<p>Take a resort bus to <a href="/ski/niseko/">Niseko</a>. Ski or snowboard for three days, or try snowshoeing and onsen if you don't ski. Stay in Grand Hirafu for restaurants on foot: <a href="/where-to-stay/niseko/">where to stay in Niseko</a>.</p>
<h2 id="end">Days 6 and 7: Noboribetsu or Asahikawa</h2>
<p>For relaxation, go to <a href="/destinations/noboribetsu/">Noboribetsu</a> for Hell Valley and a ryokan night. For wildlife and scenery, go to <a href="/destinations/asahikawa/">Asahikawa</a> for the penguin walk and the snowy fields of Biei. Return to New Chitose for your flight.</p>
<h2 id="okinawa">Add some sun: Okinawa</h2>
<p>Japan's other end makes a good contrast after a week of snow. Okinawa's winters are mild, with whale watching and early cherry blossoms, and Peach flies direct from New Chitose to Naha in about three and a half to four hours. See our sister site's guide to <a href="https://okinawaislandguide.com/plan/okinawa-in-winter/" rel="noopener" target="_blank">Okinawa in winter</a>.</p>
<h2 id="transport">Getting around</h2>
<p>Trains cover Sapporo, Otaru, Noboribetsu and Asahikawa; see <a href="/plan/getting-around/">the Hokkaido Rail Pass</a>. Niseko is easiest by resort bus.</p>
<p class="book">""" + RAILPASS + " &middot; " + KLOOK_SAPPORO + """</p>
""",
"faq": [
    ("Is a week enough for Hokkaido in winter?", "A week covers Sapporo, Otaru, a ski resort and one more area comfortably."),
],
"sources": [("FlightConnections: Sapporo to Okinawa flights", "https://www.flightconnections.com/flights-from-cts-to-oka"), SRC_EVENTS, ("JR Hokkaido: Hokkaido Rail Pass", "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/")],
"related": ["/destinations/sapporo/", "/ski/niseko/", "/destinations/noboribetsu/", "/plan/hokkaido-summer-itinerary/"],
},
{
"path": "/things-to-do/onsen-etiquette/",
"title": "Onsen Etiquette in Hokkaido: How to Use a Japanese Hot Spring",
"h1": "Onsen etiquette: how to use a Japanese hot spring",
"kicker": "Things to do",
"description": "How to use an onsen in Hokkaido: washing first, no swimsuits, towels, tattoos, and where to find hot springs near the ski resorts.",
"lead": "Wash thoroughly at the showers before you get in, bathe without a swimsuit in the single-sex baths, keep your small towel out of the water, and don't swim, splash or stay in so long you feel faint. Many baths still turn away people with tattoos, though some allow them if covered; check before you go.",
"checked": CHECKED,
"facts": [
    ("Before you get in", "Wash and rinse at the showers"),
    ("Swimsuits", "Not worn in most baths"),
    ("Small towel", "Keep it out of the water"),
    ("Tattoos", "Check each bath's policy"),
],
"body": """
<h2 id="steps">Step by step</h2>
<ol>
<li>Take off your shoes at the entrance and go to the right changing room (often marked by colour: red for women, blue for men).</li>
<li>Undress fully and leave your clothes in a basket or locker. Take only the small towel.</li>
<li>Sit at a shower stool and wash your whole body and rinse off all soap.</li>
<li>Get in slowly. Keep your hair and towel out of the water; many people fold the towel on their head.</li>
<li>Drink water afterwards, and don't drink alcohol before a long soak.</li>
</ol>
<h2 id="tattoos">Tattoos</h2>
<p>Policies vary. Some baths refuse anyone with tattoos, some allow small tattoos covered with a patch, and resort towns such as Niseko are generally more relaxed. Private baths (kashikiri) are an easy option.</p>
<h2 id="where">Where to soak</h2>
<p><a href="/destinations/noboribetsu/">Noboribetsu</a> is Hokkaido's best-known onsen town, <a href="/destinations/lake-toya/">Lake Toya</a> has lakeside baths, and most ski areas, including <a href="/ski/niseko/">Niseko</a>, have onsen nearby for after skiing.</p>
""",
"faq": [
    ("Do you wear a swimsuit in an onsen?", "No, not in traditional single-sex baths."),
    ("Can you go in an onsen with tattoos?", "It depends on the bath; check its policy or book a private bath."),
],
"sources": [("Japan National Tourism Organization: onsen", "https://www.japan.travel/en/japans-local-treasures/onsen/"), SRC_NOBORI],
"related": ["/destinations/noboribetsu/", "/destinations/lake-toya/", "/ski/niseko/", "/things-to-do/jozankei-onsen/"],
},
{
"path": "/things-to-do/hokkaido-food/",
"title": "Hokkaido Food: What to Eat in Sapporo, Otaru and Beyond",
"h1": "What to eat in Hokkaido",
"kicker": "Things to do",
"description": "Hokkaido's best food and where to try it: miso ramen, soup curry, Genghis Khan lamb, seafood bowls, crab, dairy and Sapporo beer.",
"lead": "Hokkaido is Japan's larder. Eat miso ramen and soup curry in Sapporo, Genghis Khan grilled lamb, kaisendon seafood bowls at the morning markets, sushi in Otaru, crab in winter, and soft-serve and cheese from the island's dairy farms, all washed down with Sapporo beer.",
"checked": CHECKED,
"facts": [
    ("Sapporo", "Miso ramen, soup curry, Genghis Khan"),
    ("Otaru", "Sushi"),
    ("Hakodate", "Morning-market seafood bowls"),
    ("Asahikawa", "Soy-sauce ramen"),
],
"body": """
<h2 id="ramen">Ramen</h2>
<p>Each city has its style: rich miso ramen in Sapporo, soy-sauce in Asahikawa and light salt ramen in Hakodate.</p>
<h2 id="curry">Soup curry</h2>
<p>A Sapporo invention: a thin, spicy curry broth with big pieces of chicken and vegetables, where you choose the heat level.</p>
<h2 id="lamb">Genghis Khan</h2>
<p>Lamb and vegetables grilled on a dome-shaped pan at your table, best in a smoky Susukino restaurant or at the Sapporo Beer Garden.</p>
<h2 id="seafood">Seafood</h2>
<p>Crab, sea urchin, salmon roe and scallops. Try a kaisendon (seafood rice bowl) at Sapporo's Nijo Market or the <a href="/destinations/hakodate/">Hakodate Morning Market</a>, and sushi in <a href="/destinations/otaru/">Otaru</a>.</p>
<h2 id="dairy">Dairy and sweets</h2>
<p>Hokkaido milk soft-serve, cheese and the famous chocolates and cookies sold as souvenirs at New Chitose Airport.</p>
""" + tours("Sapporo food tour", "Sapporo food tours") + """
<p class="book">""" + KLOOK_SAPPORO + """</p>
""",
"faq": [
    ("What food is Hokkaido famous for?", "Seafood (especially crab), miso ramen, soup curry, Genghis Khan lamb and dairy."),
],
"sources": [("Sapporo Travel (official)", "https://www.sapporo.travel/en/")],
"related": ["/destinations/sapporo/", "/destinations/otaru/", "/destinations/hakodate/", "/things-to-do/sapporo-ramen/", "/things-to-do/nijo-market/"],
},
{
"path": "/things-to-do/winter-festivals/",
"title": "Hokkaido Winter Festivals 2027: Snow Festival, Otaru, Shikotsu and Toya",
"h1": "Hokkaido winter festivals in 2027",
"kicker": "Things to do",
"description": "Hokkaido's winter festivals for 2027: the Sapporo Snow Festival (4 to 11 Feb), Otaru Snow Light Path (6 to 13 Feb), the Chitose-Lake Shikotsu Ice Festival and Lake Toya winter fireworks.",
"lead": "February is festival month. The Sapporo Snow Festival runs from 4 to 11 February 2027 and the Otaru Snow Light Path from 6 to 13 February, so one trip covers both. The Chitose-Lake Shikotsu Ice Festival runs from early to late February, and Lake Toya holds short winter fireworks in early February.",
"checked": CHECKED,
"facts": [
    ("Sapporo Snow Festival", "4 to 11 Feb 2027"),
    ("Otaru Snow Light Path", "6 to 13 Feb 2027"),
    ("Lake Shikotsu Ice Festival", "Early to late Feb 2027"),
    ("Lake Toya", "Winter fireworks, early Feb"),
],
"body": """
<h2 id="sapporo">Sapporo Snow Festival</h2>
<p>Giant snow sculptures at Odori Park, ice sculptures in Susukino and snow play at Tsudome. Free to enter. Full guide: <a href="/things-to-do/sapporo-snow-festival/">Sapporo Snow Festival 2027</a>.</p>
<h2 id="otaru">Otaru Snow Light Path</h2>
<p>Snow lanterns and candles along the canal, the old Temiya railway line and Asarigawa Onsen, from 6 to 13 February 2027. See <a href="/destinations/otaru/">Otaru</a>.</p>
<h2 id="shikotsu">Chitose-Lake Shikotsu Ice Festival</h2>
<p>Ice sculptures and structures made from frozen lake water, lit in colour at night, near Lake Shikotsu hot springs south of Sapporo, from early to late February 2027. It is close to New Chitose Airport.</p>
<h2 id="toya">Lake Toya winter fireworks</h2>
<p>A short fireworks show over the snowy lake in early February. See <a href="/destinations/lake-toya/">Lake Toya</a>.</p>
""" + tours("Hokkaido winter festival", "Winter festival tours") + """
<p class="book">""" + KLOOK_SAPPORO + """</p>
""",
"faq": [
    ("When is the best time to see Hokkaido's winter festivals?", "The first half of February, when the Sapporo Snow Festival and Otaru Snow Light Path overlap."),
],
"sources": [SRC_EVENTS, ("Sapporo Travel: February events", "https://www.sapporo.travel/en/event/event-list/?cssn%5B%5D=m-02"), SRC_TOYA_W],
"related": ["/things-to-do/sapporo-snow-festival/", "/destinations/otaru/", "/plan/hokkaido-winter-itinerary/"],
},
]

for _p in PAGES2:
    _p["body"] = _p["body"].replace("{AFF}", AFF)
