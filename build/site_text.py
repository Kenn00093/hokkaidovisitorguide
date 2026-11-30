"""Home page, section hubs, About and Privacy text for HokkaidoVisitorGuide.com."""

SITE_NAME = "Hokkaido Visitor Guide"

# Hero photo to be chosen from Wikimedia Commons (verify licence) before launch.
HOME_IMG_DATA = {"title": "Mount Yōtei from Niseko Annupuri (33253188670).jpg", "license": "CC BY 2.0", "artist": "MIKI Yoshihito", "w": 1280, "h": 720, "alt": "Snow-covered Mount Yōtei seen across the ski slopes of Niseko Annupuri"}

HOME_TITLE = "Hokkaido Visitor Guide: Skiing, Sapporo and Travelling in Hokkaido"
HOME_DESC = ("A practical, up-to-date guide to Hokkaido: Niseko and the other ski resorts, Sapporo, the Snow Festival, "
             "Otaru, Furano's lavender and getting around, with every price and date checked.")

HOME_HTML = """
<section class="hero">
  <div class="wrap hero-inner">
    <p class="kicker">Hokkaido travel and ski guide</p>
    <h1>Hokkaido, planned properly</h1>
    <p class="lead">Powder skiing at Niseko, Rusutsu and Furano, the Sapporo Snow Festival, Otaru's canal, drift ice and summer lavender. Every price, season date and booking rule is checked against official sources and dated, so you can plan with confidence.</p>
    {figure}
  </div>
</section>
<section class="wrap answer" aria-labelledby="quick-title">
  <h2 id="quick-title">Hokkaido in one paragraph</h2>
  <p>Hokkaido is Japan's northernmost main island, about a 90-minute flight from Tokyo. Most visitors fly into New Chitose Airport near Sapporo. In winter it has some of the world's most reliable powder snow, with Niseko, Rusutsu, Kiroro, Furano and Tomamu the best-known resorts, and Sapporo's Snow Festival in early February. In summer it is cool and green, with flower fields around Furano and Biei, national parks and road trips. Trains link the main cities, but a car opens up the countryside, and in winter you need to be confident on snow.</p>
</section>
<section class="wrap" style="margin-top:44px;padding-bottom:56px" aria-labelledby="guides-title">
  <h2 id="guides-title">Latest guides</h2>
  <ul class="cards">{cards}</ul>
</section>
"""

HUBS = {
    "/plan/": ("Plan your Hokkaido trip", "Plan Your Hokkaido Trip: When to Go, Flights, Trains and Cars | " + SITE_NAME,
        "Everything to sort before you travel to Hokkaido: the best time to visit, flights to New Chitose, rail passes, winter driving, eSIMs and insurance.",
        "<p>Start with <a href=\"/plan/best-time-to-visit/\">when to go</a>, then sort <a href=\"/plan/getting-there/\">flights</a> and decide how you'll <a href=\"/plan/getting-around/\">get around</a>. These guides cover the practical side of a Hokkaido trip, summer or winter.</p>",
        ("plan",)),
    "/ski/": ("Skiing in Hokkaido", "Skiing in Hokkaido: Niseko, Rusutsu, Furano, Kiroro and Tomamu | " + SITE_NAME,
        "Hokkaido ski guides: Niseko, Rusutsu, Kiroro, Furano, Tomamu and Sapporo's city slopes, with 2026-27 season dates, lift passes and transfers.",
        "<p>Hokkaido's ski season usually runs from late November to early May, with the deepest, lightest snow from late December to February. Start with <a href=\"/ski/best-ski-resorts-hokkaido/\">the best resorts compared</a>, then read the resort guides below.</p>",
        ("ski",)),
    "/destinations/": ("Hokkaido destinations", "Hokkaido Destinations: Sapporo, Otaru, Hakodate, Furano and Biei | " + SITE_NAME,
        "Guides to Hokkaido's main destinations: Sapporo, Otaru, Hakodate, and Furano and Biei, with what to see and how to get there.",
        "<p>Most trips start in Sapporo, Hokkaido's capital. Otaru is a short train ride west, Hakodate is the southern gateway from Honshu, and Furano and Biei are the summer flower-field country in the centre of the island.</p>",
        ("destinations",)),
    "/things-to-do/": ("Things to do in Hokkaido", "Things to Do in Hokkaido: Drift Ice, Lavender, Festivals and More | " + SITE_NAME,
        "The best things to do in Hokkaido through the year: drift ice cruises, the Snow Festival, Furano's lavender fields, onsen and food.",
        "<p>From winter drift ice and snow festivals to summer flower fields, these guides cover what's worth your time in Hokkaido.</p>",
        ("things-to-do",)),
    "/where-to-stay/": ("Where to stay in Hokkaido", "Where to Stay in Hokkaido: Niseko, Sapporo and the Ski Areas | " + SITE_NAME,
        "Where to base yourself in Hokkaido: the Niseko villages, central Sapporo, and ski-in, ski-out resorts, with what each area suits.",
        "<p>Where you stay shapes a Hokkaido trip more than almost anything else, especially in ski season. Start with <a href=\"/where-to-stay/niseko/\">where to stay in Niseko</a>.</p>",
        ("where-to-stay",)),
}

ABOUT = """
<p>Hokkaido Visitor Guide is a practical travel and ski guide to Hokkaido, Japan's northernmost main island, published by <a href="https://nortongm.com/" rel="noopener">NGM Holdings Inc</a>.</p>
<h2 id="standards">How we keep it accurate</h2>
<ul>
  <li>Every price, season date and booking rule comes from the official source where one exists, and each page lists its sources.</li>
  <li>Every page shows the date its facts were last checked.</li>
  <li>Ski resorts publish next season's prices at different times. Where a price for the coming season isn't out yet, we say so rather than guess.</li>
</ul>
<h2 id="disclosure">Disclosure</h2>
<p>Some links on this site are affiliate links to booking sites such as tour, ticket, transfer, eSIM and car rental providers. If you book through them we may earn a commission, at no extra cost to you. Partners never pay to change what a guide says.</p>
"""

PRIVACY = """
<p>This site does not use cookies or advertising networks.</p>
<h2 id="analytics">Visitor statistics</h2>
<p>We use Cloudflare Web Analytics to count page views and see which guides are read. It does not use cookies and does not track you across other sites.</p>
<h2 id="logs">Server logs</h2>
<p>Our hosting provider, Cloudflare, may keep standard technical logs (such as IP addresses) for security and performance.</p>
<h2 id="photos">Photos</h2>
<p>Photos on our guides are freely licensed images from Wikimedia Commons, credited under each photo. They load from Wikimedia's servers, which may log standard technical data such as your IP address under the <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy" rel="noopener" target="_blank">Wikimedia privacy policy</a>.</p>
<h2 id="links">Links to other sites</h2>
<p>Booking partners and other external sites have their own privacy policies.</p>
"""
