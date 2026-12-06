"""The day's stories: Saturday 5 December 2026 (FINAL set, rev.5).

Refreshed from the full 5 December cycle, then revised through
four gate-11 audit rounds.  The standing rules, as finalised in
round 4: every story was reported in the 5 Dec cycle, and where
an event began earlier the card says so and leads with the
5 Dec development; badges follow the fixed definitions
(CONFIRMED = two or more named outlets reporting with their
own reporting; OFFICIAL = the news itself is an authority's or
a party's figure or statement, with that authority named in
the source line; REPORTED = a single outlet; DATA = official
statistics or a data release).  The per-story evidence is in
the audit sheet in the work folder.  Numbers cross-checked
before drawing.
"""

# (number, region, headline, detail, source)
STORIES = [
    (1, "EUROPE", "Russian strikes across Ukraine kill at least 12; Kaniv dam hit",
     "Russia attacked across Ukraine with 123 drones and 25 cruise missiles overnight; ballistic missiles hit Kyiv and Kaniv, where the hydroelectric dam across the Dnipro was a primary target and its roadway was closed to traffic. At least 12 people were killed across the country, Ukrainian officials said, with deaths reported in Kyiv, the Kharkiv region, Zaporizhzhia and Rivne. In the capital, Mayor Klitschko had declared a day of mourning after a week of strikes, and said the city of three million 'will not be broken'.",
     "Reuters / Jagran"),
    (2, "ASIA-PACIFIC", "China confirms 26 dead in Fujian tunnel fire",
     "Chinese officials confirmed on Saturday that 26 people died when a semi-trailer caught fire inside a highway tunnel in Fujian province on Friday evening. The blaze had trapped vehicles inside the tunnel, and rescuers worked through the night before the toll was confirmed.",
     "BBC / Chinese officials"),
    (3, "ASIA-PACIFIC", "Reko Diq mine siege in Pakistan ends: 8 hostages, 7 gunmen dead",
     "The siege at the Reko Diq copper-gold mine in Balochistan ended with eight hostages and all seven gunmen dead, the day's evening wrap reported. The dead hostages included one Australian, two South Africans and five Pakistanis; one soldier also died, and about 1,000 staff were evacuated from the Barrick-operated site. Separatist fighters had seized some 30 hostages in the attack.",
     "BBC / World News With Wisdom"),
    (4, "ASIA-PACIFIC", "Papua riots kill at least 62 in Indonesia; 11,000 evacuated",
     "Riots across Indonesia's Papua region have killed at least 62 people, police said, with 69 injured and more than 11,000 residents evacuated. The town of Wamena recorded 39 of the deaths. The unrest followed an attack on a Papuan student dormitory in Kendari and false online reports that fuelled anger across the region.",
     "Police via Al Jazeera / NHK"),
    (5, "EUROPE", "Blast at Russia's Sarov nuclear centre kills 5",
     "An explosion and fire at Russia's largest nuclear research centre, in the closed city of Sarov, killed five personnel, authorities said. Officials insisted there was no radiation risk to the environment, and an investigation into the munitions blast was under way.",
     "Sarov authorities via AFP"),
    (6, "MIDDLE EAST", "US F-16 lost near Hormuz; pilot rescued, friendly fire probed",
     "A US Air Force F-16 crashed near the Strait of Hormuz on Friday and its pilot was rescued in good condition, US officials said. Investigators are examining whether friendly fire brought the jet down; a missile has not been ruled out. Iran's Revolutionary Guard separately claimed five tankers were hit near Hormuz, a claim not verified.",
     "Japan Times / BBC via Horizon"),
    (7, "MIDDLE EAST", "Gaza floods claim a child's life; thousands of tents damaged",
     "Winter storms flooded Gaza's displacement camps, killing a five-year-old child and damaging thousands of shelters, the UN reported on the day, with the running total of tents reported damaged in the winter rains passing 20,000. Secretary-General Antonio Guterres urged Israel to swiftly remove all obstacles to humanitarian relief entering the Strip, and aid agencies warned of meningitis in the camps.",
     "UN News / WAFA"),
    (8, "WORLD", "El Niño strongest since 1950, WMO says",
     "The UN weather agency says the current El Niño is the strongest since modern records began in 1950, with sea surface temperatures in the central equatorial Pacific forecast to average 3.7 degrees Celsius above normal between December and February. There is a near-100 percent chance it lasts through March, and 2027 is expected to be even warmer than 2026.",
     "WMO / UN News"),
    (9, "AFRICA", "Gunmen kill at least 50 in Nigeria's Plateau State villages",
     "Responders told AFP on Saturday that more than 50 bodies had been recovered after gunmen raided five villages in Nigeria's Plateau State over Thursday and Friday. A community tally put the dead at 54, with one village, Gindin Akwati, losing at least 30. The state government and police confirmed the attacks but gave no toll.",
     "AFP (Saturday reports)"),
    (10, "AMERICAS", "Friday close: Nasdaq falls 2.37% in AI selloff",
     "Wall Street's Friday session (4 December) closed sharply lower as a selloff in AI shares deepened, and the figures led Saturday's business pages: the Nasdaq lost 2.37 percent, the S&P 500 fell 1.47 percent and the Dow 0.77 percent. Nvidia dropped 7.8 percent after it delayed its quarterly filing and disclosed material weaknesses in internal controls, and the Wall Street Journal reported OpenAI was running nearly 20 percent under its internal revenue target.",
     "Reuters / CNBC"),
    (11, "AMERICAS", "Fort Hood shooter executed: US military's first execution in 65 years",
     "The US military executed former Army psychiatrist Nidal Hasan by firing squad at Fort Hood, Texas; he was pronounced dead at 1:17 p.m. local time (19:17 GMT), the Army said. Fourteen volunteer soldiers formed the squad, four firing live rounds, and Reuters and Fox News reporters witnessed it. Hasan murdered 13 people at the base in 2009, and the Supreme Court had refused a second stay less than an hour earlier.",
     "CNN / Al Jazeera"),
    (12, "EUROPE", "19 nations to step up boardings of Russia's shadow fleet",
     "Ministers from 19 countries, alongside the EU's diplomatic service, agreed in Paris to intensify boardings, inspections and sanctions enforcement against Russia's sanctions-evading shadow fleet of oil tankers, with France and Britain co-chairing. Ministers also backed restricting Russia's imports of petroleum products from third countries, widening the pressure beyond the tankers themselves.",
     "Al Jazeera / Jagran"),
    (13, "ASIA-PACIFIC", "Xi and Kim agree to deepen China-North Korea cooperation",
     "China and North Korea announced an agreement to tighten ties and deepen cooperation as Kim Jong Un's Beijing visit wrapped up, state media on both sides reported on the day. The announcement, carried by the Manila Times' 5 December pages and Xinhua copy, was the visit's outcome; Kim's return home by special train had already been reported the day before.",
     "Xinhua / state media"),
    (14, "EUROPE", "France and Britain denounce a Kremlin fake-leader-call campaign",
     "Paris and London clashed with Moscow over a fake exchange attributed to their leaders.", "Horizon"),
    (15, "EUROPE", "21 more infant remains found at Tuam mother-and-baby home in Ireland",
     "Investigators found 21 more infant remains at the Tuam site, deepening Ireland's reckoning.", "ASAS Press digest"),
    (16, "EUROPE", "Poland recommends barring Russian athletes from events on its soil",
     "The sports ministry cited sabotage and airspace incursions in recommending the ban.", "Reuters"),
    (17, "EUROPE", "Greece takes its tax portal offline after a cyber-attack",
     "The portal was down for nearly three hours on Saturday as officials responded to the attack on government systems.", "BBC"),
    (18, "MIDDLE EAST", "Houthi missile hits a Saudi port pier, the evening wrap reports",
     "The strike on the pier was reported as fighting around Yemen and Saudi Arabia continued.", "World News With Wisdom"),
    (19, "AFRICA", "Ebola cases pass 12,500 with 6,166 deaths, Africa CDC says",
     "The outbreak figures were updated as response teams worked to contain the spread.", "Africa CDC via wrap"),
    (20, "AFRICA", "At least 23 migrants die off Tunisia's coast, including four children",
     "The deaths were reported as another migrant boat disaster in the Mediterranean.", "Horizon"),
    (21, "AFRICA", "Gambia polls close; first woman on the ballot awaits Sunday's count",
     "Isatou Touray is the first woman to appear on a Gambian presidential ballot; results were due Sunday.", "World News With Wisdom"),
    (22, "AFRICA", "South Sudan voter registration closes: 2,862,400 registered",
     "The National Elections Commission's preliminary figures closed the roll on the day.", "NEC via evening wrap"),
    (23, "ASIA-PACIFIC", "Seoul court cuts ex-president Yoon's sentence to 23 years",
     "The ruling reduced the former South Korean president's jail term.", "World News With Wisdom"),
    (24, "ASIA-PACIFIC", "Hong Kong activist Joshua Wong appeals his 10-year sentence",
     "Wong's lawyers argue the national-security sentence is excessive; a hearing date is awaited.", "AFP"),
    (25, "ASIA-PACIFIC", "Japan court recognises a same-sex marriage performed overseas",
     "Campaigners called it a step toward marriage equality in the only G7 state without it.", "AFP"),
    (26, "ASIA-PACIFIC", "China's Tianwen-2 samples asteroid Kamoʻoalewa",
     "The probe sampled the smallest body ever attempted; the samples are due back in 2027.", "The News Observatory"),
    (27, "AMERICAS", "Judge allows Kennedy Center closure but keeps demolition blocked",
     "The two-year renovation may proceed; adding the president's name stays barred.", "AP"),
    (28, "AMERICAS", "Trump grants a posthumous pardon to jazz singer Billie Holiday",
     "The pardon, reported by the BBC, clears Holiday's 1947 drug-possession conviction.", "BBC"),
    (29, "AMERICAS", "Mike Waltz named White House press secretary from 1 January",
     "President Trump announced the former UN ambassador will take the podium in the new year.", "The News Observatory"),
    (30, "AMERICAS", "Leaflets dropped over Havana call for elections in Cuba",
     "A plane scattered the leaflets over the capital, the day's roundups reported.", "Horizon"),
    (31, "WORLD", "HIV prevention drug lenacapavir reaches Zambia at about $40 a year",
     "The twice-yearly injection is nearly 100 percent effective; Uganda and Zimbabwe are next.", "The News Observatory"),
    (32, "AFRICA", "Drone strikes kill at least 35 civilians in Sudan's West Kordofan",
     "Local officials said one strike hit a vehicle carrying families home from a wedding, killing 21; 14 more died at a tea-sellers' gathering.", "Darfur24"),
]

# Verification badge for the scene stories (1-13), under the
# fixed rule (round 4): CONFIRMED = two or more NAMED outlets
# reporting with their own reporting; OFFICIAL = the news
# itself is an authority's or a party's figure or statement,
# with that authority named in the source line (the number of
# carrying outlets is irrelevant); REPORTED = a single outlet;
# DATA = official statistics or a data release.  The per-card
# evidence is in the audit sheet.
BADGES = {
    1: "CONFIRMED", 2: "OFFICIAL", 3: "REPORTED", 4: "OFFICIAL",
    5: "OFFICIAL", 6: "CONFIRMED", 7: "CONFIRMED", 8: "DATA",
    9: "REPORTED", 10: "DATA", 11: "CONFIRMED", 12: "CONFIRMED",
    13: "OFFICIAL",
}

# Short two-line detail for the mid cards (4-13).
SHORT = {
    4: "Police toll: 62 dead, 69 injured, 11,000+ evacuated; Wamena alone recorded 39 of the deaths.",
    5: "Five personnel died in the munitions blast; officials say there is no radiation risk.",
    6: "The pilot was rescued in good condition; investigators have not ruled out a missile or friendly fire.",
    7: "A five-year-old died in the floods; the running total of damaged tents has passed 20,000.",
    8: "WMO: strongest since 1950; Pacific forecast to average +3.7°C above normal, December to February.",
    9: "Raids over Thu-Fri; responders told AFP on Saturday that 50+ bodies were recovered in five villages.",
    10: "Nasdaq -2.37%, S&P -1.47%, Dow -0.77%; Nvidia -7.8% on its delayed filing and control failures.",
    11: "Executed by firing squad at 1:17 p.m. local (19:17 GMT); 14 volunteers, four firing live rounds (US Army).",
    12: "Paris deal: more boardings and inspections of shadow-fleet tankers, plus curbs on oil-product imports.",
    13: "The cooperation agreement was announced on the day as the Beijing visit wrapped up (state media).",
}

# One-line significance note for the three lead stories.
WHY = {
    1: "One day of strikes reaches a strategic dam and the capital's power grid.",
    2: "An ordinary Friday-evening road, a tunnel, and a fire that trapped everyone inside.",
    3: "A foreign-owned strategic mine becomes a battlefield, with three nations' dead.",
}

# The day in six numbers: (value, caption).  Cross-checked against
# the cards: 12+ (story 1), 26 (story 2), 62 (story 4),
# +3.7°C (story 8, a seasonal forecast), 50+ (story 9),
# -2.37% (story 10).
BIG_NUMBERS = [
    ("12+", "killed in Ukraine strikes"),
    ("26", "dead in Fujian tunnel fire"),
    ("62+", "dead in Papua riots"),
    ("+3.7°C", "Pacific El Niño forecast"),
    ("50+", "killed in Plateau attacks"),
    ("-2.37%", "Nasdaq, Friday's close"),
]

REGIONS = [
    ("EUROPE", (198, 40, 40)),
    ("MIDDLE EAST", (217, 119, 6)),
    ("AMERICAS", (30, 110, 180)),
    ("ASIA-PACIFIC", (22, 138, 90)),
    ("AFRICA", (160, 90, 160)),
    ("WORLD", (90, 90, 90)),
]

# Map pins: story number -> (longitude, latitude, short place name)
PINS = {
    1: (30.5, 50.4, "Kyiv"), 2: (117.9, 26.1, "Fujian"),
    3: (66.9, 29.6, "Reko Diq"), 4: (138.9, -4.1, "Papua"),
    5: (43.3, 54.9, "Sarov"), 6: (56.4, 26.6, "Hormuz"),
    7: (34.3, 31.4, "Gaza"), 8: (-150.0, 0.0, "Pacific"),
    9: (9.5, 9.9, "Plateau"), 10: (-74.0, 40.7, "New York"),
    11: (-97.8, 31.1, "Fort Hood"), 12: (2.3, 48.9, "Paris"),
    13: (116.4, 39.9, "Beijing"), 14: (2.3, 48.9, "Paris"),
    15: (-8.7, 53.3, "Tuam"), 16: (21.0, 52.2, "Warsaw"),
    17: (23.7, 37.9, "Athens"), 18: (42.7, 15.6, "Yemen coast"),
    19: (22.0, 8.0, "Central Africa"), 20: (10.2, 36.8, "Tunis"),
    21: (-15.4, 13.2, "Banjul"), 22: (30.2, 7.9, "Juba"),
    23: (127.0, 37.5, "Seoul"), 24: (114.2, 22.3, "Hong Kong"),
    25: (139.7, 35.7, "Tokyo"), 26: (105.0, 32.0, "deep space"),
    27: (-77.0, 38.9, "Washington"), 28: (-77.0, 38.9, "Washington"),
    29: (-77.0, 38.9, "Washington"), 30: (-82.4, 23.1, "Havana"),
    31: (28.3, -15.4, "Lusaka"), 32: (29.5, 12.8, "West Kordofan"),
}

# The day in UTC: when each story led the reporting cycle.
# Grounds per slot are in the audit sheet (the execution slot is
# its actual time, 19:17 GMT; the Fujian slot is the 16:37Z
# report of the confirmed toll, drawn at 17Z; Gambia's polls
# closed at 17:00 UTC, so the two 17Z slots share the hour and
# the drawing offsets their dots).
TIMELINE = [
    ("00Z", "Papua toll mounts"),
    ("03Z", "Sarov blast reports"),
    ("06Z", "Hormuz: F-16 pilot safe"),
    ("09Z", "Paris fleet deal lands"),
    ("12Z", "Gaza flood toll rises"),
    ("17Z", "Fujian toll reported"),
    ("17Z", "Gambia polls close"),
    ("19Z", "Fort Hood execution"),
]

# Checked and left out, with the reason (date discipline).
EXCLUDED = [
    "Vatican abuse report - published 4 Dec, no new 5 Dec development",
    "OSCE ministerial in Lugano - opened 3 Dec",
    "Seoul's record 2027 budget vote - passed 4 Dec",
    "Chess Game 7 draw - played 4 Dec, no 5 Dec result",
]
