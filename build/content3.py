"""Third batch of guides for HokkaidoVisitorGuide.com (checked 29 November 2026).

Sapporo, airport and planning pages aimed at the largest search demand. Same house rules:
British/Canadian spelling, every price and time sourced on the page, no hotel affiliate links.
"""
from content import AFF, CHECKED, tours
from content2 import KLOOK_SAPPORO, KLOOK_FURANO, RAILPASS, CARS, ESIM, SRC_JMA, SRC_EVENTS, SRC_JNTO_CAR, SRC_MPD_IDP, SRC_GOKO

AVIASALES = f'<!-- TP hvg-getting-there-aviasales --><a href="https://aviasales.tpx.lu/vPBiwPBH" {AFF}>Search flights to Sapporo (New Chitose) on Aviasales</a>'
KIWITAXI = f'<!-- TP hvg-niseko-transfer-kiwitaxi --><a href="https://kiwitaxi.tpx.lu/UEQNRjDI" {AFF}>Book a private airport transfer on Kiwitaxi</a>'
KLOOK_NISEKO = f'<!-- TP hvg-niseko-klook --><a href="https://klook.tpx.lu/8Bpt3Y9j" {AFF}>Niseko buses and lift deals on Klook</a>'


def tp(sub, url, label):
    return f'<!-- TP {sub} --><a href="{url}" {AFF}>{label}</a>'


def book(*links):
    return '<p class="book">' + " &middot; ".join(links) + "</p>"


SRC_JRH_JA = ("JR Hokkaido: Rapid Airport (Japanese)", "https://www.jrhokkaido.co.jp/airport/index.html")
SRC_JRH_AIR_EN = ("JR Hokkaido: New Chitose Airport, Sapporo and Otaru", "https://www.jrhokkaido.co.jp/global/english/travel/airport.html")
SRC_CTS_ROYCE = ("Hokkaido Airports: Royce' Chocolate World", "https://www.hokkaido-airports.com/en/new-chitose/spend/shop/170/")
SRC_CTS = ("New Chitose Airport (official)", "https://www.new-chitose-airport.jp/en/")
SRC_BUS_FARE = ("Tabiris: airport bus fares from 1 April 2026 (Japanese)", "https://tabiris.com/?p=61162")
SRC_BEER = ("Visit Hokkaido: Sapporo Beer Museum", "https://visit-hokkaido.jp/en/spot/detail_10025.html")
SRC_BEER_RES = ("Sapporo Beer Museum: Premium Tour booking", "https://sapporobeer.jp/brewery/s_museum/reservation")
SRC_ODORI = ("Sapporo Travel: Odori Park", "https://www.sapporo.travel/find/nature-and-parks/odori_park/?lang=en")
SRC_SUMMER_EV = ("Sapporo Travel: summer events", "https://www.sapporo.travel/en/event/feature/")
SRC_LILAC = ("Visit Hokkaido: Sapporo Lilac Festival", "https://www.visit-hokkaido.jp/en/event/detail_11056.html")
SRC_NIJO = ("Sapporo Travel: Nijo Market and Curb Market", "https://www.sapporo.travel/choose/keywords/sapporo-nijo-market-curb-market/?lang=en")
SRC_NIJO_JG = ("japan-guide.com: Nijo Market", "https://www.japan-guide.com/e/e5310.html")
SRC_SUSHI = ("Sapporo Travel: locals' guide to conveyor-belt sushi", "https://sapporo.travel/?p=71368")
SRC_TANUKI = ("Visit Hokkaido: Tanukikoji Shopping Street", "https://www.visit-hokkaido.jp/en/spot/detail_10003.html")
SRC_OUTLET = ("Mitsui Outlet Park Sapporo Kitahiroshima", "https://mitsui-shopping-park.com/lalaport/msp-info/en/facilities/mitsui-outlet-park-sapporo-kita-hiroshima")
SRC_OUTLET_BUS = ("LIVE JAPAN: Mitsui Outlet Park buses (May 2026)", "https://livejapan.com/zh-cn/in-hokkaido/in-pref-hokkaido/in-sapporo_chitose/article-a1000683/")
SRC_CLOCK = ("Sapporo Clock Tower (official)", "https://www.sapporoshi-tokeidai.jp/english")
SRC_TVTOWER = ("Domingo: Sapporo TV Tower", "https://domingo.ne.jp/en/spot/804")
SRC_T38 = ("NAVITIME: JR Tower Observation Deck T38", "https://japantravel.navitime.com/ru/area/jp/spot/02301-1501166/")
SRC_MOIWA = ("Domingo: Mt. Moiwa Ropeway (March 2026)", "https://domingo.ne.jp/en/spot/786")
SRC_MOERE = ("Visit Hokkaido: Moerenuma Park", "https://visit-hokkaido.jp/en/spot/detail_10024.html")
SRC_JOZAN = ("Jozankei Tourist Association: access from Sapporo", "https://jozankei.jp/en/?p=4584")
SRC_JOZAN_ASHIYU = ("Jozankei Tourist Association: Futami footbath", "https://jozankei.jp/en/?p=4468")
SRC_TSURUI = ("Kushiro Lake Akan: Tsurui-Ito Tancho Sanctuary", "https://en.kushiro-lakeakan.com/things_to_do/3785")
SRC_WBSJ = ("Wild Bird Society of Japan: Tsurui-Ito Tancho Sanctuary", "https://mobile.wbsj.org/en/tsurui/")
SRC_GRUS = ("Visit Hokkaido: Akan International Crane Center", "https://visit-hokkaido.jp/en/spot/detail_10245.html")
SRC_OZORA_JG = ("japan-guide.com: Kushiro to Sapporo", "https://japan-guide.com/e/e6791.html")
SRC_SAPPORO_TRAVEL = ("Sapporo Travel (official)", "https://www.sapporo.travel/en/")
SRC_RAMEN = ("Sapporo Travel: Ganso Sapporo Ramen Yokocho", "https://www.sapporo.travel/find/foods/ganso-ramen-yokocho/?lang=en")
SRC_RAMEN_VH = ("Visit Hokkaido: Ganso Sapporo Ramen Yokocho", "https://www.visit-hokkaido.jp/en/spot/detail_11224.html")
SRC_NISEKO_HOME = ("Niseko United (official)", "https://www.niseko.ne.jp/en/")
SRC_NISEKO_BOOKLET = ("Niseko United: resort booklet (PDF)", "https://www.niseko.ne.jp/en/booklet.pdf")
SRC_NISEKO_PASS = ("Niseko United: 2026-27 season pass", "https://www.niseko.ne.jp/en/all-mountain-season-pass")
SRC_HANAZONO_TIX = ("Hanazono: lift tickets and age bands", "https://hanazononiseko.com/en/winter/resort/lift-tickets")
SRC_RUSUTSU = ("Rusutsu Resort: winter lift tickets", "https://rusutsu.com/en/winter-lift-tickets/")
SRC_RUSUTSU_KIDS = ("Rusutsu Resort: kids' ski lessons", "https://rusutsu.com/en/kids-ski-lessons/")
SRC_JG_TOKYO = ("japan-guide.com: Tokyo to Sapporo", "https://Japan-guide.com/e/e5306.html")
SRC_HSK = ("Hokkaido Shinkansen (Wikipedia)", "https://en.wikipedia.org/wiki/Hokkaido_Shinkansen")
SRC_HEP = ("NEXCO East: Hokkaido Expressway Pass", "https://en.driveplaza.com/drawari/hokkaido_expass/")
SRC_LAVENDER = ("Furano Tourism Association: lavender bloom", "https://furanotourism.com/en/bigkey/flower/lavender_kaika.php")
SRC_ASAHIDAKE = ("Asahidake Ropeway (official)", "https://www.asahidake.hokkaido.jp/")

PAGES3 = [
# 1 ------------------------------------------------------------------
{
"path": "/plan/new-chitose-airport/",
"title": "New Chitose Airport Guide: Trains to Sapporo, Buses, Food and Things to Do",
"h1": "New Chitose Airport (CTS) guide",
"kicker": "Plan your trip",
"description": "New Chitose Airport explained: the Rapid Airport train to Sapporo (&yen;1,230, from 33 minutes), airport buses, the domestic and international terminals, food, Royce' Chocolate World and the airport onsen.",
"lead": "New Chitose (CTS) is Hokkaido's main airport and sits about 40 kilometres south-east of Sapporo. The JR station is directly under the terminal, and the Rapid Airport train reaches Sapporo Station in as little as 33 minutes for &yen;1,230. The domestic and international terminals are linked by an indoor walkway full of food, shops and family attractions.",
"checked": CHECKED,
"facts": [
    ("Train to Sapporo", "&yen;1,230, fastest 33 min"),
    ("Daytime trains", "6 an hour (9:00 to 16:00)"),
    ("Bus to central Sapporo", "&yen;1,500 since 1 Apr 2026"),
    ("Station", "Basement of the domestic terminal"),
],
"body": """
<h2 id="train">Train to Sapporo and Otaru</h2>
<p>JR Hokkaido's <strong>Airport</strong> trains leave from New Chitose Airport Station, directly below the domestic terminal. Between 9:00 and 16:00 there are six an hour: one Special Rapid (fastest 33 minutes), three Rapid (fastest 37 minutes) and two Semi-Rapid trains (fastest 43 minutes). The adult fare to Sapporo is &yen;1,230. Some trains run through to Otaru, about 73 minutes at best. Reserved seats are in car 4 and cost extra; the other cars are unreserved.</p>
<p>A late Special Rapid leaves the airport at 23:21 for late arrivals, and it leaves on time whether or not flights are delayed.</p>
<h2 id="bus">Airport buses</h2>
<p>Hokkaido Chuo Bus and Hokuto Kotsu run buses to central Sapporo hotels. From 1 April 2026 the adult fare to central Sapporo rose from &yen;1,300 to &yen;1,500, so the train is now cheaper as well as faster. Buses make sense if your hotel is near a bus stop and far from a station, or if you have a lot of luggage. Ski resort buses to Niseko, Rusutsu and Furano also leave from the airport in winter: see <a href="/ski/new-chitose-to-niseko/">New Chitose to Niseko</a>.</p>
""" + book(tp("hvg-airport-kiwitaxi","https://kiwitaxi.tpx.lu/ObCkPlRN","Book a private airport transfer on Kiwitaxi"), tp("hvg-airport-airalo","https://airalo.tpx.lu/1eA3sfAM","Japan eSIMs on Airalo")) + """
<h2 id="terminals">Domestic and international terminals</h2>
<p>The two terminals are joined by a connecting building. Its third floor holds the family attractions, and the domestic terminal has food courts and the main souvenir shops on its second and third floors.</p>
<ul>
<li><strong>Royce' Chocolate World</strong> (3F, connecting path): a small chocolate factory you can watch through glass, plus a shop and bakery. Open 8:00 to 19:00; the factory runs 8:30 to 17:30.</li>
<li><strong>Doraemon Wakuwaku Sky Park</strong> and <strong>Hello Kitty Happy Flight</strong>: play areas and shops on the third floor of the connecting building.</li>
<li><strong>New Chitose Airport Onsen</strong>: a hot spring bath on the fourth floor of the domestic terminal, useful before an early flight.</li>
<li><strong>Souvenirs</strong>: the domestic terminal carries most of the Hokkaido sweet brands, so you can leave gift shopping to the end of the trip.</li>
</ul>
<h2 id="tips">Tips</h2>
<ul>
<li>A Suica, Kitaca or other IC card works on the Airport train. Buy one at the station or add a mobile Suica before you fly.</li>
<li>If you plan to travel widely by train, the <a href="/plan/getting-around/">Hokkaido Rail Pass</a> can start at the airport.</li>
<li>Winter storms can close the runways or the roads to the ski resorts. Leave slack in your schedule in January and February.</li>
</ul>
""",
"faq": [
    ("How do I get from New Chitose Airport to Sapporo?", "Take JR's Rapid Airport train from the station under the domestic terminal. It costs &yen;1,230 and takes 33 to 43 minutes, depending on the train."),
    ("Is the bus or the train cheaper to Sapporo?", "The train. Since 1 April 2026 the airport bus to central Sapporo costs &yen;1,500, against &yen;1,230 for the train."),
    ("Can I spend a long layover at New Chitose Airport?", "Yes. There is an onsen on the fourth floor of the domestic terminal, Royce' Chocolate World, play areas for children, an observation deck in season and plenty of food."),
],
"sources": [SRC_JRH_JA, SRC_JRH_AIR_EN, SRC_BUS_FARE, SRC_CTS_ROYCE, SRC_CTS],
"related": ["/plan/getting-there/", "/destinations/sapporo-station/", "/ski/new-chitose-to-niseko/"],
},
# 2 ------------------------------------------------------------------
{
"path": "/destinations/sapporo-station/",
"title": "Sapporo Station Guide: Trains, JR Tower T38, Shopping and Food",
"h1": "Sapporo Station guide",
"kicker": "Destinations",
"description": "Sapporo Station explained: JR and subway lines, the Airport train, JR Tower Observatory T38, Stellar Place and Daimaru shopping, conveyor-belt sushi and how to walk underground to Odori.",
"lead": "Sapporo Station is the hub of Hokkaido's rail network and the main stop for the airport train. It sits under JR Tower, which holds Stellar Place, Daimaru department store, a hotel and the T38 observation deck on the 38th floor. A heated underground walkway runs south to Odori and Susukino, so you can get around the centre in winter without going outside.",
"checked": CHECKED,
"facts": [
    ("To the airport", "Rapid Airport, from 33 min, &yen;1,230"),
    ("T38 observatory", "10:00 to 22:00, adult &yen;740"),
    ("Subway", "Namboku and Toho lines"),
    ("Pok&eacute;mon Center", "Daimaru Sapporo, 8F"),
],
"body": """
<h2 id="trains">Trains and subway</h2>
<p>JR trains run from here to the airport, Otaru, Asahikawa, Hakodate and the rest of Hokkaido. The city subway's Namboku and Toho lines stop at Sapporo Station; the Tozai line crosses them one stop south at Odori. For long-distance trains, book seats in advance in busy periods. If you plan several long trips, compare the cost with a <a href="/plan/getting-around/">Hokkaido Rail Pass</a>.</p>
""" + book(tp("hvg-station-klook-railpass","https://klook.tpx.lu/sOXobyTB","Hokkaido Rail Pass on Klook")) + """
<h2 id="t38">JR Tower Observatory T38</h2>
<p>The observation deck is 160 metres up, on the 38th floor of JR Tower, with 360-degree views over the city to the mountains. It is open 10:00 to 22:00 (last entry 21:30), and the ticket desk is on the sixth floor of Stellar Place East. Adult admission was &yen;740 at our last check. The view is best after dark.</p>
<h2 id="shopping">Shopping and food in the station</h2>
<ul>
<li><strong>Daimaru Sapporo</strong>: department store connected to the station, with Hokkaido sweets in the basement food hall and the Pok&eacute;mon Center Sapporo on the eighth floor.</li>
<li><strong>Stellar Place</strong>: shopping mall above the station. Its sixth floor has restaurants including Nemuro Hanamaru conveyor-belt sushi, which often has a queue.</li>
<li><strong>Apia</strong>: underground shopping and food at the north side of the station.</li>
</ul>
<p>More: <a href="/things-to-do/shopping-in-sapporo/">shopping in Sapporo</a> and <a href="/things-to-do/sushi-in-sapporo/">sushi in Sapporo</a>.</p>
<h2 id="getting-around">Walking to Odori and Susukino</h2>
<p>The underground walkway from the station runs to Odori in about ten minutes and continues to Susukino. In winter it is the easiest way to cross the centre, and it connects to the subway, department stores and many hotels.</p>
""" + tours("Sapporo city tour", "Sapporo city tours") + book(tp("hvg-station-klook","https://klook.tpx.lu/X0vI5NMe","JR Tower T38 and Sapporo tickets on Klook")),
"faq": [
    ("How much is the JR Tower T38 observation deck?", "Adult admission was &yen;740 at our last check. It is open 10:00 to 22:00, with last entry at 21:30."),
    ("Where is the Pok&eacute;mon Center in Sapporo?", "On the eighth floor of Daimaru Sapporo, which is connected to Sapporo Station."),
    ("Can you walk underground from Sapporo Station to Odori?", "Yes. An underground walkway links the station to Odori in about ten minutes and continues to Susukino."),
],
"sources": [SRC_JRH_JA, SRC_T38, ("LIVE JAPAN: shopping around Sapporo Station", "https://livejapan.com/id/in-hokkaido/in-pref-hokkaido/in-sapporo_chitose/article-a1000063/")],
"related": ["/destinations/sapporo/", "/plan/new-chitose-airport/", "/things-to-do/sapporo/"],
},
# 3 ------------------------------------------------------------------
{
"path": "/things-to-do/sapporo-beer-museum/",
"title": "Sapporo Beer Museum: Free Entry, Premium Tour Price and Beer Garden",
"h1": "Sapporo Beer Museum and Beer Garden",
"kicker": "Things to do",
"description": "Visiting the Sapporo Beer Museum: free entry, opening hours, the &yen;1,000 Premium Tour, beer tasting, the next-door beer garden for Genghis Khan lamb, and how to get there from Sapporo Station.",
"lead": "The Sapporo Beer Museum tells the story of Japan's oldest beer brand in a red-brick former factory east of the city centre. Entry is free and you can walk round on your own from 11:00 to 18:00. The guided Premium Tour costs &yen;1,000 for adults and includes a tasting. It is closed on Mondays.",
"checked": CHECKED,
"facts": [
    ("Museum", "Free, 11:00 to 18:00 (last entry 17:30)"),
    ("Premium Tour", "&yen;1,000 adult, about 50 min"),
    ("Closed", "Mondays (Tuesday after a holiday)"),
    ("Tours not run", "Mondays and Tuesdays"),
],
"body": """
<h2 id="visit">What you see</h2>
<p>The museum covers the brewery's beginnings in 1876 as part of the government's push to settle Hokkaido, with old posters, bottles and brewing equipment. A self-guided visit takes about 30 minutes, and you can finish with paid tastings in the Star Hall, including beers you can only get here.</p>
<h2 id="premium">The Premium Tour</h2>
<p>The 50-minute Premium Tour starts with a short film in the Premium Theatre, then a guide walks you through the brewery's history, and it ends with a tasting. It costs &yen;1,000 for adults and &yen;500 for junior high school students up to age 19; primary school children and younger go free. Tours are in Japanese with English material, are booked online in advance, and do not run on Mondays or Tuesdays.</p>
<h2 id="beer-garden">The beer garden next door</h2>
<p>The Sapporo Beer Garden, in the same grounds, is the classic place for <strong>Genghis Khan</strong>: lamb and vegetables grilled on a dome-shaped pan at the table, with all-you-can-drink plans. Book ahead in the evenings and at weekends. Wear clothes you don't mind smelling of grilled lamb.</p>
""" + tours("Sapporo beer", "Sapporo food and beer tours") + """
<h2 id="getting-there">Getting there</h2>
<p>Take a Chuo Bus from the north side of Sapporo Station to the Sapporo Beer Park stop, or a taxi from the centre. In summer, the Odori beer gardens are another way to drink local beer: see <a href="/things-to-do/odori-park/">Odori Park through the year</a>.</p>
""",
"faq": [
    ("Is the Sapporo Beer Museum free?", "Yes. Entry and the self-guided visit are free; tastings and the &yen;1,000 Premium Tour are paid."),
    ("Is the Sapporo Beer Museum open on Mondays?", "No. It closes on Mondays (or on Tuesday when Monday is a public holiday), and Premium Tours do not run on Mondays or Tuesdays."),
    ("Is the Premium Tour in English?", "The guiding is in Japanese, with English printed material."),
],
"sources": [SRC_BEER, SRC_BEER_RES],
"related": ["/things-to-do/hokkaido-food/", "/things-to-do/sapporo/", "/things-to-do/odori-park/"],
},
# 4 ------------------------------------------------------------------
{
"path": "/things-to-do/odori-park/",
"title": "Odori Park Sapporo Through the Year: Snow Festival, Lilacs, Beer Garden, Illumination",
"h1": "Odori Park through the year",
"kicker": "Things to do",
"description": "What's on in Sapporo's Odori Park each season: the Snow Festival in February, Lilac Festival in May, YOSAKOI in June, the summer beer garden, Autumn Fest and the White Illumination, with 2026-27 dates.",
"lead": "Odori Park is a 1.5-kilometre strip of green through the centre of Sapporo, with the TV Tower at its east end. It hosts the city's big events: the Snow Festival in February, lilacs in late May, YOSAKOI dancing in June, the summer beer garden, the autumn food festival and the White Illumination lights from late November.",
"checked": CHECKED,
"facts": [
    ("White Illumination", "20 Nov 2026 to 14 Mar 2027"),
    ("Snow Festival", "4 to 11 Feb 2027"),
    ("Lilac Festival", "Late May 2027"),
    ("Beer garden 2026", "23 Jul to 18 Aug"),
],
"body": """
<h2 id="winter">Winter: illumination and the Snow Festival</h2>
<p>The <strong>Sapporo White Illumination</strong> lights Odori Park and the main streets from 20 November 2026 to 14 March 2027, and the <strong>German Christmas Market</strong> runs in Odori 2-chome from 20 November to 25 December 2026. In February the park becomes the main site of the <a href="/things-to-do/sapporo-snow-festival/">Sapporo Snow Festival</a> (4 to 11 February 2027), with huge snow and ice sculptures. Climb the TV Tower for the view along the sculptures.</p>
<h2 id="spring">Spring: lilacs and YOSAKOI</h2>
<p>The lilac is Sapporo's city tree, and about 400 lilacs bloom in Odori Park for the <strong>Sapporo Lilac Festival</strong> in late May, with music and a wine garden of Hokkaido wines. In early June the <strong>YOSAKOI Soran Festival</strong> (9 to 13 June 2027) fills the park with dance teams.</p>
<h2 id="summer">Summer: the beer garden</h2>
<p>During the <strong>Sapporo Summer Festival</strong> the park turns into one of Japan's largest open-air beer gardens. In 2026 it ran from 23 July to 18 August, with each block run by a different brewer. Entry is free; you pay for food and drink. The corn wagons selling grilled Hokkaido corn are a summer tradition.</p>
<h2 id="autumn">Autumn: Autumn Fest</h2>
<p>In September the <strong>Sapporo Autumn Fest</strong> brings food stalls from across Hokkaido to the park: seafood, ramen, dairy and local wine. Go at lunchtime on a weekday for shorter queues.</p>
""" + tours("Sapporo", "Sapporo tours and experiences") + book(tp("hvg-odori-klook","https://klook.tpx.lu/rUGkYJ7b","Sapporo tours and tickets on Klook")),
"faq": [
    ("When is the Odori Park beer garden?", "During the Sapporo Summer Festival, from late July to mid August. In 2026 it ran from 23 July to 18 August."),
    ("Are Odori Park events free?", "Most are free to enter, including the Snow Festival, White Illumination and the beer garden; you pay for food and drink."),
    ("When does the White Illumination start?", "The 2026-27 White Illumination runs from 20 November 2026 to 14 March 2027."),
],
"sources": [SRC_ODORI, SRC_EVENTS, SRC_SUMMER_EV, SRC_LILAC],
"related": ["/things-to-do/sapporo-snow-festival/", "/things-to-do/sapporo-landmarks/", "/plan/sapporo-weather/"],
},
# 5 ------------------------------------------------------------------
{
"path": "/plan/sapporo-weather/",
"title": "Sapporo Weather by Month: Temperatures, Snow and What to Wear",
"h1": "Sapporo weather by month",
"kicker": "Plan your trip",
"description": "Sapporo's weather month by month from official Japan Meteorological Agency averages: temperatures, rain and snowfall, plus what to wear in each season.",
"lead": "Sapporo has cold, snowy winters and warm, fairly dry summers. January averages &minus;3.2&deg;C and August 22.3&deg;C, and the city gets about 4.8 metres of snow in a typical winter, most of it from December to February. These are the official 1991&ndash;2020 averages from the Japan Meteorological Agency.",
"checked": CHECKED,
"facts": [
    ("Coldest month", "January, average &minus;3.2&deg;C"),
    ("Warmest month", "August, average 22.3&deg;C"),
    ("Snowfall", "About 479 cm a year"),
    ("Wettest month", "September, 142 mm"),
],
"body": """
<h2 id="table">Monthly averages</h2>
<div class="table-wrap"><table>
<thead><tr><th>Month</th><th>Average high</th><th>Average low</th><th>Rain/snow (mm)</th><th>Snowfall (cm)</th></tr></thead>
<tbody>
<tr><td>January</td><td>&minus;0.4&deg;C</td><td>&minus;6.4&deg;C</td><td>108</td><td>137</td></tr>
<tr><td>February</td><td>0.4&deg;C</td><td>&minus;6.2&deg;C</td><td>92</td><td>116</td></tr>
<tr><td>March</td><td>4.5&deg;C</td><td>&minus;2.4&deg;C</td><td>78</td><td>74</td></tr>
<tr><td>April</td><td>11.7&deg;C</td><td>3.4&deg;C</td><td>55</td><td>6</td></tr>
<tr><td>May</td><td>17.9&deg;C</td><td>9.0&deg;C</td><td>56</td><td>&ndash;</td></tr>
<tr><td>June</td><td>21.8&deg;C</td><td>13.4&deg;C</td><td>60</td><td>&ndash;</td></tr>
<tr><td>July</td><td>25.4&deg;C</td><td>17.9&deg;C</td><td>91</td><td>&ndash;</td></tr>
<tr><td>August</td><td>26.4&deg;C</td><td>19.1&deg;C</td><td>127</td><td>&ndash;</td></tr>
<tr><td>September</td><td>22.8&deg;C</td><td>14.8&deg;C</td><td>142</td><td>&ndash;</td></tr>
<tr><td>October</td><td>16.4&deg;C</td><td>8.0&deg;C</td><td>110</td><td>1</td></tr>
<tr><td>November</td><td>8.7&deg;C</td><td>1.6&deg;C</td><td>114</td><td>30</td></tr>
<tr><td>December</td><td>2.0&deg;C</td><td>&minus;4.0&deg;C</td><td>115</td><td>113</td></tr>
</tbody>
</table></div>
<p>Source: Japan Meteorological Agency, Sapporo station, 1991&ndash;2020 normals.</p>
<h2 id="seasons">What to expect and what to wear</h2>
<ul>
<li><strong>December to February</strong>: below freezing most days, with frequent snow. Pack a warm coat, hat, gloves and boots with grip; pavements are icy. See <a href="/plan/what-to-pack-for-winter/">what to pack for winter</a>.</li>
<li><strong>March and April</strong>: thawing, slushy streets and cold winds. Snow lingers into April; cherry blossoms come in early May.</li>
<li><strong>May and June</strong>: mild and pleasant, with no rainy season to speak of. Bring a light jacket for evenings.</li>
<li><strong>July and August</strong>: warm, sometimes humid days in the mid 20s. The best time for <a href="/things-to-do/furano-lavender/">lavender</a> and road trips.</li>
<li><strong>September and October</strong>: the wettest months, with typhoon remnants possible in September, then crisp autumn colours in October.</li>
<li><strong>November</strong>: cold and grey, with the first snow usually settling late in the month.</li>
</ul>
<p>The ski resorts in the mountains are colder and far snowier than the city: see <a href="/plan/weather/">Hokkaido weather</a> and <a href="/ski/niseko-snow/">Niseko snow</a>.</p>
""" + book(tp("hvg-weather-airalo","https://airalo.tpx.lu/gjlSoLzA","Japan eSIMs on Airalo")),
"faq": [
    ("How cold is Sapporo in winter?", "January averages &minus;3.2&deg;C, with average highs just below freezing and lows around &minus;6&deg;C."),
    ("How much snow does Sapporo get?", "About 479 cm in a typical winter, using the Japan Meteorological Agency's 1991&ndash;2020 averages."),
    ("What is the best month to visit Sapporo?", "February for the Snow Festival and winter scenery; June to August for mild weather, flowers and the beer garden."),
],
"sources": [("Japan Meteorological Agency: Sapporo normals 1991-2020", "https://www.data.jma.go.jp/obd/stats/etrn/view/nml_sfc_ym.php?prec_no=14&block_no=47412"), SRC_JMA],
"related": ["/plan/best-time-to-visit/", "/plan/weather/", "/plan/what-to-pack-for-winter/"],
},
# 6 ------------------------------------------------------------------
{
"path": "/things-to-do/nijo-market/",
"title": "Nijo Market Sapporo: Opening Hours, Seafood Bowls and Tips",
"h1": "Nijo Market and seafood in Sapporo",
"kicker": "Things to do",
"description": "Sapporo's Nijo Market: opening hours, what to eat (kaisendon seafood bowls, crab, sea urchin), when to go, and the Curb Market as an alternative.",
"lead": "Nijo Market is a covered fish market three blocks south of the TV Tower, open from about 7:00 to 18:00, with restaurants serving from 6:00. Go before 11:00 for the best choice, and eat a kaisendon: rice topped with salmon roe, sea urchin, crab or scallops. The Curb Market by the wholesale market is a quieter alternative.",
"checked": CHECKED,
"facts": [
    ("Shops", "About 7:00 to 18:00"),
    ("Restaurants", "From about 6:00"),
    ("Best time", "8:00 to 11:00"),
    ("Nearest station", "Odori, about 5 min walk"),
],
"body": """
<h2 id="what">What it is</h2>
<p>Nijo Market began in the early Meiji period, when fishermen from Ishikari Bay sold their catch on the riverbank here. Today it fills about a city block with fishmongers, fruit stalls and small restaurants. Each shop sets its own hours and closing days.</p>
<h2 id="eat">What to eat</h2>
<ul>
<li><strong>Kaisendon</strong>: a bowl of rice topped with raw seafood. Popular choices are ikura (salmon roe), uni (sea urchin), scallop and crab, or a mix of three.</li>
<li><strong>Crab</strong>: hairy crab, snow crab and king crab, boiled at the stalls. Ask the price per crab before they cook it.</li>
<li><strong>Grilled scallops and oysters</strong> from the stalls, and Hokkaido melon in summer.</li>
</ul>
<h2 id="tips">Tips</h2>
<ul>
<li>Go early. Stock and seats thin out after the morning rush from 8:00 to 11:00.</li>
<li>Prices are higher than in local supermarkets: this is a tourist market. Check menu prices, which are usually displayed.</li>
<li>Many stalls will ship crab within Japan, but you can't take fresh seafood home to most countries.</li>
<li>For a quieter, more local market, try the <strong>Curb Market</strong> next to the Central Wholesale Market (6:00 to 17:00, restaurants from 7:00), near Nijuyonken station.</li>
</ul>
""" + tours("Sapporo food tour", "Sapporo food tours") + """
<p>More on what to eat: <a href="/things-to-do/sushi-in-sapporo/">sushi in Sapporo</a> and <a href="/things-to-do/hokkaido-food/">Hokkaido food</a>.</p>
""",
"faq": [
    ("What time does Nijo Market open?", "Shops open from about 7:00 to 18:00 and restaurants from about 6:00, though each shop sets its own hours."),
    ("What should I eat at Nijo Market?", "A kaisendon seafood bowl, with salmon roe, sea urchin, scallop or crab, and boiled crab from the stalls."),
    ("Is Nijo Market or the Curb Market better?", "Nijo Market is central and lively; the Curb Market by the wholesale market is quieter and more local."),
],
"sources": [SRC_NIJO, SRC_NIJO_JG],
"related": ["/things-to-do/sushi-in-sapporo/", "/things-to-do/hokkaido-food/", "/things-to-do/sapporo/"],
},
# 7 ------------------------------------------------------------------
{
"path": "/things-to-do/sushi-in-sapporo/",
"title": "Sushi in Sapporo: Best Conveyor-Belt Chains and Counter Sushi",
"h1": "Sushi in Sapporo",
"kicker": "Things to do",
"description": "Where to eat sushi in Sapporo: Hokkaido conveyor-belt chains like Nemuro Hanamaru and Toriton, counter sushi, what to order and how conveyor-belt sushi works.",
"lead": "Hokkaido's seafood makes even its conveyor-belt sushi far better than the chains in most of Japan. Start with Nemuro Hanamaru in Stellar Place above Sapporo Station or Toriton, a chain from Kitami that locals rate highly, and expect to pay about &yen;2,000 a head. Counter sushi in Susukino, or a day trip to Otaru's sushi street, is the step up.",
"checked": CHECKED,
"facts": [
    ("Typical bill", "About &yen;2,000 (conveyor belt)"),
    ("Near the station", "Nemuro Hanamaru, Stellar Place 6F"),
    ("Local favourite", "Toriton"),
    ("Best in season", "Sea urchin in summer, crab in winter"),
],
"body": """
<h2 id="kaiten">Conveyor-belt sushi (kaitenzushi)</h2>
<p>In Hokkaido's kaitenzushi, chefs make the sushi in front of you and the fish comes straight from the island's ports. Plates are priced by colour, and you can order directly from the chef or a tablet rather than waiting for the belt.</p>
<ul>
<li><strong>Nemuro Hanamaru</strong>: started in the fishing port of Nemuro and has several Sapporo branches. The Stellar Place branch on the sixth floor above Sapporo Station is the most convenient, and usually has a queue; take a ticket and shop while you wait.</li>
<li><strong>Toriton</strong>: a chain from Kitami in eastern Hokkaido, with branches around Sapporo, often named by locals as their favourite.</li>
<li><strong>Matsuriya</strong> and <strong>Nagoyakatei</strong> are other Hokkaido chains with suburban branches.</li>
</ul>
<h2 id="counter">Counter sushi</h2>
<p>For a traditional sushi counter, look in Susukino, where sit-down sushi bars range from mid-priced to omakase. Book ahead for dinner. Otaru, 40 minutes away by train, has a whole street of sushi restaurants: see <a href="/destinations/otaru/">Otaru</a>.</p>
<h2 id="order">What to order</h2>
<ul>
<li>Salmon and salmon roe (ikura), scallop (hotate), sweet shrimp (amaebi) and sea urchin (uni).</li>
<li>Seasonal fish: ask what's local today (<em>kyou no osusume</em> is &ldquo;today's recommendation&rdquo;).</li>
<li>A bowl of fish-bone miso soup, which many kaitenzushi serve.</li>
</ul>
""" + tours("Sapporo food tour", "Sapporo food tours") + """
<p>For breakfast seafood bowls, see <a href="/things-to-do/nijo-market/">Nijo Market</a>.</p>
""",
"faq": [
    ("What is the best conveyor-belt sushi in Sapporo?", "Nemuro Hanamaru and Toriton are the two Hokkaido chains locals and visitors rate most highly."),
    ("How much does conveyor-belt sushi cost in Sapporo?", "Most people spend about &yen;2,000 each, eating around seven plates."),
    ("Is Otaru better than Sapporo for sushi?", "Otaru has a famous sushi street and is an easy day trip, but Sapporo has excellent sushi at every price."),
],
"sources": [SRC_SUSHI, ("LIVE JAPAN: conveyor-belt sushi in Sapporo", "https://livejapan.com/en/in-hokkaido/in-pref-hokkaido/in-sapporo_chitose/article-a1000240/")],
"related": ["/things-to-do/nijo-market/", "/things-to-do/sapporo-ramen/", "/destinations/otaru/"],
},
# 8 ------------------------------------------------------------------
{
"path": "/things-to-do/shopping-in-sapporo/",
"title": "Shopping in Sapporo: Tanukikoji, Department Stores, Pok&eacute;mon Center and the Outlet Mall",
"h1": "Shopping in Sapporo",
"kicker": "Things to do",
"description": "Where to shop in Sapporo: Tanukikoji covered arcade, the stores around Sapporo Station, Pok&eacute;mon Center, Hokkaido souvenirs, tax-free shopping and Mitsui Outlet Park Kitahiroshima.",
"lead": "Sapporo's main shopping runs from the department stores at Sapporo Station, through the underground walkway, to Tanukikoji: a 900-metre covered arcade with about 200 shops that dates from 1873. The Pok&eacute;mon Center is on the eighth floor of Daimaru, and Mitsui Outlet Park, with about 180 stores, is 50 minutes away by direct bus.",
"checked": CHECKED,
"facts": [
    ("Tanukikoji", "About 900 m, 7 blocks, ~200 shops"),
    ("Pok&eacute;mon Center", "Daimaru Sapporo, 8F"),
    ("Outlet mall", "Mitsui Outlet Park, ~180 stores"),
    ("Outlet bus", "About 50 min, &yen;500 from Sapporo"),
],
"body": """
<h2 id="tanukikoji">Tanukikoji Shopping Street</h2>
<p>Hokkaido's oldest shopping street began in 1873 and now runs about 900 metres east to west across seven blocks, fully covered, between Odori and Susukino. It mixes drugstores, souvenir shops, Don Quijote discount stores, second-hand shops, caf&eacute;s and izakayas, and stays busy until late.</p>
<h2 id="station">Around Sapporo Station</h2>
<ul>
<li><strong>Daimaru Sapporo</strong>: Hokkaido sweets in the basement food hall, and the Pok&eacute;mon Center Sapporo on the eighth floor.</li>
<li><strong>Stellar Place</strong> and <strong>Apia</strong>: fashion, homeware and restaurants above and below the station.</li>
<li>The department stores around Odori, including Mitsukoshi and Parco, are a short walk along the underground walkway.</li>
</ul>
<h2 id="souvenirs">What to buy</h2>
<ul>
<li>Sweets: Shiroi Koibito biscuits, Royce' chocolate, Rokkatei butter sandwiches and LeTAO cheesecake.</li>
<li>Dried seafood, Hokkaido butter, and Sapporo Classic beer, which is sold only in Hokkaido.</li>
<li>Outdoor gear for the cold, if you came under-dressed.</li>
</ul>
<p>Many shops offer tax-free shopping for visitors on a temporary stay; bring your passport.</p>
<h2 id="outlet">Mitsui Outlet Park Sapporo Kitahiroshima</h2>
<p>One of Hokkaido's largest outlet malls, indoors, with about 180 stores. A direct Chuo Bus from the Sapporo Station area takes about 50 minutes (&yen;500 adult at last check, hourly departures in the morning and early afternoon), and buses from New Chitose Airport take about 30 minutes, so it works on the way to or from a flight.</p>
""" + tours("Sapporo", "Sapporo tours and experiences") + book(tp("hvg-shopping-klook","https://klook.tpx.lu/bPEsm3NS","Sapporo tours and tickets on Klook")),
"faq": [
    ("Where is the Pok&eacute;mon Center in Sapporo?", "On the eighth floor of Daimaru Sapporo, connected to Sapporo Station."),
    ("How do I get to Mitsui Outlet Park from Sapporo?", "Take the direct Chuo Bus from the Sapporo Station area, about 50 minutes; buses from New Chitose Airport take about 30 minutes."),
    ("Is Tanukikoji covered?", "Yes. The whole 900-metre street is under an arcade roof, so it works in snow or rain."),
],
"sources": [SRC_TANUKI, SRC_OUTLET, SRC_OUTLET_BUS, ("LIVE JAPAN: shopping around Sapporo Station", "https://livejapan.com/id/in-hokkaido/in-pref-hokkaido/in-sapporo_chitose/article-a1000063/")],
"related": ["/destinations/sapporo-station/", "/things-to-do/sapporo/", "/plan/new-chitose-airport/"],
},
# 9 ------------------------------------------------------------------
{
"path": "/things-to-do/sapporo-landmarks/",
"title": "Sapporo Landmarks: Clock Tower, TV Tower, Hokkaido Shrine, Moerenuma Park and Mt Moiwa",
"h1": "Sapporo's landmarks",
"kicker": "Things to do",
"description": "Sapporo's main sights with current prices and hours: the Clock Tower (&yen;350), TV Tower (&yen;1,000), JR Tower T38, Mt Moiwa Ropeway (&yen;2,100), Hokkaido Shrine and Isamu Noguchi's Moerenuma Park.",
"lead": "Sapporo's sights are close together and quick to see. The 1878 Clock Tower and the TV Tower at the end of Odori Park are in the centre; Mt Moiwa gives the best night view; Hokkaido Shrine sits in Maruyama Park; and Moerenuma Park, designed by Isamu Noguchi, is worth the trip out to the north-east.",
"checked": CHECKED,
"facts": [
    ("Clock Tower", "&yen;350 adult, 8:45 to 17:10"),
    ("TV Tower deck", "&yen;1,000 adult, 9:00 to 22:00"),
    ("Mt Moiwa", "&yen;2,100 return (ropeway + cable car)"),
    ("Moerenuma Park", "Free, 7:00 to 22:00"),
],
"body": """
<h2 id="clock-tower">Sapporo Clock Tower</h2>
<p>Built in 1878 as the drill hall of Sapporo Agricultural College, with a clock from Boston added in 1881, it is Japan's oldest working clock tower and an Important Cultural Property. Inside is a small museum on the college and the city's early years. Open 8:45 to 17:10; adults &yen;350, children under university age free. Allow 20 minutes.</p>
<h2 id="tv-tower">Sapporo TV Tower</h2>
<p>The 1957 tower at the east end of Odori Park has an observation deck at 90 metres looking straight down the park, which is the best view of the Snow Festival. Open 9:00 to 22:00 (last entry 21:50); adults &yen;1,000, primary and junior high school students &yen;500.</p>
<h2 id="t38">JR Tower Observatory T38</h2>
<p>Higher, at 160 metres, above Sapporo Station: see <a href="/destinations/sapporo-station/">Sapporo Station</a>.</p>
<h2 id="moiwa">Mt Moiwa</h2>
<p>A ropeway and a mini cable car climb the 531-metre mountain on the city's edge for a night view over Sapporo. The return set ticket costs &yen;2,100 for adults and &yen;1,050 for children. It closes for maintenance in April and in bad weather, so check before you go. Take the streetcar to Ropeway Iriguchi and the free shuttle bus to the base station.</p>
<h2 id="shrine">Hokkaido Shrine</h2>
<p>Hokkaido Jingu is the island's main Shinto shrine, set in the woods of Maruyama Park next to Maruyama Zoo. It is free to visit, and busy with cherry blossom in early May and at New Year. The shrine's festival is held in mid June.</p>
<h2 id="moerenuma">Moerenuma Park</h2>
<p>The sculptor Isamu Noguchi designed the whole park as one sculpture on a former landfill site: a glass pyramid, an artificial mountain, fountains and playground equipment he designed. Entry and parking are free; it opens 7:00 to 22:00. Take a Chuo Bus from Kanjo-dori-Higashi subway station (about 25 minutes). In winter you can sledge and cross-country ski there.</p>
""" + tours("Sapporo city tour", "Sapporo city tours") + book(tp("hvg-landmarks-klook","https://klook.tpx.lu/NC7cxE4v","Mt Moiwa Ropeway and Sapporo tickets on Klook")),
"faq": [
    ("How much is the Sapporo Clock Tower?", "Adult admission is &yen;350; children below university age go free."),
    ("Which is better, the TV Tower or JR Tower T38?", "The TV Tower looks straight down Odori Park, best for the Snow Festival; T38 is higher, with the wider night view."),
    ("How much is the Mt Moiwa Ropeway?", "The return set ticket for the ropeway and mini cable car is &yen;2,100 for adults."),
],
"sources": [SRC_CLOCK, SRC_TVTOWER, SRC_T38, SRC_MOIWA, SRC_MOERE, SRC_EVENTS],
"related": ["/things-to-do/odori-park/", "/things-to-do/sapporo/", "/destinations/sapporo/"],
},
# 10 -----------------------------------------------------------------
{
"path": "/things-to-do/jozankei-onsen/",
"title": "Jozankei Onsen Day Trip from Sapporo: Buses, Baths and Autumn Leaves",
"h1": "Jozankei Onsen day trip from Sapporo",
"kicker": "Things to do",
"description": "How to visit Jozankei Onsen from Sapporo: the reserved Kappa Liner bus (about 60 minutes), regular buses, free footbaths, day-use baths, the Futami Suspension Bridge and the autumn colours.",
"lead": "Jozankei is a hot spring town in a forested gorge about an hour south-west of central Sapporo. The reserved Kappa Liner bus takes about 60 minutes from Sapporo Station, and regular buses about 70 to 80 minutes. Many hotels sell day-use baths, there are free footbaths in town, and the gorge is at its best for autumn colours in early to mid October.",
"checked": CHECKED,
"facts": [
    ("Kappa Liner", "About 60 min, reservations required"),
    ("Services", "8 return trips a day since Dec 2025"),
    ("Autumn colours", "Early to mid October"),
    ("Futami footbath", "Free, open all year"),
],
"body": """
<h2 id="getting-there">Getting there</h2>
<ul>
<li><strong>Kappa Liner</strong> (Jotetsu Bus): direct from Sapporo Station bus stop 27 in front of the Hokuren Building, about 60 minutes, reservations required. Since 1 December 2025 there are eight return trips a day. Book early in January and February.</li>
<li><strong>Regular buses</strong> 7 and 8 from Sapporo Station take about 70 to 80 minutes and need no reservation, but are very crowded in January and February.</li>
<li><strong>Subway and bus</strong>: subway to Makomanai, then a bus, about 70 minutes.</li>
<li><strong>Car</strong>: about 45 minutes to an hour from central Sapporo in good conditions.</li>
</ul>
<p>Jotetsu sells day packs that bundle the Kappa Liner with a bath ticket; check the current offer when you book.</p>
<h2 id="baths">Baths</h2>
<p>Most of the large hotels sell day-use bathing, usually in the middle of the day; some add lunch. Rules and hours change by hotel and season, and some don't take day visitors at weekends, so check before you go. Read our <a href="/things-to-do/onsen-etiquette/">onsen etiquette</a> guide first. The free <strong>Futami footbath</strong> overlooks the Toyohira River and is open all year.</p>
<h2 id="walk">The Futami walk</h2>
<p>From Futami Park, an easy trail crosses the red <strong>Futami Suspension Bridge</strong> over the gorge to the Kappabuchi pool, named after the kappa water spirit you'll see statues of all over town. In early to mid October this is one of the best autumn-leaf walks near Sapporo, and very busy.</p>
""" + book(tp("hvg-jozankei-klook","https://klook.tpx.lu/D52INobd","Jozankei day trips on Klook")) + tours("Jozankei", "Jozankei day trips"),
"faq": [
    ("How long is the bus from Sapporo to Jozankei?", "About 60 minutes on the reserved Kappa Liner, or 70 to 80 minutes on the regular route buses."),
    ("Can you visit Jozankei Onsen as a day trip?", "Yes. Many hotels sell day-use baths and there are free footbaths, though staying overnight is more relaxing."),
    ("When are the autumn leaves at Jozankei?", "Usually early to mid October."),
],
"sources": [SRC_JOZAN, SRC_JOZAN_ASHIYU, ("Sapporo Travel: Jozankei bus guidance (PDF)", "https://sapporo.travel/cms/wp-content/uploads/2025/01/%E3%82%BF%E3%82%AF%E3%82%B7%E3%83%BC%E5%88%A9%E7%94%A8%E4%BF%83%E9%80%B2%E3%83%81%E3%83%A9%E3%82%B7%EF%BC%88%E4%B8%AD%E5%BF%83%E9%83%A8%E7%94%A8%EF%BC%89%E4%BF%AE%E6%AD%A3.pdf")],
"related": ["/things-to-do/onsen-etiquette/", "/things-to-do/sapporo/", "/destinations/noboribetsu/"],
},
# 11 -----------------------------------------------------------------
{
"path": "/things-to-do/sapporo/",
"title": "Things to Do in Sapporo: 15 Best Sights, Food and Day Trips",
"h1": "Things to do in Sapporo",
"kicker": "Things to do",
"description": "The best things to do in Sapporo, in every season: Odori Park and the Snow Festival, ramen, sushi and Genghis Khan, the Beer Museum, viewpoints, shopping, onsen and day trips to Otaru and the ski hills.",
"lead": "Sapporo is a compact, easy city built on a grid, with most sights within walking distance of Odori Park or a short subway ride away. Eat miso ramen, conveyor-belt sushi and Genghis Khan lamb, go up Mt Moiwa for the night view, see the Snow Festival in February, and take day trips to Otaru, Jozankei Onsen or the city ski hills.",
"checked": CHECKED,
"facts": [
    ("Snow Festival", "4 to 11 Feb 2027"),
    ("From the airport", "Train, from 33 min"),
    ("Getting around", "Subway, streetcar, walking"),
    ("Day trips", "Otaru, Jozankei, ski hills"),
],
"body": """
<h2 id="see">See</h2>
<ol>
<li><a href="/things-to-do/odori-park/">Odori Park</a>: the centre of the city's festivals, from the Snow Festival to the summer beer garden.</li>
<li><a href="/things-to-do/sapporo-landmarks/">The Clock Tower and TV Tower</a>, a few minutes apart.</li>
<li><a href="/things-to-do/sapporo-landmarks/#moiwa">Mt Moiwa</a> at dusk for the night view.</li>
<li><a href="/destinations/sapporo-station/">JR Tower T38</a>, the observation deck above Sapporo Station.</li>
<li><a href="/things-to-do/sapporo-landmarks/#moerenuma">Moerenuma Park</a>, Isamu Noguchi's sculpture-park.</li>
<li><a href="/things-to-do/sapporo-landmarks/#shrine">Hokkaido Shrine</a> and Maruyama Park.</li>
</ol>
<h2 id="eat">Eat and drink</h2>
<ol start="7">
<li><a href="/things-to-do/sapporo-ramen/">Miso ramen</a> in Ramen Yokocho.</li>
<li><a href="/things-to-do/sushi-in-sapporo/">Conveyor-belt sushi</a> from the Hokkaido chains.</li>
<li><a href="/things-to-do/nijo-market/">A seafood bowl at Nijo Market</a> for breakfast.</li>
<li><a href="/things-to-do/sapporo-beer-museum/">The Sapporo Beer Museum</a> and Genghis Khan at the beer garden.</li>
<li>Soup curry, a Sapporo invention: spiced broth with chicken and big pieces of vegetables. See <a href="/things-to-do/hokkaido-food/">Hokkaido food</a>.</li>
</ol>
<h2 id="shop">Shop and relax</h2>
<ol start="12">
<li><a href="/things-to-do/shopping-in-sapporo/">Tanukikoji</a> and the stores around the station.</li>
<li><a href="/things-to-do/jozankei-onsen/">Jozankei Onsen</a>, an hour away, for a hot spring bath.</li>
</ol>
<h2 id="day-trips">Day trips</h2>
<ol start="14">
<li><a href="/destinations/otaru/">Otaru</a>: canal, glassworks and sushi, 40 minutes by train.</li>
<li><a href="/ski/sapporo-ski-resorts/">Sapporo Teine and Kokusai</a> for a day of skiing from the city.</li>
</ol>
""" + tours("Sapporo", "Sapporo tours and day trips") + book(tp("hvg-sapporo-hub-klook","https://klook.tpx.lu/ngzCf1CW","Sapporo tours and tickets on Klook")) + """
<p>Planning where to base yourself? See <a href="/where-to-stay/sapporo/">where to stay in Sapporo</a> and <a href="/plan/sapporo-weather/">Sapporo weather by month</a>.</p>
""",
"faq": [
    ("How many days do you need in Sapporo?", "Two days covers the city's sights and food; add a day each for Otaru, Jozankei or skiing."),
    ("What is Sapporo famous for?", "The Snow Festival, miso ramen, beer, seafood and Genghis Khan grilled lamb."),
    ("Is Sapporo worth visiting in summer?", "Yes. Summers are mild, with beer gardens, festivals and easy trips to Furano's lavender."),
],
"sources": [SRC_SAPPORO_TRAVEL, SRC_EVENTS, SRC_JRH_AIR_EN],
"related": ["/destinations/sapporo/", "/where-to-stay/sapporo/", "/things-to-do/sapporo-landmarks/"],
},
# 12 -----------------------------------------------------------------
{
"path": "/destinations/kushiro-cranes/",
"title": "Kushiro and Red-Crowned Cranes: Where and When to See Them",
"h1": "Kushiro and the red-crowned cranes",
"kicker": "Destinations",
"description": "Seeing Hokkaido's red-crowned cranes near Kushiro: the winter feeding season (November to March), Tsurui-Ito Tancho Sanctuary, Akan International Crane Center, Otowa Bridge at dawn, and getting there.",
"lead": "Each winter, red-crowned cranes gather at feeding grounds around the Kushiro Wetlands in eastern Hokkaido. The best time is late November to mid March, when hundreds of birds come to sites such as the Tsurui-Ito Tancho Sanctuary and the Akan International Crane Center. Kushiro is about four hours from Sapporo on the Ozora limited express, or fly into Kushiro airport.",
"checked": CHECKED,
"facts": [
    ("Best season", "Late Nov to mid Mar"),
    ("Tsurui-Ito Sanctuary", "Free, up to ~300 cranes"),
    ("From Sapporo", "Ozora train, about 4 h"),
    ("Year-round viewing", "Akan International Crane Center"),
],
"body": """
<h2 id="cranes">The cranes</h2>
<p>The red-crowned crane, <em>tancho</em> in Japanese, was once thought extinct in Japan until a small group was found in the Kushiro Wetlands in 1924. Winter feeding by local farmers helped them recover. From spring to summer they nest in the wetlands; from about November to March they gather at feeding grounds close to people, where you can watch them dance and call.</p>
<h2 id="where">Where to see them</h2>
<ul>
<li><strong>Tsurui-Ito Tancho Sanctuary</strong> (Tsurui village): run by the Wild Bird Society of Japan on 10 hectares of farmland, where up to about 300 cranes gather in winter. Free; the nature centre is open from October to March, 9:00 to 16:30, and you can watch through glass from the warm building. Feeding runs from mid to late November until late March. About 50 minutes by car from JR Kushiro Station.</li>
<li><strong>Akan International Crane Center (GRUS)</strong>: Japan's crane research and protection centre, open all year, with a winter feeding ground in front. About 20 minutes by car from Kushiro airport, or about an hour by bus from JR Kushiro Station.</li>
<li><strong>Tsurumidai</strong>: an open feeding site in Tsurui beside the road.</li>
<li><strong>Otowa Bridge</strong>: on the coldest mornings in January and February, cranes roost in the Setsuri River under steam fog at dawn. Photographers arrive before sunrise.</li>
</ul>
<h2 id="getting-there">Getting there and around</h2>
<p>The Ozora limited express runs Sapporo to Kushiro in about four hours (&yen;9,990, covered by the Hokkaido Rail Pass; seat reservations required). Flights from Tokyo land at Kushiro airport. The viewing sites are spread out, so rent a car or join a tour; see <a href="/plan/renting-a-car/">renting a car</a> and <a href="/plan/driving-in-hokkaido/">driving in Hokkaido</a>, as roads are icy in winter.</p>
""" + book(tp("hvg-kushiro-klook-railpass","https://klook.tpx.lu/bdcFrBpv","Hokkaido Rail Pass on Klook"), CARS) + tours("Kushiro crane", "Kushiro crane-watching tours") + """
<p>Combine with <a href="/things-to-do/drift-ice/">drift ice</a> on the Okhotsk coast in February.</p>
""",
"faq": [
    ("When is the best time to see red-crowned cranes in Hokkaido?", "Late November to mid March, during the winter feeding season."),
    ("Is the Tsurui-Ito Tancho Sanctuary free?", "Yes. Entry is free; the nature centre is open from October to March."),
    ("How do I get from Sapporo to Kushiro?", "The Ozora limited express takes about four hours, or fly to Kushiro airport."),
],
"sources": [SRC_TSURUI, SRC_WBSJ, SRC_GRUS, SRC_OZORA_JG],
"related": ["/things-to-do/drift-ice/", "/destinations/shiretoko/", "/plan/renting-a-car/"],
},
# 13 -----------------------------------------------------------------
{
"path": "/where-to-stay/sapporo/",
"title": "Where to Stay in Sapporo: Best Areas for First-Time Visitors",
"h1": "Where to stay in Sapporo",
"kicker": "Where to stay",
"description": "The best areas to stay in Sapporo: around Sapporo Station, Odori, Susukino, Nakajima Park and Maruyama, plus Jozankei Onsen, with who each area suits.",
"lead": "For most visitors, the best place to stay in Sapporo is between Sapporo Station and Susukino. Near the station is easiest for the airport train and day trips; Odori is central for the festivals; Susukino has the food and nightlife. All three are linked by an underground walkway, which matters in winter.",
"checked": CHECKED,
"facts": [
    ("Best for trains", "Sapporo Station"),
    ("Best for festivals", "Odori"),
    ("Best for food and nightlife", "Susukino"),
    ("Onsen stay", "Jozankei, 1 h away"),
],
"body": """
<h2 id="station">Sapporo Station</h2>
<p>The best base if you'll use the train a lot: the airport train, Otaru and the rest of Hokkaido leave from here, and the station is surrounded by large hotels, department stores and restaurants. Good for short stays and early flights. See <a href="/destinations/sapporo-station/">Sapporo Station</a>.</p>
<h2 id="odori">Odori</h2>
<p>The middle of the city, around <a href="/things-to-do/odori-park/">Odori Park</a> and the TV Tower. All three subway lines meet at Odori station. The most convenient area during the Snow Festival, though prices rise and rooms sell out early that week.</p>
<h2 id="susukino">Susukino</h2>
<p>Sapporo's entertainment district, with Ramen Yokocho, izakayas, bars and late-night food. Hotels here are often cheaper than at the station, and the subway and streetcar are close. It is lively at night; choose a hotel on a quieter street if you sleep lightly.</p>
<h2 id="nakajima">Nakajima Park</h2>
<p>A quieter area just south of Susukino, around a park with a pond, a short subway ride from the centre.</p>
<h2 id="maruyama">Maruyama</h2>
<p>A leafy residential area west of the centre near Hokkaido Shrine and Maruyama Park, with caf&eacute;s and restaurants. Good for repeat visitors and longer stays; on the Tozai subway line.</p>
<h2 id="jozankei">Jozankei Onsen</h2>
<p>For a hot spring night, stay in a ryokan or onsen hotel in <a href="/things-to-do/jozankei-onsen/">Jozankei</a>, about an hour from the city by bus.</p>
<h2 id="tips">Booking tips</h2>
<ul>
<li>Book early for the Snow Festival in February: the whole city fills up.</li>
<li>In winter, check that your hotel connects to the underground walkway or is a short walk from a station.</li>
<li>If you're skiing, compare staying in the city and taking day buses with staying at the resort: see <a href="/where-to-stay/niseko/">where to stay in Niseko</a>.</li>
</ul>
""" + tours("Sapporo", "Sapporo tours and day trips"),
"faq": [
    ("What is the best area to stay in Sapporo?", "Between Sapporo Station and Susukino: near the station for trains, Odori for festivals, Susukino for food and nightlife."),
    ("Is Susukino a good place to stay?", "Yes, for food and nightlife, and hotels there are often cheaper; it is busy late at night."),
    ("Where should I stay in Sapporo for the Snow Festival?", "Around Odori or Susukino, and book months ahead."),
],
"sources": [SRC_SAPPORO_TRAVEL, SRC_EVENTS],
"related": ["/things-to-do/sapporo/", "/destinations/sapporo/", "/where-to-stay/niseko/"],
},
# 14 -----------------------------------------------------------------
{
"path": "/things-to-do/sapporo-ramen/",
"title": "Sapporo Ramen Guide: Miso Ramen and Ganso Ramen Yokocho",
"h1": "Sapporo ramen guide",
"kicker": "Things to do",
"description": "Sapporo miso ramen explained: what makes it different, Ganso Sapporo Ramen Yokocho in Susukino with its 17 shops, how to order, and other Hokkaido ramen styles.",
"lead": "Sapporo is the home of miso ramen: thick, curly noodles in a rich miso broth, often topped with stir-fried vegetables, butter and corn. The classic place to try it is Ganso Sapporo Ramen Yokocho in Susukino, a narrow alley of 17 small ramen shops that dates back to 1951.",
"checked": CHECKED,
"facts": [
    ("Style", "Miso ramen"),
    ("Ramen alley", "Ganso Sapporo Ramen Yokocho, 17 shops"),
    ("Where", "Susukino, Minami 5-jo Nishi 3"),
    ("Hours", "Vary by shop; many open late"),
],
"body": """
<h2 id="miso">What is Sapporo miso ramen?</h2>
<p>Miso ramen was developed in Sapporo in the 1950s and became the city's signature dish. The broth is usually pork-based, seasoned with miso and often fried with vegetables in a wok, which gives it a smoky, rich flavour suited to the cold. Noodles are thick, wavy and yellow, and common toppings are bean sprouts, minced pork, corn and a pat of Hokkaido butter.</p>
<h2 id="yokocho">Ganso Sapporo Ramen Yokocho</h2>
<p>The original ramen alley began in 1951 and moved to its present spot in Susukino in 1971. Today 17 shops line a 42-metre alley, each with only a handful of counter seats. Most serve miso ramen, alongside salt, soy and newer styles such as clam broth or chicken paitan. Hours vary by shop; many open late morning and stay open well past midnight, which makes it a favourite after a night out.</p>
<ul>
<li>It's two to three minutes' walk from Susukino subway station.</li>
<li>Queues form at the best-known shops in the evening. Go at an odd hour, or pick a shop with an empty seat: they are all good.</li>
<li>Many shops use a ticket machine by the door: pay first, hand over the ticket.</li>
</ul>
<h2 id="other">Other Hokkaido styles</h2>
<ul>
<li><strong>Asahikawa</strong>: soy-sauce broth with a layer of lard to keep it hot. See <a href="/destinations/asahikawa/">Asahikawa</a>.</li>
<li><strong>Hakodate</strong>: clear, light salt broth. See <a href="/destinations/hakodate/">Hakodate</a>.</li>
<li><strong>Kushiro</strong>: thin noodles in a light soy and seafood broth.</li>
</ul>
""" + tours("Sapporo food tour", "Sapporo food tours") + """
<p>More food: <a href="/things-to-do/hokkaido-food/">Hokkaido food</a> and <a href="/things-to-do/sushi-in-sapporo/">sushi in Sapporo</a>.</p>
""",
"faq": [
    ("What kind of ramen is Sapporo famous for?", "Miso ramen, with thick curly noodles in a rich miso broth, often with butter and corn."),
    ("Where is Ramen Alley in Sapporo?", "Ganso Sapporo Ramen Yokocho is in Susukino, a few minutes' walk from Susukino subway station."),
    ("How many shops are in Sapporo Ramen Yokocho?", "Seventeen, along a 42-metre alley."),
],
"sources": [SRC_RAMEN, SRC_RAMEN_VH],
"related": ["/things-to-do/hokkaido-food/", "/things-to-do/sushi-in-sapporo/", "/things-to-do/sapporo/"],
},
# 15 -----------------------------------------------------------------
{
"path": "/ski/niseko-snow/",
"title": "Niseko Snow Report and Snow Conditions by Month",
"h1": "Niseko snow and conditions by month",
"kicker": "Skiing",
"description": "How much snow Niseko gets (12 to 16 metres a season), what conditions are like each month from December to April, where to check the daily snow report, and when to go for powder.",
"lead": "Niseko United reports an average of 12 to 16 metres of snow a season, most of it falling from December to February as cold air from Siberia crosses the Sea of Japan. January is the peak for deep, dry powder; the snowpack is deepest in late February and March; and spring skiing runs into May at Grand Hirafu and Annupuri.",
"checked": CHECKED,
"facts": [
    ("Average snowfall", "12 to 16 m a season"),
    ("Peak powder", "January"),
    ("2026-27 season", "28 Nov 2026 to 5 May 2027"),
    ("Daily report", "Niseko United website"),
],
"body": """
<h2 id="how-much">How much snow?</h2>
<p>Niseko United's own figures put the average season at 12 to 16 metres. The nearest official weather station, in the town of Kutchan below the resort, averages about 12 metres, and the mountain gets more. Seasons vary widely: a lean year can bring well under 10 metres, a big one more than 15.</p>
<h2 id="months">Month by month</h2>
<ul>
<li><strong>Late November to mid December</strong>: the season opens on 28 November 2026; coverage builds through December, and early-season terrain can be limited.</li>
<li><strong>Late December to January</strong>: the heart of the season, with frequent heavy snowfall and cold, dry powder. Also the busiest period, especially around New Year and Chinese New Year.</li>
<li><strong>February</strong>: still very snowy and cold, with a deep base. Many think it the best month overall.</li>
<li><strong>March</strong>: the deepest snowpack, more sunny days and spring conditions later in the month; night skiing ends on 22 March 2027.</li>
<li><strong>April to early May</strong>: spring skiing on the upper mountain at Grand Hirafu and Annupuri, which are scheduled to close on 5 May 2027.</li>
</ul>
<h2 id="report">Checking the snow report</h2>
<p>Niseko United publishes daily lift status, weather and snow information on its website and app, and the Niseko Avalanche Information is updated each morning for anyone heading through the backcountry gates. See <a href="/ski/niseko-backcountry-gates/">Niseko backcountry gates</a>. Wind is the big variable: upper lifts and the gondolas close in strong wind, sometimes for days.</p>
""" + book(tp("hvg-niseko-snow-klook","https://klook.tpx.lu/cs1rDpNf","Niseko buses and lift deals on Klook"), tp("hvg-niseko-snow-kiwitaxi","https://kiwitaxi.tpx.lu/OiWUTyfa","Book a private airport transfer on Kiwitaxi")) + tours("Niseko", "Niseko lessons and tours") + """
<p>Plan your trip: <a href="/ski/niseko/">skiing in Niseko</a>, <a href="/ski/ski-season-dates/">ski season dates</a> and <a href="/ski/niseko-vs-rusutsu/">Niseko vs Rusutsu</a>.</p>
""",
"faq": [
    ("How much snow does Niseko get?", "Niseko United reports an average of 12 to 16 metres a season."),
    ("What is the best month for powder in Niseko?", "January, followed closely by February."),
    ("When does the 2026-27 Niseko season start and end?", "It opens on 28 November 2026; Grand Hirafu and Annupuri are scheduled to close on 5 May 2027."),
],
"sources": [SRC_NISEKO_BOOKLET, SRC_NISEKO_HOME, ("Niseko United: Niseko Rules", "https://www.niseko.ne.jp/en/niseko/niseko-rules/")],
"related": ["/ski/niseko/", "/ski/ski-season-dates/", "/ski/niseko-vs-rusutsu/"],
},
# 16 -----------------------------------------------------------------
{
"path": "/plan/tokyo-to-sapporo/",
"title": "Tokyo to Sapporo: Flight vs Train, Time and Cost",
"h1": "Tokyo to Sapporo: fly or take the train?",
"kicker": "Plan your trip",
"description": "How to get from Tokyo to Sapporo: flights from Haneda and Narita (about 90 minutes, from low-cost fares), or the Hokkaido Shinkansen and limited express (about 7.5 to 8 hours), with costs and when the train makes sense.",
"lead": "Fly. Tokyo to Sapporo is one of the busiest air routes in the world, with dozens of daily flights of about 90 minutes from Haneda and Narita to New Chitose. The train takes about 7.5 to 8 hours via the Hokkaido Shinkansen and a change at Shin-Hakodate-Hokuto, and costs more unless you have a rail pass, but it suits travellers who want to stop in Hakodate.",
"checked": CHECKED,
"facts": [
    ("Flight time", "About 90 min"),
    ("Airports", "Haneda or Narita to New Chitose"),
    ("Train time", "About 7.5 to 8 h, one change"),
    ("Shinkansen to Sapporo", "Delayed, now late 2030s"),
],
"body": """
<h2 id="fly">Flying</h2>
<p>JAL, ANA, Air Do, Skymark, Peach, Jetstar Japan and Spring Japan all fly Tokyo to Sapporo. Most flights use Haneda; the low-cost carriers fly mostly from Narita and can be very cheap if you book early and travel light. The flight takes about 90 minutes, and from New Chitose the train reaches Sapporo in as little as 33 minutes. See <a href="/plan/new-chitose-airport/">New Chitose Airport</a>.</p>
""" + book(tp("hvg-tokyo-sapporo-aviasales","https://aviasales.tpx.lu/ZW9TeEjj","Search flights from Tokyo to Sapporo on Aviasales")) + """
<h2 id="train">Train</h2>
<p>The Hokkaido Shinkansen runs from Tokyo through the Seikan undersea tunnel to Shin-Hakodate-Hokuto, about 4 hours at fastest. There you change to the Hokuto limited express for about 3.5 hours more to Sapporo, so the whole trip takes about 7.5 to 8 hours. A one-way ticket costs about &yen;27,000 to &yen;28,000. Reserve seats on both trains in busy periods.</p>
<p>The extension of the Shinkansen to Sapporo has been delayed by tunnelling problems; it was due around 2030 and is now expected in the late 2030s.</p>
<h2 id="which">Which to choose</h2>
<ul>
<li><strong>Fly</strong> if Sapporo, Niseko or the ski resorts are your goal. It's faster and usually cheaper.</li>
<li><strong>Take the train</strong> if you have a Japan Rail Pass or JR East pass, want to see the countryside, or want to stop in <a href="/destinations/hakodate/">Hakodate</a> on the way.</li>
<li>In winter, flights are occasionally cancelled in heavy snow; trains can be delayed too. Avoid tight connections to international flights.</li>
</ul>
""" + book(tp("hvg-tokyo-sapporo-klook-railpass","https://klook.tpx.lu/VDX5WBR0","Hokkaido Rail Pass on Klook")),
"faq": [
    ("How long is the flight from Tokyo to Sapporo?", "About 90 minutes from Haneda or Narita to New Chitose."),
    ("Can you take the bullet train from Tokyo to Sapporo?", "Not all the way yet. The Shinkansen ends at Shin-Hakodate-Hokuto; change to the Hokuto limited express for Sapporo, about 7.5 to 8 hours in total."),
    ("Is it cheaper to fly or take the train to Sapporo?", "Flying is usually cheaper, especially with the low-cost airlines from Narita."),
],
"sources": [SRC_JG_TOKYO, SRC_HSK, ("JRPass.com: the Hokkaido Shinkansen", "https://www.jrpass.com/blog/what-is-the-hokkaido-shinkansen?l=en"), SRC_JRH_AIR_EN],
"related": ["/plan/getting-there/", "/plan/new-chitose-airport/", "/destinations/hakodate/"],
},
# 17 -----------------------------------------------------------------
{
"path": "/plan/renting-a-car/",
"title": "Renting a Car in Hokkaido: Permits, Winter Tyres, ETC and Expressway Passes",
"h1": "Renting a car in Hokkaido",
"kicker": "Plan your trip",
"description": "How to rent a car in Hokkaido: the International Driving Permit you need, picking up at New Chitose Airport, winter tyres, ETC cards, the Hokkaido Expressway Pass and tips for driving in snow.",
"lead": "A car is the easiest way to see Hokkaido outside the cities, especially Furano, Biei, Shiretoko and the east. You need your licence plus a 1949 Geneva Convention International Driving Permit (or an official Japanese translation for a few countries). Rental cars come with winter tyres in winter, and an ETC card with the Hokkaido Expressway Pass makes motorway tolls simple.",
"checked": CHECKED,
"facts": [
    ("Permit", "1949 Geneva Convention IDP"),
    ("Pick-up", "New Chitose Airport area"),
    ("Winter", "Snow tyres fitted"),
    ("Tolls", "ETC card; expressway pass for visitors"),
],
"body": """
<h2 id="permit">What you need</h2>
<ul>
<li>Your home driving licence plus an <strong>International Driving Permit</strong> issued under the 1949 Geneva Convention, obtained before you leave home. Permits under the 1968 Vienna Convention are not accepted.</li>
<li>Drivers from a few countries, including Germany, France, Switzerland, Belgium, Monaco and Taiwan, use an official Japanese translation of their licence instead.</li>
<li>Your passport and a credit card at pick-up.</li>
</ul>
<h2 id="pickup">Where to pick up</h2>
<p>Most rental companies have offices near New Chitose Airport, with free shuttle buses from the arrivals hall, and branches in Sapporo, Asahikawa, Hakodate, Kushiro and Memanbetsu. One-way drop-offs between cities are possible but usually cost extra. Compare prices before you book:</p>
""" + book(CARS) + """
<h2 id="tolls">ETC cards and the Hokkaido Expressway Pass</h2>
<p>Rent an <strong>ETC card</strong> with the car so tolls are charged automatically at the gates. Overseas visitors can also buy the <strong>Hokkaido Expressway Pass</strong> from participating rental companies: unlimited use of Hokkaido's expressways for a fixed price over your rental period. Prices rose in recent years and depend on the number of days and the size of car, so check at booking. It pays off if you'll drive long distances on the motorway, for example Sapporo to Asahikawa, Obihiro or Hakodate.</p>
<h2 id="winter">Winter driving</h2>
<p>Hokkaido roads are snowy and icy from about November to April. Rental cars come with snow tyres, and four-wheel drive is worth asking for. Drive slowly, leave long gaps, and watch for black ice on bridges and in tunnels. Read <a href="/plan/driving-in-hokkaido/">driving in Hokkaido</a> before you go.</p>
""",
"faq": [
    ("Do I need an International Driving Permit to rent a car in Japan?", "Yes, a 1949 Geneva Convention permit, unless your country uses an official Japanese translation of your licence instead."),
    ("Do rental cars in Hokkaido have winter tyres?", "Yes, in winter rental cars come with snow tyres; ask for four-wheel drive too."),
    ("What is the Hokkaido Expressway Pass?", "A fixed-price pass for unlimited expressway use in Hokkaido, sold to overseas visitors through participating rental companies with an ETC card."),
],
"sources": [SRC_MPD_IDP, SRC_JNTO_CAR, SRC_HEP],
"related": ["/plan/driving-in-hokkaido/", "/plan/hokkaido-summer-itinerary/", "/plan/getting-around/"],
},
# 18 -----------------------------------------------------------------
{
"path": "/ski/niseko-vs-rusutsu/",
"title": "Niseko vs Rusutsu: Which Hokkaido Ski Resort Is Right for You?",
"h1": "Niseko vs Rusutsu",
"kicker": "Skiing",
"description": "Niseko vs Rusutsu compared: terrain, snow, crowds, nightlife, lift tickets and passes (Ikon at Niseko, Epic at Rusutsu), season dates and who each resort suits.",
"lead": "Niseko is four linked resorts on one mountain with a lively international village, night skiing and the most choice of places to eat and stay. Rusutsu, nearby, is one big resort across three mountains, with superb tree skiing, shorter queues and a quieter, resort-hotel feel. Many visitors stay in Niseko and spend a day or two at Rusutsu.",
"checked": CHECKED,
"facts": [
    ("Niseko pass", "All Mountain; Ikon, Mountain Collective"),
    ("Rusutsu pass", "Hour-based tickets; Epic"),
    ("Niseko season", "28 Nov 2026 to 5 May 2027"),
    ("Rusutsu regular season", "19 Dec 2026 to 14 Mar 2027"),
],
"body": """
<h2 id="compare">At a glance</h2>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Niseko United</th><th>Rusutsu</th></tr></thead>
<tbody>
<tr><td>Layout</td><td>Four resorts on Mt Niseko Annupuri</td><td>One resort, three mountains</td></tr>
<tr><td>Best for</td><td>Powder, nightlife, choice</td><td>Trees, groomers, families, fewer crowds</td></tr>
<tr><td>Village</td><td>Busy Hirafu village, many restaurants and bars</td><td>Resort hotels, little outside them</td></tr>
<tr><td>Lift tickets</td><td>All Mountain pass covers all four</td><td>Sold by the hour; 25-hour ticket &yen;39,000 adult</td></tr>
<tr><td>Multi-resort passes</td><td>Ikon, Mountain Collective</td><td>Epic</td></tr>
<tr><td>Night skiing</td><td>12 Dec 2026 to 22 Mar 2027</td><td>16:00 to 20:00, mid Dec to 30 Mar</td></tr>
</tbody>
</table></div>
<h2 id="niseko">Choose Niseko if&hellip;</h2>
<ul>
<li>You want the classic Japanese powder trip with lots of terrain and backcountry gates.</li>
<li>You want restaurants, bars and shops within walking distance.</li>
<li>You hold an Ikon or Mountain Collective pass.</li>
</ul>
<p>Read <a href="/ski/niseko/">skiing in Niseko</a> and <a href="/ski/niseko-snow/">Niseko snow by month</a>.</p>
<h2 id="rusutsu">Choose Rusutsu if&hellip;</h2>
<ul>
<li>You love tree runs and long, wide groomed slopes with short lift lines.</li>
<li>You're travelling with children and want ski-in, ski-out hotels and kids' lessons in one place.</li>
<li>You hold an Epic Pass.</li>
</ul>
<p>Read <a href="/ski/rusutsu/">skiing in Rusutsu</a>.</p>
<h2 id="both">Doing both</h2>
<p>Rusutsu is close enough to Niseko for a day trip by car or shuttle. A common plan is a week based in Niseko with one or two days at Rusutsu when the wind closes Niseko's upper lifts.</p>
""" + book(tp("hvg-niseko-rusutsu-kiwitaxi","https://kiwitaxi.tpx.lu/TGFcI1mF","Book a private airport transfer on Kiwitaxi"), tp("hvg-niseko-rusutsu-klook","https://klook.tpx.lu/dJBVY364","Niseko and Rusutsu deals on Klook")) + tours("Niseko Rusutsu", "Niseko and Rusutsu lessons and tours"),
"faq": [
    ("Is Niseko or Rusutsu better?", "Niseko for variety, backcountry and nightlife; Rusutsu for tree skiing, shorter lines and a quieter, family-friendly resort."),
    ("Is Rusutsu on the Epic Pass?", "Yes. Niseko United accepts the Ikon and Mountain Collective passes instead."),
    ("Can you ski Rusutsu from Niseko?", "Yes, as a day trip by car or shuttle."),
],
"sources": [SRC_NISEKO_PASS, SRC_NISEKO_HOME, SRC_RUSUTSU, ("Japan Ski Experience: Japan lift passes", "https://japanskiexperience.com/blog/your-complete-guide-to-japan-ski-resort-lift-passes/")],
"related": ["/ski/niseko/", "/ski/rusutsu/", "/ski/best-ski-resorts-hokkaido/"],
},
# 19 -----------------------------------------------------------------
{
"path": "/plan/hokkaido-summer-itinerary/",
"title": "Hokkaido Summer Itinerary: 7 Days by Car from Sapporo",
"h1": "Hokkaido summer itinerary: 7 days",
"kicker": "Plan your trip",
"description": "A 7-day Hokkaido road trip for summer: Sapporo, Otaru, Furano's lavender, Biei, Asahidake, Shiretoko and Kushiro, with driving times, timing tips and where each stop fits.",
"lead": "Summer is Hokkaido's best road-trip season: mild weather, open mountain roads and long days. In seven days you can see Sapporo and Otaru, Furano's lavender (peak mid July to early August), Biei's hills, Asahidake in the Daisetsuzan mountains, and the wild Shiretoko peninsula, finishing in Kushiro. Rent a car from day 3.",
"checked": CHECKED,
"facts": [
    ("Best months", "Late June to September"),
    ("Lavender peak", "Mid July to early August"),
    ("Car needed", "From day 3"),
    ("Finish", "Fly out of Kushiro or Memanbetsu"),
],
"body": """
<h2 id="plan">The plan</h2>
<ol>
<li><strong>Day 1: Sapporo.</strong> Arrive at New Chitose, train into the city. Odori Park, the beer garden in late July and August, ramen in Susukino. See <a href="/things-to-do/sapporo/">things to do in Sapporo</a>.</li>
<li><strong>Day 2: Otaru.</strong> Day trip by train (about 40 minutes): the canal, glassworks and sushi. See <a href="/destinations/otaru/">Otaru</a>.</li>
<li><strong>Day 3: Furano.</strong> Pick up a car and drive to Furano (about 2 hours). Farm Tomita and the lavender fields; go early in the day. See <a href="/things-to-do/furano-lavender/">Furano lavender</a>.</li>
<li><strong>Day 4: Biei and Asahidake.</strong> Biei's patchwork hills and the Blue Pond, then the ropeway up Asahidake for alpine walks among the steam vents. See <a href="/destinations/furano-and-biei/">Furano and Biei</a> and <a href="/destinations/asahikawa/">Asahikawa</a>.</li>
<li><strong>Day 5: to Shiretoko.</strong> A long driving day east to Utoro (allow most of the day), via Sounkyo gorge.</li>
<li><strong>Day 6: Shiretoko.</strong> The Five Lakes boardwalk (free) or a guided walk on the ground trail, and a boat cruise along the cliffs. See <a href="/destinations/shiretoko/">Shiretoko</a>.</li>
<li><strong>Day 7: Kushiro.</strong> Drive south via Lake Mashu and Lake Akan to the Kushiro Wetlands, then fly home from Kushiro or Memanbetsu, or take the train back to Sapporo.</li>
</ol>
""" + book(CARS, tp("hvg-summer-klook","https://klook.tpx.lu/AxWLjWrV","Furano and Biei tours on Klook")) + tours("Furano Biei", "Furano and Biei tours") + """
<h2 id="tips">Tips</h2>
<ul>
<li>Book cars and hotels early for July and August, especially in Furano during lavender season.</li>
<li>Distances are long and speed limits low; don't plan more than three or four hours of driving on most days. Read <a href="/plan/driving-in-hokkaido/">driving in Hokkaido</a>.</li>
<li>Shiretoko is brown bear country: follow the rules on the Five Lakes trail and never leave food out.</li>
<li>Shorter trip? Cut days 5 to 7 and loop back to Sapporo from Asahikawa.</li>
<li>Prefer the train? Swap the east for <a href="/destinations/hakodate/">Hakodate</a> and <a href="/destinations/lake-toya/">Lake Toya</a>, with its summer fireworks.</li>
</ul>
""",
"faq": [
    ("How many days do you need in Hokkaido in summer?", "Seven days covers Sapporo, Otaru, Furano and Biei, and Shiretoko by car; five days is enough without the far east."),
    ("When is lavender season in Furano?", "Usually mid July to early August at peak, starting in late June."),
    ("Do you need a car in Hokkaido in summer?", "Outside Sapporo, Otaru and Hakodate, a car makes the trip much easier."),
],
"sources": [SRC_LAVENDER, SRC_GOKO, SRC_ASAHIDAKE, SRC_JNTO_CAR],
"related": ["/plan/renting-a-car/", "/things-to-do/furano-lavender/", "/destinations/shiretoko/"],
},
# 20 -----------------------------------------------------------------
{
"path": "/ski/skiing-with-kids/",
"title": "Skiing in Hokkaido with Kids: Best Resorts, Lift Tickets and Lessons",
"h1": "Skiing in Hokkaido with kids",
"kicker": "Skiing",
"description": "Planning a family ski trip to Hokkaido: the best resorts for children (Rusutsu, Niseko, Furano, Kiroro, Tomamu and the Sapporo hills), child lift ticket ages, kids' ski schools and practical tips.",
"lead": "Hokkaido is excellent for a family ski trip: soft snow is forgiving for beginners, the resorts run English-language kids' schools, and children's lift tickets usually cover ages 4 to 12. Rusutsu and Niseko are the most popular family choices; Tomamu, Kiroro and Furano are quieter; and the Sapporo hills are easy day trips from the city.",
"checked": CHECKED,
"facts": [
    ("Child ticket age", "Usually 4 to 12"),
    ("Under 4", "Free at many resorts"),
    ("Rusutsu kids' school", "29 Nov to 31 Mar (2025-26)"),
    ("Busiest weeks", "New Year and Chinese New Year"),
],
"body": """
<h2 id="resorts">The best resorts for families</h2>
<ul>
<li><strong><a href="/ski/rusutsu/">Rusutsu</a></strong>: one resort with hotels at the base, long, wide groomed runs, a kids' snow park and a ski school with lessons for children. Child tickets cover ages 4 to 12.</li>
<li><strong><a href="/ski/niseko/">Niseko</a></strong>: the most choice of ski schools, childcare and family accommodation, spread across four resorts. Hanazono and Annupuri have gentle learning areas. Child passes cover ages 4 to 12; younger children ski free with a ticket from the counter.</li>
<li><strong><a href="/ski/tomamu/">Tomamu</a></strong> and <strong><a href="/ski/kiroro/">Kiroro</a></strong>: self-contained resorts with big hotels, indoor pools and kids' clubs.</li>
<li><strong><a href="/ski/furano/">Furano</a></strong>: a real town with restaurants, and quieter slopes than Niseko.</li>
<li><strong><a href="/ski/sapporo-ski-resorts/">Sapporo Teine and Kokusai</a></strong>: day trips from a city base, good for a first taste.</li>
</ul>
""" + tours("Niseko kids ski lesson", "Kids' ski lessons") + """
<h2 id="tickets">Lift tickets and ages</h2>
<p>Most Hokkaido resorts price child tickets for ages 4 to 12, with teen or youth rates up to 15 or 18. At Niseko United, children not yet at school ski free, but you must bring them to the ticket counter for the free pass. At Rusutsu, tickets are sold by the hour, which suits families who ski half-days. Check each resort's current prices on its page.</p>
<h2 id="lessons">Ski school</h2>
<p>Book kids' lessons when you book flights for the New Year and Chinese New Year weeks, when classes and private instructors sell out. Most international schools take children from about age 3 or 4. Rusutsu's kids' school ran from 29 November 2025 to 31 March 2026 last season.</p>
<h2 id="tips">Family tips</h2>
<ul>
<li>Choose ski-in, ski-out or a short shuttle ride: carrying children's gear through the snow is hard work.</li>
<li>Pack proper waterproof mittens, a neck warmer and a helmet; rental shops carry children's helmets. See <a href="/plan/what-to-pack-for-winter/">what to pack</a>.</li>
<li>Book a private transfer from the airport to avoid the long bus with tired children.</li>
<li>Build in a non-ski day: snow tubing, a dog-sled ride or an onsen.</li>
</ul>
""" + book(tp("hvg-kids-kiwitaxi","https://kiwitaxi.tpx.lu/rGwzacc0","Book a private airport transfer on Kiwitaxi"), tp("hvg-kids-klook","https://klook.tpx.lu/CTixG2WP","Ski lessons and passes for kids on Klook")),
"faq": [
    ("What is the best ski resort in Hokkaido for families?", "Rusutsu and Niseko are the most popular; Tomamu, Kiroro and Furano are quieter alternatives with family facilities."),
    ("What age is a child lift ticket in Hokkaido?", "Usually ages 4 to 12; children under 4 or not yet at school often ski free."),
    ("Do Hokkaido ski schools teach in English?", "Yes. The main resorts run English-language ski schools for children, but book early for peak weeks."),
],
"sources": [SRC_HANAZONO_TIX, ("Vacation Niseko: lift passes", "https://vacationniseko.com/en/services/winter/lift-passes/"), SRC_RUSUTSU, SRC_RUSUTSU_KIDS],
"related": ["/ski/best-ski-resorts-hokkaido/", "/ski/niseko-vs-rusutsu/", "/ski/planning-a-ski-trip/"],
},
]
