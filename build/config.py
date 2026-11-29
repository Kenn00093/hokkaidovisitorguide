"""Site-wide settings for HokkaidoVisitorGuide.com."""

SITE_NAME = "Hokkaido Visitor Guide"
SITE_URL = "https://hokkaidovisitorguide.com"
SITE_TAGLINE = "A practical, up-to-date guide to skiing and travelling in Hokkaido"
LANG = "en-CA"

# While False, every page is noindex. Flip to True at launch (and submit the sitemap).
SITE_LIVE = False

NAV = [
    ("/plan/", "Plan your trip"),
    ("/ski/", "Skiing"),
    ("/destinations/", "Destinations"),
    ("/things-to-do/", "Things to do"),
    ("/where-to-stay/", "Where to stay"),
]

SECTIONS = {
    "plan": ("Plan your trip", "/plan/"),
    "ski": ("Skiing", "/ski/"),
    "destinations": ("Destinations", "/destinations/"),
    "things-to-do": ("Things to do", "/things-to-do/"),
    "where-to-stay": ("Where to stay", "/where-to-stay/"),
}
