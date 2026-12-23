"""Short <title> tags (about 60 characters) so Google does not cut them off. Page headings are unchanged."""
import html

from config import SITE_NAME

SHORT_TITLES = {
    '/': 'Hokkaido Visitor Guide: Skiing, Sapporo and Travel',
    '/destinations/asahikawa/': 'Asahikawa and Asahiyama Zoo: Penguin Walk and Hours',
    '/destinations/hakodate/': 'Hakodate Travel Guide: Night View and Morning Market',
    '/destinations/': 'Hokkaido Destinations: Sapporo, Otaru, Hakodate, Furano',
    '/destinations/noboribetsu/': 'Noboribetsu Onsen: Hell Valley, Day Baths, Getting There',
    '/destinations/otaru/': 'Otaru Day Trip from Sapporo: Canal and Snow Light Path',
    '/plan/best-time-to-visit/': 'Best Time to Visit Hokkaido: Skiing, Festivals, Lavender',
    '/plan/driving-in-hokkaido/': 'Driving in Hokkaido: Permits, Winter Roads and Car Rental',
    '/plan/getting-around/': 'Getting Around Hokkaido: Rail Pass, Trains and Driving',
    '/plan/getting-there/': 'How to Get to Hokkaido: Flights and the Train from Tokyo',
    '/plan/getting-your-mail/': 'How to Get Your Mail in Hokkaido: Post, Hotels, Mailboxes',
    '/plan/hokkaido-winter-itinerary/': 'Hokkaido Winter Itinerary: 7 Days of Snow and Festivals',
    '/plan/new-chitose-airport/': 'New Chitose Airport Guide: Trains to Sapporo, Buses, Food',
    '/plan/renting-a-car/': 'Renting a Car in Hokkaido: Permits, Winter Tyres and ETC',
    '/plan/travel-insurance/': 'Travel Insurance for Hokkaido and Ski Trips: What to Check',
    '/plan/weather/': 'Hokkaido Weather by Month: Temperatures and Snow',
    '/plan/what-to-pack-for-winter/': 'What to Pack for Hokkaido in Winter: Snow and City',
    '/ski/best-ski-resorts-hokkaido/': 'Best Ski Resorts in Hokkaido Compared: Niseko and More',
    '/ski/furano/': 'Furano Ski Guide 2026-27: Lift Tickets and Season Dates',
    '/ski/kiroro/': 'Kiroro Ski Guide 2026-27: Season Dates and Passes',
    '/ski/new-chitose-to-niseko/': 'New Chitose Airport to Niseko: Bus, Transfer, Train or Car',
    '/ski/niseko-backcountry-gates/': 'Niseko Backcountry Gates and the Niseko Rules Explained',
    '/ski/niseko/': 'Niseko Ski Guide 2026-27: Passes, Dates and the Four Areas',
    '/ski/planning-a-ski-trip/': 'Planning a Hokkaido Ski Trip: Passes, Rentals and Budget',
    '/ski/rusutsu/': 'Rusutsu Ski Guide 2026-27: Lift Tickets and Tree Runs',
    '/ski/sapporo-ski-resorts/': 'Skiing from Sapporo: Teine, Kokusai and Day Trips',
    '/ski/ski-season-dates/': 'Hokkaido Ski Season Dates 2026-27 by Resort',
    '/ski/skiing-with-kids/': 'Skiing in Hokkaido with Kids: Best Resorts and Lessons',
    '/ski/tomamu/': 'Tomamu Ski Guide 2026-27: Lift Tickets and Ice Village',
    '/things-to-do/drift-ice/': 'Hokkaido Drift Ice: Abashiri Icebreaker and When to Go',
    '/things-to-do/furano-lavender/': 'Furano Lavender Season: When It Peaks and Farm Tomita',
    '/things-to-do/': 'Things to Do in Hokkaido: Drift Ice, Lavender, Festivals',
    '/things-to-do/jozankei-onsen/': 'Jozankei Onsen Day Trip from Sapporo: Buses and Baths',
    '/things-to-do/odori-park/': 'Odori Park, Sapporo: Snow Festival, Lilacs, Beer Garden',
    '/things-to-do/sapporo-beer-museum/': 'Sapporo Beer Museum: Entry, Tour Price and Beer Garden',
    '/things-to-do/sapporo-landmarks/': 'Sapporo Landmarks: Clock Tower, Hokkaido Shrine, Mt Moiwa',
    '/things-to-do/shopping-in-sapporo/': 'Shopping in Sapporo: Tanukikoji, Malls and Outlets',
    '/things-to-do/winter-festivals/': 'Hokkaido Winter Festivals 2027: Sapporo, Otaru and More',
    '/where-to-stay/niseko/': 'Where to Stay in Niseko: Hirafu, Annupuri and Other Areas',
}


def short_title(path, title):
    """Title tag text: a short version where one is set, and the site name only when it fits (Google shows it anyway)."""
    title = SHORT_TITLES.get(path, title)
    full = title if SITE_NAME in title else f"{title} | {SITE_NAME}"
    return full if len(html.unescape(full)) <= 62 else title.replace(f" | {SITE_NAME}", "")
