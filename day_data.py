"""Content for the 27 November 2026 world-news picture.

Every item below was reported on Friday 27 November 2026 in at least
one time zone.  The wording is written for this picture; the figures
are the figures carried by that day's reporting (Reuters, AP, BBC,
MarketWatch, France 24, UN News, PBS, CNN and wire round-ups).
"""

# (key, label, colour) in the order they appear on the region band
REGIONS = [
    ("AM", "AMERICAS", (31, 84, 148)),
    ("EU", "EUROPE", (112, 56, 148)),
    ("ME", "MID EAST", (186, 100, 20)),
    ("AF", "AFRICA", (26, 122, 70)),
    ("AP", "ASIA-PACIFIC", (166, 38, 48)),
    ("OC", "OCEANIA", (12, 126, 136)),
    ("WD", "WORLD", (92, 92, 106)),
]
REGION_COLOUR = {key: colour for key, _label, colour in REGIONS}

# The day in big numbers: (figure, caption, story number it comes from)
BIG_FIGURES = [
    ("1,000,000", "satellites SpaceX may launch", 4),
    ("12,021", "Ebola cases counted in Congo", 19),
    ("155", "drones sent at Ukraine in a day", 18),
    ("$149.5bn", "US goods trade gap, wider again", 29),
    ("77,000", "UK net migration, 29-year low", 33),
    ("383,000", "people fled Sudan's Kordofan", 21),
    ("65/130", "NZ coalition seats, no majority", 26),
]

# (UTC label, short caption) stops along the day
DAY_CLOCK = [
    ("02", "China profits jump"),
    ("06", "Canary rescue"),
    ("09", "EU summit stalls"),
    ("12", "Nigeria tolls set"),
    ("15", "US clean-up starts"),
    ("18", "Zelensky on BBC"),
    ("21", "Dow's best week"),
    ("23", "NZ count locked"),
]

# Featured stories: dicts with a scene name, headline, text, credit, place
FEATURED = [
    dict(no=1, region="AM", scene="storm", lat=40.7, lon=-74.0,
         credit="AP / BBC",
         headline="Thanksgiving storm: US East Coast cleans up, power returning",
         text="On Friday the East Coast was still drying out: hundreds of "
              "thousands of homes had no power while crews re-strung lines "
              "the storm had brought down, roads were flooded and trees "
              "lay across streets. New York's parade, held two days late, "
              "left its marching bands finding beds for extra nights."),
    dict(no=2, region="EU", scene="interview", lat=50.4, lon=30.5,
         credit="BBC / AP",
         headline="Zelensky: Trump calling Putin a 'friend' is 'strange'",
         text="Talking to the BBC in Kyiv, Ukraine's president asked "
              "Washington to lean harder on Moscow: calling an aggressor "
              "a 'friend', he said, was like calling Hitler a friend in "
              "wartime. The Kremlin took offence. The same day, nine "
              "Ukrainian children were brought home."),
    dict(no=3, region="AM", scene="tariff", lat=38.9, lon=-77.0,
         credit="10 Things / wires",
         headline="Trading partners reject US case for new tariffs on 14 economies",
         text="Washington's fresh case for tariffs drew a joint pushback "
              "from China, Japan and other partners. The 14 economies in "
              "its sights account for about half of world output between "
              "them, and the row lands in the same week as a fourth "
              "straight widening of the US goods trade gap."),
]

# Mid-size illustrated cards, numbers 4 to 15
CARDS = [
    dict(no=4, region="AP", scene="orbit", lat=28.5, lon=-80.6,
         credit="Reuters / BBC",
         headline="SpaceX cleared to put 1 million satellites in orbit",
         text="The approved plan aims at data centres in space; "
              "astronomers warn the night sky and orbits grow crowded."),
    dict(no=5, region="AM", scene="breach", lat=38.9, lon=-77.4,
         credit="Reuters",
         headline="Hackers breached the US Air Force's Cloud One platform",
         text="The intrusion, found during an upgrade, may expose "
              "tactical, personnel and logistics data, sources said."),
    dict(no=6, region="ME", scene="accord", lat=33.3, lon=44.4,
         credit="Reuters",
         headline="Trump backs Iraq's PM as Baghdad asserts state control",
         text="Trump praised moves to curb militias and oil smuggling "
              "after Iraq closed two Kurdistan border crossings."),
    dict(no=7, region="EU", scene="accord", lat=50.8, lon=4.3,
         credit="wires / NRB",
         headline="EU summit deadlocked on budget and Ukraine loan",
         text="Twelve hours of talks produced no final deal; 24 states "
              "backed the Kyiv loan, decision slips to December."),
    dict(no=8, region="EU", scene="bank", lat=50.1, lon=8.7,
         credit="10 Things / wires",
         headline="Hernandez de Cos chosen as the next ECB president",
         text="Spain's former central-bank chief is set to succeed "
              "Lagarde at the European Central Bank."),
    dict(no=9, region="EU", scene="boat", lat=28.1, lon=-15.4,
         credit="Reuters",
         headline="At least 8 dead on migrant boat off the Canary Islands",
         text="About 100 people were rescued near the islands; 8-10 "
              "bodies were found and 6 were airlifted to hospital."),
    dict(no=10, region="AF", scene="post", lat=14.3, lon=3.6,
         credit="Reuters",
         headline="Suspected militants kill 13 soldiers in southwest Niger",
         text="Attackers hit a National Guard post at Sanam in the Abala "
              "area, also wounding 20, the defence ministry said."),
    dict(no=11, region="AF", scene="village", lat=9.9, lon=8.9,
         credit="Reuters",
         headline="Armed men kill 17 villagers in Nigeria's Plateau state",
         text="Gunmen raided Tafigana village in Bassa and fled as police "
              "arrived, in a region scarred by communal violence."),
    dict(no=12, region="EU", scene="fleet", lat=37.5, lon=15.0,
         credit="Reuters",
         headline="Russian flotilla for Libya turns back after warship sinking",
         text="Ships carrying military vehicles reversed in the "
              "Mediterranean after a Ukrainian sea drone sank a "
              "corvette at Benghazi."),
    dict(no=13, region="AP", scene="factory", lat=31.2, lon=121.5,
         credit="Reuters",
         headline="China factory profits grow at fastest pace in five months",
         text="Industrial profits jumped as the recovery stayed uneven; "
              "chip curbs on Chinese AI were reported the same day."),
    dict(no=14, region="AM", scene="court", lat=45.4, lon=-75.7,
         credit="AP / BBC",
         headline="Canada court upholds Quebec secularism law",
         text="The Supreme Court backed most of the ban on religious "
              "symbols for public servants, a closely watched ruling."),
    dict(no=15, region="EU", scene="ballot", lat=40.4, lon=-3.7,
         credit="BBC / CNN",
         headline="Spain's PM makes final pitch before Sunday vote",
         text="Sanchez stood up to Trump on the trail; a housing crisis "
              "drives the snap election called for 29 November."),
]

# One-line briefs, numbers 16 to 36: (no, region, headline, note, credit, lat, lon)
BRIEFS = [
    (16, "ME", "Turkey ratifies Mecca defence pact with Saudi Arabia, Pakistan",
     "Erdogan's approval completes ratification.", "wires", 39.9, 32.9),
    (17, "ME", "Israeli strikes kill 10 in Gaza, incl. senior Hamas official",
     "Khaled Abu Nada was the third senior figure killed since Tuesday.", "digest", 31.4, 34.4),
    (18, "EU", "Russia fires 155 drones at Ukraine; 110 downed, 27 sites hit",
     "One man died in Zaporizhzhia; NATO jets scrambled in Estonia.", "Kyiv Post", 47.8, 35.2),
    (19, "AF", "Congo Ebola passes 12,021 cases and 5,904 deaths",
     "Fighting in Ituri is forcing some response teams to pull out.", "10 Things / AP", -1.7, 29.2),
    (20, "AF", "South Sudan lifts emergency rule in four states",
     "Kiir's move comes under three months before the 11 February 2027 elections.", "Wisdom General", 7.9, 29.4),
    (21, "WD", "UN: hunger to worsen in 16 hotspots; 383,000 fled Kordofan",
     "Sudan, Somalia, Yemen and northern Nigeria face the worst crises.", "UN News", 15.6, 32.5),
    (22, "AP", "Karachi building collapse toll rises to 7, 14 still missing",
     "Rescuers kept working through the Baloch Colony rubble.", "digest", 24.9, 67.0),
    (23, "AP", "Fashion brands shift $254m of orders from Bangladesh to India",
     "Unrest cost garment makers $400m+ in lost production.", "Reuters", 23.7, 90.4),
    (24, "AP", "South Korea sends six North Korean fishermen home",
     "Ukraine said Pyongyang had halted missile shipments to Russia.", "wires", 37.5, 127.0),
    (25, "AP", "CPTPP opens accession talks with UAE, Indonesia, Philippines",
     "The Pacific trade bloc widened its door on Friday.", "briefs", 35.7, 139.7),
    (26, "OC", "New Zealand count deadlocked: coalition 65 of 130 seats",
     "The 7-seat Opportunity Party becomes the kingmaker.", "digest", -41.3, 174.8),
    (27, "AM", "Black Friday: shoppers ditch screens and hit the malls",
     "With inflation at 3.8%, carts mixed gifts with everyday necessities, AP found.", "Reuters / AP", 41.9, -87.6),
    (28, "AM", "Dow clinches its best week since 2022 in holiday-shortened trade",
     "Stocks rebounded on Friday as Wall Street wrapped up the Thanksgiving week.", "MarketWatch", 40.7, -74.0),
    (29, "AM", "US goods trade deficit widens a fourth month, to $149.5bn",
     "The October merchandise gap kept growing despite the new tariff push.", "Moneycontrol wires", 38.9, -77.0),
    (30, "AM", "Two American Airlines jets clip wings at Reagan National",
     "The contact before takeoff was a 'tense' moment; no injuries were reported.", "BBC", 38.9, -77.1),
    (31, "EU", "S&P cuts France's outlook to negative from stable",
     "The rating agency's Friday move adds pressure on Paris over its public finances.", "France 24", 48.9, 2.3),
    (32, "EU", "Germany's jobless total climbs 9,000 to 3.025 million",
     "The November rise was more than double what economists had expected.", "NRB", 52.5, 13.4),
    (33, "EU", "UK net migration falls to 77,000, lowest since 1997 bar Covid",
     "Down from a record 944,000 in 2023, in the year to June.", "ONS", 51.5, -0.1),
    (34, "AF", "Kenyan doomsday cult leader convicted over 123 more deaths",
     "One of the deadliest cult cases on record.", "BBC", -1.3, 36.8),
    (35, "ME", "US disables a ship breaching the blockade of Iranian ports",
     "The vessel tried to run the blockade in the Gulf of Oman.", "PBS", 24.5, 57.8),
    (36, "ME", "Brent crude nears $97.71, first weekly gain in four weeks",
     "Hormuz and Saudi attacks put $100 oil back in view.", "digest", 26.2, 50.2),
]

# Checked for this edition and deliberately left out, with the reason
CHECKED_OUT = [
    "The Benghazi corvette sinking itself: the attack was on 22 Nov. "
    "Only the flotilla's 27 Nov turn-back is counted (story 12).",
    "Hong Kong Wang Fuk Court fire anniversary coverage: that belongs "
    "to 26 Nov, not the 27th.",
    "The Macy's postponement decision: taken on 26 Nov. The 27 Nov "
    "follow-ups (clean-up, bands) are story 1.",
    "Round-up items first dated 28 Nov (later tech and market "
    "follow-ups): after this edition's day.",
    "Selection checked against the Reuters, AP and BBC day pages for "
    "27 Nov; no 28 Nov lead was promoted into the 36.",
]

FOOTER_SOURCES = ("Sources: Reuters, AP, BBC, MarketWatch, France 24, UN News, "
                  "PBS, CNN and wire round-ups of 27 Nov 2026. Figures are as "
                  "reported that day.")
FOOTER_RULE = ("One picture, one day: events that happened or were first "
               "reported on 27 November 2026, in any time zone.")
