"""Booking.com links through CJ Affiliate (approved 10 Dec 2026, advertiser Booking.com LATAM 7864342).

Deep links: https://www.kqzyfj.com/click-<site PID>-<link AID>?url=<Booking.com page>.
tracking.py adds sid=<site code>-<page> to every CJ link at build time.
"""
import urllib.parse as _up

CJ_PID = "101955741"      # this site's CJ promotional property ID
CJ_AID = "17293137"     # Booking.com LATAM evergreen deep link
_AFF = 'rel="sponsored nofollow noopener" target="_blank"'


def booking_url(place=None):
    """Booking.com search results for a place (or the home page)."""
    dest = "https://www.booking.com/"
    if place:
        dest = "https://www.booking.com/searchresults.html?ss=" + _up.quote_plus(place)
    return f"https://www.kqzyfj.com/click-{CJ_PID}-{CJ_AID}?url=" + _up.quote(dest, safe="")


def booking_link(place, text):
    return f'<a href="{booking_url(place)}" {_AFF}>{text}</a>'


def _box(place, what):
    return (f'<p class="book">Compare {what} on {booking_link(place, "Booking.com")}, '
            'with recent guest reviews and the cancellation terms shown before you book.</p>')


# Booking.com boxes appended to page bodies at build time (build.py).
STAY = {path: _box(place, what) for path, place, what in [
    ("/where-to-stay/niseko/", "Niseko, Hokkaido", "places to stay in Hirafu, Hanazono, Niseko Village and Kutchan"),
    ("/where-to-stay/sapporo/", "Sapporo, Hokkaido", "hotels in Sapporo"),
    ("/ski/niseko/", "Niseko, Hokkaido", "ski accommodation in Niseko"),
    ("/ski/rusutsu/", "Rusutsu, Hokkaido", "hotels at Rusutsu"),
    ("/ski/furano/", "Furano, Hokkaido", "hotels in Furano"),
    ("/ski/kiroro/", "Kiroro, Hokkaido", "hotels at Kiroro"),
    ("/ski/tomamu/", "Tomamu, Hokkaido", "hotels at Tomamu"),
    ("/destinations/sapporo/", "Sapporo, Hokkaido", "hotels in Sapporo"),
    ("/destinations/otaru/", "Otaru, Hokkaido", "hotels and ryokan in Otaru"),
    ("/destinations/hakodate/", "Hakodate, Hokkaido", "hotels in Hakodate"),
    ("/destinations/furano-and-biei/", "Furano, Hokkaido", "places to stay in Furano and Biei"),
    ("/destinations/asahikawa/", "Asahikawa, Hokkaido", "hotels in Asahikawa"),
    ("/destinations/noboribetsu/", "Noboribetsu, Hokkaido", "onsen hotels in Noboribetsu"),
    ("/destinations/lake-toya/", "Lake Toya, Hokkaido", "onsen hotels at Lake Toya"),
    ("/destinations/shiretoko/", "Utoro, Shari, Hokkaido", "places to stay in Utoro"),
    ("/things-to-do/jozankei-onsen/", "Jozankei, Sapporo", "onsen hotels in Jozankei"),
    ("/things-to-do/sapporo-snow-festival/", "Sapporo, Hokkaido", "hotels in Sapporo for the festival (book early)"),
    ("/plan/new-chitose-airport/", "New Chitose Airport, Hokkaido", "hotels near New Chitose Airport"),
    ('/where-to-stay/', 'Hokkaido, Japan', 'hotels across Hokkaido'),
    ('/ski/planning-a-ski-trip/', 'Niseko, Hokkaido', 'ski accommodation in Niseko and other resorts'),
    ('/ski/best-ski-resorts-hokkaido/', 'Hokkaido, Japan', 'ski hotels across Hokkaido'),
    ('/ski/niseko-vs-rusutsu/', 'Niseko, Hokkaido', 'places to stay in Niseko'),
    ('/ski/skiing-with-kids/', 'Rusutsu, Hokkaido', 'family hotels at Rusutsu'),
    ('/ski/sapporo-ski-resorts/', 'Sapporo, Hokkaido', 'hotels in Sapporo'),
    ('/plan/hokkaido-winter-itinerary/', 'Hokkaido, Japan', 'hotels for each stop on your route'),
    ('/plan/hokkaido-summer-itinerary/', 'Hokkaido, Japan', 'hotels for each stop on your route'),
    ('/things-to-do/sapporo/', 'Sapporo, Hokkaido', 'hotels in Sapporo'),
    ('/things-to-do/drift-ice/', 'Abashiri, Hokkaido', 'hotels in Abashiri'),
    ('/things-to-do/furano-lavender/', 'Furano, Hokkaido', 'hotels in Furano for lavender season'),
]}
