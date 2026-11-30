"""The stories on the page: Sunday 29 November 2026.

Every item happened, or was first reported, on 29 November 2026 (any time
zone) and names its source. Tiers: OFFICIAL = an authority's own record,
CONFIRMED = two or more outlets, REPORTED = one outlet or witnesses,
CLAIM = one side's word, unverified. Stories of 28 or 30 November are left
out and named in DATE_CHECK.
"""

DATE_LINE = "Sunday 29 November 2026"
DECK = "Spain's right wins a majority · Iran claims three tankers mined in Hormuz · Zelensky offers to stop at the front line"

# key: (label on the page, colour)
REGIONS = {
    "weur": ("W. EUROPE", "#1f4e8c"),
    "eeur": ("E. EUROPE", "#4a6fa5"),
    "meast": ("MIDDLE EAST", "#a5371f"),
    "nafr": ("N. AFRICA", "#b5651d"),
    "safr": ("E. & C. AFRICA", "#8a5a00"),
    "sasia": ("S. ASIA", "#7a3b8f"),
    "seasia": ("SE ASIA", "#00796b"),
    "easia": ("E. ASIA", "#b0304f"),
    "casia": ("C. ASIA", "#5d6b2e"),
    "oce": ("OCEANIA", "#00838f"),
    "nam": ("N. AMERICA", "#37474f"),
    "latam": ("S. AMERICA", "#c2571a"),
    "carib": ("CARIBBEAN", "#d17a00"),
    "world": ("WORLDWIDE", "#555555"),
}
REGION_ORDER = ["weur", "eeur", "meast", "nafr", "safr", "sasia", "seasia", "easia", "casia", "oce", "nam", "latam", "carib", "world"]

STATS = [
    ("186", "of 350 seats for Spain's right; a majority is 176"),
    ("3", "tankers Iran says hit mines in Hormuz, unverified"),
    ("101", "of 140 Russian drones downed overnight, Kyiv says"),
    ("54.3%", "of Swiss voters back easier arms exports"),
    ("6,025", "Ebola deaths in DR Congo's outbreak so far"),
    ("40–34", "France beat South Africa in the rugby final"),
]

TIMELINE = [
    ("10:01", "Iran claims 2 tankers"),
    ("11:00", "Swiss polls close"),
    ("15:47", "Cygnus lifts off"),
    ("19:00", "Spain's polls close"),
    ("20:25", "3rd tanker claim"),
    ("21:20", "Shenzhou-23 lands"),
    ("22:00", "Ecuador polls close"),
    ("22:03", "Sánchez concedes"),
]

LEAD = {
    "region": "weur", "place": "Madrid", "field": "Election", "tier": "OFFICIAL", "tag": "RIGHT WINS 186 OF 350",
    "head": "Spain's right wins 186 of 350 seats; Sánchez concedes",
    "bar": [("PP+UPN 134", 134, "#1d5fa8"), ("Vox 52", 52, "#5aa02c"), ("48", 48, "#8e8e8e"), ("PSOE 116", 116, "#c8312b")],
    "body": "134 + 52 = 186,|ten past the 176-seat majority. Turnout about 79.5%, the highest since 1982.",
    "why": "It ends Pedro Sánchez's run as prime minister since 2018. Feijóo's PP needs Vox's 52 seats to govern.",
    "src": "19:00 UTC polls close · 22:03 UTC concession · Interior Ministry count · El País · BBC · AP",
    "scene": "spain", "pin": (-3.7, 40.4, -12, 4), "pinname": "Madrid",
}

CARDS = [
    {
        "region": "meast", "place": "Strait of Hormuz", "field": "Shipping", "tier": "CLAIM", "tag": "3 TANKERS, IRAN SAYS",
        "head": "Iran's Guards say 3 tankers hit mines in Hormuz",
        "body": "Not verified:|two at 10:01 UTC, a third at 20:25. No ship is named.",
        "src": "Sun 29 Nov · IRGC via IRNA, Tasnim · Al Jazeera",
        "scene": "hormuz", "pin": (56.3, 26.5, 8, 12), "pinname": "Hormuz",
    },
    {
        "region": "eeur", "place": "Kyiv", "field": "War and peace", "tier": "CONFIRMED", "tag": "CEASEFIRE OFFER",
        "head": "Zelensky offers to halt the war on the front line",
        "body": "“Let's stop here and go to diplomacy,”|he tells Al Jazeera.",
        "src": "Sun 29 Nov · Al Jazeera interview · Ukrinform",
        "scene": "frontline", "pin": (30.5, 50.4, 12, -9), "pinname": "Kyiv",
    },
    {
        "region": "safr", "place": "DR Congo", "field": "Health", "tier": "CONFIRMED", "tag": "6,025 DEAD",
        "head": "Ebola deaths in Congo's outbreak pass 6,000",
        "body": "6,025 dead|in the outbreak so far, health officials say.",
        "src": "Sun 29 Nov · health officials · AFP · Reuters",
        "scene": "ebola", "pin": (23.6, -2.9, 10, 8), "pinname": "DR Congo",
    },
    {
        "region": "weur", "place": "Bern", "field": "Referendum", "tier": "OFFICIAL", "tag": "54.3% YES",
        "head": "Swiss voters ease limits on arms exports",
        "body": "54.3% yes.|Fireworks curbs pass too; a VAT rise for pensions fails.",
        "src": "11:00 UTC polls close · Federal Chancellery",
        "scene": "swiss", "pin": (7.4, 46.9, -10, -11), "pinname": "Bern",
    },
    {
        "region": "meast", "place": "Jerusalem", "field": "Security", "tier": "OFFICIAL", "tag": "PILOT APPROVED",
        "head": "Israel backs pilot entry of the Gaza stabilisation force",
        "body": "Its task:|disarm Hamas. Only Ben-Gvir votes against.",
        "src": "Sun 29 Nov · Israeli cabinet · Al Jazeera",
        "scene": "gaza", "pin": (35.2, 31.8, -13, 6), "pinname": "Jerusalem",
    },
    {
        "region": "sasia", "place": "Kohlu, Pakistan", "field": "Attack", "tier": "CONFIRMED", "tag": "11 KILLED",
        "head": "Gunmen kill 11 coal miners in Balochistan",
        "body": "11 dead|at the Chamalang mines; no group has claimed it.",
        "src": "Sun 29 Nov · Kohlu police · Dawn · Al Jazeera",
        "scene": "miners", "pin": (69.2, 29.9, 12, 4), "pinname": "Kohlu",
    },
    {
        "region": "safr", "place": "West Kordofan, Sudan", "field": "War", "tier": "REPORTED", "tag": "14 KILLED",
        "head": "Drone strikes kill 14 civilians in Sudan",
        "body": "8 in a car,|6 at a market restaurant, a local monitor says.",
        "src": "Sun 29 Nov · Radio Dabanga · Kordofan monitor",
        "scene": "sudan", "pin": (28.5, 12.0, 0, 6), "pinname": "W. Kordofan",
    },
    {
        "region": "seasia", "place": "Pyin Oo Lwin", "field": "Bus crash", "tier": "CONFIRMED", "tag": "22 KILLED",
        "head": "Bus plunges into a ravine in Myanmar, killing 22",
        "body": "14 hurt|of 36 aboard on a mountain road, rescuers say.",
        "src": "Sun 29 Nov · Myanmar Fire Services · Xinhua",
        "scene": "ravine", "pin": (96.5, 22.0, 11, 9), "pinname": "Pyin Oo Lwin",
    },
    {
        "region": "easia", "place": "Inner Mongolia", "field": "Space", "tier": "OFFICIAL", "tag": "LANDED 21:20 UTC",
        "head": "Shenzhou-23 lands with Pakistan's first astronaut",
        "body": "Zeeshan Ali,|the first foreign astronaut on a Chinese mission.",
        "src": "about 21:20 UTC · CMSA · Xinhua",
        "scene": "capsule", "pin": (100.3, 41.1, 8, -9), "pinname": "Inner Mongolia",
    },
    {
        "region": "weur", "place": "Bologna", "field": "Tennis", "tier": "OFFICIAL", "tag": "ITALY 2–1 SPAIN",
        "head": "Italy beat Spain for a fourth straight Davis Cup",
        "body": "Deciding doubles:|Musetti and Vavassori win 6–2, 7–5.",
        "src": "Sun 29 Nov · ITF, daviscup.com",
        "scene": "tennis", "pin": (11.3, 44.5, 7, -15), "pinname": "Bologna",
    },
    {
        "region": "weur", "place": "Twickenham, London", "field": "Rugby", "tier": "OFFICIAL", "tag": "FRANCE 40–34",
        "head": "France beat South Africa to win rugby's Nations title",
        "body": "40–34|at Twickenham in the new Nations Championship's first final.",
        "src": "Sun 29 Nov · World Rugby · match reports",
        "scene": "rugby", "pin": (-0.3, 51.5, -12, -9), "pinname": "London",
    },
    {
        "region": "latam", "place": "Quito", "field": "Election", "tier": "REPORTED", "tag": "PARTIAL COUNT",
        "head": "Ecuador votes for mayors; Quito's Muñoz re-elected",
        "body": "39.9%|for Pabel Muñoz in the partial count on Sunday night.",
        "src": "22:00 UTC polls close · CNE partial count",
        "scene": "ecuador", "pin": (-78.5, -0.2, -12, 3), "pinname": "Quito",
    },
]

ALSO = [
    {"place": "Comrat", "text": "Stoianoglo wins Gagauzia run-off, 58.7%", "src": "CEC", "tier": "OFFICIAL", "region": "eeur", "field": "Election", "at": (28.7, 46.3)},
    {"place": "Tirana", "text": "second day of clashes; dozens hurt", "src": "BIRN", "tier": "CONFIRMED", "region": "eeur", "field": "Protest", "at": (19.8, 41.3)},
    {"place": "Ukraine", "text": "overnight Russian strikes kill 3", "src": "Air Force", "tier": "CONFIRMED", "region": "eeur", "field": "War", "at": (30.7, 46.5)},
    {"place": "Moscow", "text": "says 1,017 Ukrainian drones downed", "src": "MoD", "tier": "CLAIM", "region": "eeur", "field": "War", "at": (37.6, 55.8)},
    {"place": "Sarajevo", "text": "Bosnia expels 4 Iranians as spies", "src": "Hina", "tier": "REPORTED", "region": "eeur", "field": "Espionage", "at": (18.4, 43.9)},
    {"place": "Vatican", "text": "Pope Leo XIV opens Advent", "src": "Vatican News", "tier": "OFFICIAL", "region": "weur", "field": "Religion", "at": (12.5, 41.9)},
    {"place": "London", "text": "600 staff drafted after benefits hack", "src": "BBC", "tier": "CONFIRMED", "region": "weur", "field": "Cyber security", "at": (-0.1, 51.5)},
    {"place": "Crete", "text": "190 migrants rescued from 3 boats", "src": "Coastguard", "tier": "OFFICIAL", "region": "weur", "field": "Migration", "at": (25.1, 35.0)},
    {"place": "Valencia", "text": "R. Fernández wins; Márquez 2nd in last race", "src": "MotoGP", "tier": "OFFICIAL", "region": "weur", "field": "MotoGP", "at": (-0.4, 39.5)},
    {"place": "Valencia", "text": "Manuel González takes Moto2 title", "src": "MotoGP", "tier": "OFFICIAL", "region": "weur", "field": "Moto2", "at": None},
    {"place": "Geneva", "text": "Sindarov leads Gukesh 3–2 for world title", "src": "FIDE", "tier": "OFFICIAL", "region": "weur", "field": "Chess", "at": (6.2, 46.2)},
    {"place": "Football", "text": "Arsenal 2–2 Man City; Everton 1–1 Liverpool", "src": "PL", "tier": "OFFICIAL", "region": "weur", "field": "Football", "at": (-2.9, 53.4)},
    {"place": "Serie A", "text": "Como 3–0 Juventus", "src": "Lega Serie A", "tier": "OFFICIAL", "region": "weur", "field": "Football", "at": (9.1, 45.8)},
    {"place": "Lusail", "text": "Antonelli wins Qatar GP by 31.5 s", "src": "F1", "tier": "OFFICIAL", "region": "meast", "field": "Formula 1", "at": (51.5, 25.5)},
    {"place": "Ras Isa", "text": "Saudi-led coalition bombs Yemeni fuel port", "src": "Al Jazeera", "tier": "CONFIRMED", "region": "meast", "field": "War", "at": (42.7, 15.3)},
    {"place": "Riyadh", "text": "says 3 Houthi cruise missiles downed", "src": "Coalition", "tier": "CLAIM", "region": "meast", "field": "War", "at": (46.7, 24.7)},
    {"place": "Tel Aviv", "text": "Netanyahu–Eisenkot talks end, no deal", "src": "Channel 12", "tier": "CONFIRMED", "region": "meast", "field": "Politics", "at": (34.8, 32.1)},
    {"place": "Amman", "text": "3 death sentences upheld; toll now 10", "src": "Petra", "tier": "REPORTED", "region": "meast", "field": "Courts", "at": (35.9, 31.9)},
    {"place": "Sirik", "text": "says a US drone hit a fishing boat", "src": "Tasnim", "tier": "CLAIM", "region": "meast", "field": "War", "at": (57.1, 26.5)},
    {"place": "Tehran", "text": "rial passes 3 million to the dollar", "src": "Al Jazeera", "tier": "REPORTED", "region": "meast", "field": "Economy", "at": (51.4, 35.7)},
    {"place": "Dubai", "text": "Fiji men, NZ women win the Sevens", "src": "World Rugby", "tier": "OFFICIAL", "region": "meast", "field": "Rugby sevens", "at": (55.3, 25.2)},
    {"place": "Islamabad", "text": "about 100 troops to go to Saudi Arabia", "src": "Army", "tier": "OFFICIAL", "region": "sasia", "field": "Defence", "at": (73.1, 33.7)},
    {"place": "Shariatpur", "text": "2 die in party clashes", "src": "Prothom Alo", "tier": "CONFIRMED", "region": "sasia", "field": "Unrest", "at": (90.3, 23.2)},
    {"place": "Karachi", "text": "building-collapse toll rises to 16", "src": "AP", "tier": "CONFIRMED", "region": "sasia", "field": "Disaster", "at": (67.0, 24.9)},
    {"place": "Jharkhand", "text": "13 pilgrims die in a highway crash", "src": "Police", "tier": "REPORTED", "region": "sasia", "field": "Road disaster", "at": (85.5, 23.6)},
    {"place": "Astana", "text": "snap council vote; turnout 58.55%", "src": "CEC", "tier": "OFFICIAL", "region": "casia", "field": "Election", "at": (71.4, 51.2)},
    {"place": "Beijing", "text": "says Taiwan's vote can't stop unification", "src": "TAO", "tier": "OFFICIAL", "region": "easia", "field": "Diplomacy", "at": (116.4, 39.9)},
    {"place": "China", "text": "Long March 6C puts 4 satellites up", "src": "Xinhua", "tier": "REPORTED", "region": "easia", "field": "Space", "at": (112.5, 38.8)},
    {"place": "Tripoli", "text": "Libya recalls its envoy to Ukraine", "src": "AA", "tier": "REPORTED", "region": "nafr", "field": "Diplomacy", "at": (13.2, 32.9)},
    {"place": "Washington", "text": "SpaceX denies Iran used Starlink", "src": "WaPo", "tier": "REPORTED", "region": "nam", "field": "Technology", "at": (-77.0, 38.9)},
    {"place": "Florida", "text": "Cygnus cargo ship launches for the ISS", "src": "NASA", "tier": "OFFICIAL", "region": "nam", "field": "Space", "at": (-80.6, 28.4)},
    {"place": "United States", "text": "over 6,200 flights delayed", "src": "CNN", "tier": "REPORTED", "region": "nam", "field": "Travel", "at": (-87.6, 41.9)},
    {"place": "Killington", "text": "Shiffrin's 100th slalom podium", "src": "FIS", "tier": "OFFICIAL", "region": "nam", "field": "Skiing", "at": (-72.8, 43.6)},
    {"place": "Santos", "text": "Neymar scores his 500th goal; 3–2 win", "src": "ge", "tier": "CONFIRMED", "region": "latam", "field": "Football", "at": (-46.3, -23.9)},
    {"place": "Haiti", "text": "Bukele warns the gangs", "src": "Europa Press", "tier": "REPORTED", "region": "carib", "field": "Security", "at": (-72.3, 18.5)},
    {"place": "OPEC+", "text": "sets no 2027 quotas; put off to June", "src": "delegates", "tier": "REPORTED", "region": "world", "field": "Energy", "at": None},
    {"place": "Athletics", "text": "dos Santos, M. Russell athletes of year", "src": "World Athletics", "tier": "OFFICIAL", "region": "world", "field": "Athletics", "at": None},
    {"place": "Sydney", "text": "England beat Australia by 7 runs; T20s 3–1", "src": "ESPNcricinfo", "tier": "OFFICIAL", "region": "oce", "field": "Cricket", "at": (151.2, -33.9)},
]

DATE_CHECK = (
    "Every story here happened or was first reported on Sun 29 Nov 2026. Left out as other days' news: "
    "<b>Sat 28:</b> Taiwan and Victoria votes · Kunar blast · Myanmar wedding strike · LA quake · Libertadores final · "
    "Falklands ruling · Bondi bravery award · Mike Love's death. <b>Mon 30:</b> Duterte trial · Kristersson re-elected · Aleutians M7.4 quake."
)

TIER_KEY = [
    ("OFFICIAL", "an authority's own record"),
    ("CONFIRMED", "2+ outlets"),
    ("REPORTED", "one outlet or witnesses"),
    ("CLAIM", "one side, unverified"),
]
FOOT = "Times UTC · figures as of Sunday night · scenes are drawn"
