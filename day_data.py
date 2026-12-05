"""The day's stories: Saturday 5 December 2026 (v1 set).

Every entry was reported on 5 December 2026, or first surfaced in
that day's news cycle in at least one time zone.  Stories 1-13 carry
a scene, an article paragraph and a verification badge; stories
14-36 run as sourced briefs.  `src` names the outlet(s) the item
was checked against during research on the morning of 5 December
(JST).  The set is refreshed once the day has ended everywhere.
"""

# (number, region, headline, detail, source)
STORIES = [
    (1, "EUROPE", "Russian strikes kill 25 in Kyiv; German embassy damaged",
     "Russian airstrikes on Kyiv killed twenty-five people and damaged the German embassy building in the city centre, in the heaviest attack of a week that has hammered the capital's power grid and bridges. Mayor Vitali Klitschko declared Friday a day of mourning, with flags at half mast, and said the city 'will not be broken' by the winter assault.",
     "Jagran / Reuters"),
    (2, "ASIA-PACIFIC", "Papua riots kill 62 in Indonesia; 11,000 evacuated",
     "Riots across Indonesia's Papua region have killed at least 62 people, police said, with 69 injured and more than 11,000 residents evacuated. The town of Wamena recorded 39 of the deaths. The unrest followed an attack on a Papuan student dormitory in Kendari and false online reports that fuelled anger across the region.",
     "Al Jazeera / NHK / Reuters"),
    (3, "EUROPE", "Blast at Russia's Sarov nuclear centre kills 5",
     "An explosion and fire at Russia's largest nuclear research centre, in the closed city of Sarov, killed five personnel, authorities said. Officials insisted there was no radiation risk to the environment, and an investigation into the munitions blast was under way.",
     "AFP / Jagran"),
    (4, "WORLD", "Strongest El Niño on record: Pacific running +3.7°C",
     "The UN weather agency says the current El Niño is the strongest since modern records began in 1950, with central Pacific sea temperatures forecast to average 3.7 degrees Celsius above normal in December. There is a near-100 percent chance it lasts through March, and 2027 is expected to be even warmer than 2026.",
     "WMO / UN News"),
    (5, "MIDDLE EAST", "Gaza floods claim a child's life; thousands of tents damaged",
     "Winter storms flooded Gaza's displacement camps, killing a five-year-old child and damaging thousands of shelters, the UN said, with more than 20,000 tents reported damaged in the rains. Secretary-General Antonio Guterres urged Israel to swiftly remove all obstacles to humanitarian relief entering the Strip.",
     "UN News / WAFA"),
    (6, "ASIA-PACIFIC", "Xi and Kim agree to deepen China-North Korea cooperation",
     "China and North Korea agreed to tighten ties and deepen cooperation as Kim Jong Un's visit to Beijing wrapped up, Chinese state media reported. Kim crossed back into North Korea by special train after the summit, his first trip to the Chinese capital in years.",
     "Manila Times / Xinhua via press"),
    (7, "ASIA-PACIFIC", "India's RBI hikes rates 50bp to 6% to tame inflation",
     "The Reserve Bank of India raised its policy repo rate by 50 basis points to 6 percent, in a 5-1 vote, its second increase in two months, as core inflation broadened. Governor Sanjay Malhotra said growth remains robust even as the bank leans harder against rising prices.",
     "RBI / Jagran"),
    (8, "EUROPE", "19 nations to step up boardings of Russia's shadow fleet",
     "France, Britain and more than twenty partner nations agreed in Paris to intensify boardings, inspections and sanctions enforcement against Russia's sanctions-evading shadow fleet of oil tankers. The EU already lists about 670 suspected vessels; ministers also backed restricting Russia's imports of petroleum products from third countries.",
     "Joint statement / Al Jazeera"),
    (9, "AMERICAS", "Judge allows Trump to close, not demolish, Kennedy Center",
     "A federal judge allowed President Trump to close Washington's Kennedy Center for a two-year renovation, but kept in place an earlier block on demolishing it or adding Trump's name to the facade. The performing-arts centre's board says the closure is needed after structural failures, including a partial ceiling collapse.",
     "AP / Manila Times"),
    (10, "AMERICAS", "Nvidia admits control failures as Trump defends Huang",
     "Nvidia acknowledged failures in its export controls after a week of damaging headlines over chips reaching China, while President Trump publicly defended chief executive Jensen Huang and touted AI-driven jobs in Arizona. Huang faces continuing questions in the Senate over smuggled advanced chips.",
     "AFP / Bloomberg"),
    (11, "ASIA-PACIFIC", "Japan court recognises overseas same-sex marriage",
     "A Japanese court recognised a same-sex marriage performed overseas, in a ruling campaigners called a step toward marriage equality in the only G7 nation that does not fully recognise same-sex unions. The decision adds to a run of mixed court rulings on the issue across Japan.",
     "AFP / Manila Times"),
    (12, "ASIA-PACIFIC", "Hong Kong activist Joshua Wong appeals 10-year sentence",
     "Pro-democracy activist Joshua Wong filed an appeal against his ten-year prison sentence in Hong Kong, in one of the city's most closely watched national-security cases. Wong's lawyers argued the sentence was excessive; the appeal will be heard at a later date.",
     "AFP / Jagran"),
    (13, "WORLD", "Vatican report documents abuse of nuns and friars",
     "A Vatican-commissioned report documented patterns of abuse of nuns and friars by superiors inside religious orders, the latest reckoning over abuse inside the Catholic Church. The report called for independent reporting channels and protection for those who come forward.",
     "Vatican report / AP"),
    (14, "EUROPE", "Ukraine hits Sverdlov explosives plant and 53rd Arsenal in Russia",
     "Ukraine struck one of Russia's largest explosives producers, the Sverdlov plant, and other military-industrial targets in western and southern Russia overnight, President Zelenskiy said.", "Reuters"),
    (15, "EUROPE", "Poland recommends ban on Russian athletes at events on its soil",
     "Poland's sports ministry recommended that Russian athletes not be allowed at any sporting events held in the country, citing sabotage and airspace incursions.", "Reuters"),
    (16, "EUROPE", "Europe moves to strengthen cybersecurity against AI threats",
     "European officials called for stronger cybersecurity defences as AI-powered attacks grow, with new coordination measures discussed this week.", "AFP"),
    (17, "ASIA-PACIFIC", "Russian spy sanctioned by UK is back living and working in Japan",
     "A Russian intelligence operative sanctioned by Britain has returned to living and working in Japan, the Japan Times reported, raising questions for Tokyo.", "Japan Times"),
    (18, "ASIA-PACIFIC", "Japan to slash GSDF personnel by 10,000 over 10 years",
     "Japan plans to cut Ground Self-Defense Force personnel by 10,000 over the next decade as it reshapes its forces, the Japan Times reported.", "Japan Times"),
    (19, "ASIA-PACIFIC", "China fired satellite weapon at missile in space test, reports say",
     "China fired a satellite-based weapon at a missile in an unprecedented space test, according to reports carried by the Japan Times.", "Japan Times"),
    (20, "ASIA-PACIFIC", "HK model's ex-husband and in-laws found guilty of her murder",
     "The ex-husband and in-laws of a Hong Kong model were found guilty of her murder, in a case that shocked the city.", "AFP / Manila Times"),
    (21, "ASIA-PACIFIC", "South Korea cuts ex-president's jail term over drone flights",
     "A South Korean court reduced the former president's jail term connected to drone flights toward North Korea, the Manila Times reported.", "Manila Times"),
    (22, "ASIA-PACIFIC", "Japan to scrap anime-promoting fund after heavy losses",
     "Japan will wind down a government fund set up to promote anime overseas after it ran up heavy losses, reports said.", "Japan Times"),
    (23, "ASIA-PACIFIC", "Botswana-born cheetah has 4 cubs at Kuno; India's total hits 66",
     "A cheetah born in Botswana gave birth to four cubs at India's Kuno National Park, taking the country's cheetah count to 66.", "Jagran"),
    (24, "ASIA-PACIFIC", "Gagan Narang takes over as Indian Olympic Association president",
     "Olympic bronze medallist Gagan Narang began an unopposed four-year term as president of the Indian Olympic Association.", "Jagran"),
    (25, "MIDDLE EAST", "Eisenkot nears forming government in Israel, reports say",
     "Former military chief Gadi Eisenkot moved closer to forming a government in Israel after a former prime minister's rival move failed, local reports said.", "Manila Times"),
    (26, "MIDDLE EAST", "Syria says it will not repay Assad-era debts to Russia, Iran",
     "Syria's finance minister said Damascus will not pay debts to Russia and Iran that were acquired during the rule of former president Bashar al-Assad.", "Jagran"),
    (27, "MIDDLE EAST", "Turkish vice president meets Iran's president in Tehran",
     "Turkey's Vice President Cevdet Yilmaz met Iranian President Masoud Pezeshkian in Tehran, stressing diplomatic channels for a lasting resolution to the conflict.", "Yeni Safak"),
    (28, "AFRICA", "UN condemns drone strike on humanitarian guesthouse in Sudan",
     "The United Nations condemned a drone strike on a humanitarian guesthouse in Sudan, as the war's toll on aid operations deepened.", "UN News"),
    (29, "AFRICA", "20+ countries meet in Cairo on Sudan as UAE leaves Quad",
     "Diplomats from more than 20 countries and institutions met in Cairo to push Sudan's political process and a sustained humanitarian ceasefire, as the UAE announced its withdrawal from the Quad mechanism.", "EU / Yeni Safak"),
    (30, "AMERICAS", "Four Texas deputies wounded, suspect dead in Houston standoff",
     "Four sheriff's deputies were wounded and a suspect died after a standoff in the Houston area, authorities said.", "AP"),
    (31, "AMERICAS", "Flu surges across the US on holiday shopping and gatherings",
     "Influenza is surging across the United States, fuelled by holiday shopping and gatherings, health officials said.", "AP / Manila Times"),
    (32, "AMERICAS", "Trump: Putin unlikely at Florida G20; Lavrov to lead Russia",
     "President Trump said he did not think Vladimir Putin would attend this month's G20 summit in Florida; Russia said Foreign Minister Sergey Lavrov would lead its delegation.", "Reuters"),
    (33, "AMERICAS", "Canada's Carney unveils climate plan, concedes targets will be missed",
     "Prime Minister Mark Carney unveiled a new climate plan and said Canada will miss its emissions targets, drawing mixed reactions at home.", "Manila Times"),
    (34, "WORLD", "Gukesh grinds out tough draw in Game 7 of world chess title fight",
     "World champion D Gukesh played out a tough draw in Game 7 against Javokhir Sindarov as the world chess championship continued.", "FIDE / Chess.com"),
    (35, "WORLD", "Spotify's 'faraway musical twin' has users hunting for each other",
     "Spotify told users who their faraway musical twin is, and listeners immediately wanted to find them in real life, the AP reported.", "AP"),
    (36, "EUROPE", "After 134 years, 'human zoo' dead return home from Paris",
     "Six Indigenous people from South America who died in Paris's 19th-century 'human zoo' exhibitions are finally heading home after 134 years.", "Manila Times"),
]

# Verification badge for the scene stories (1-13), stated honestly:
# CONFIRMED = two or more independent outlets; OFFICIAL = the
# authority's own statement or document; REPORTED = single-source or
# agency reporting; DATA = published figures / official data.
BADGES = {
    1: "CONFIRMED", 2: "OFFICIAL", 3: "OFFICIAL", 4: "DATA",
    5: "CONFIRMED", 6: "REPORTED", 7: "OFFICIAL", 8: "CONFIRMED",
    9: "OFFICIAL", 10: "REPORTED", 11: "OFFICIAL", 12: "REPORTED",
    13: "OFFICIAL",
}

# Short two-line detail for the mid cards (4-13), cut from the full
# paragraphs above so the cards read as articles, not headlines.
SHORT = {
    4: "WMO: strongest since 1950; Pacific +3.7°C in December, near-100% chance it lasts through March.",
    5: "Storms flooded Gaza's camps; a five-year-old died and 20,000+ tents were damaged, the UN said.",
    6: "Kim's Beijing summit ends with a pledge to tighten ties; he went home by special train at dawn.",
    7: "Repo rate up 50bp to 6% in a 5-1 vote, the second hike in two months, as core inflation broadens.",
    8: "Paris deal: more boardings and inspections of shadow-fleet tankers; the EU lists about 670 ships.",
    9: "Closure for a two-year renovation is allowed; demolition and adding Trump's name stay blocked.",
    10: "Nvidia admits export-control failures after the China chips row; Trump defends CEO Jensen Huang.",
    11: "A court recognised a same-sex marriage performed overseas, a step toward equality, campaigners say.",
    12: "Wong's lawyers call his ten-year national-security sentence excessive; a hearing date is awaited.",
    13: "The Vatican-commissioned report documents abuse of nuns and friars and urges independent channels.",
}

# One-line significance note for the three lead stories.
WHY = {
    1: "A fifth winter of strikes reaches the capital's embassies and power grid.",
    2: "Indonesia's worst Papua violence in years, lit by a dormitory attack and false reports.",
    3: "A fatal blast inside Russia's closed nuclear research city, with safety questions open.",
}

# The day in six numbers: (value, caption)
BIG_NUMBERS = [
    ("25", "killed in Kyiv strikes"),
    ("62", "dead in Papua riots"),
    ("+3.7°C", "Pacific El Niño anomaly"),
    ("6%", "India's new repo rate"),
    ("19+", "nations vs shadow fleet"),
    ("11,000+", "evacuated in Papua"),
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
    1: (30.5, 50.4, "Kyiv"), 2: (138.9, -4.1, "Papua"),
    3: (43.3, 54.9, "Sarov"), 4: (-150.0, 0.0, "Pacific"),
    5: (34.3, 31.4, "Gaza"), 6: (116.4, 39.9, "Beijing"),
    7: (77.2, 28.6, "Delhi"), 8: (2.3, 48.9, "Paris"),
    9: (-77.0, 38.9, "Washington"), 10: (-121.9, 37.4, "Silicon Valley"),
    11: (139.7, 35.7, "Tokyo"), 12: (114.2, 22.3, "Hong Kong"),
    13: (12.5, 41.9, "Vatican"), 14: (44.0, 56.3, "Nizhny Novgorod"),
    15: (21.0, 52.2, "Warsaw"), 16: (4.9, 52.4, "Amsterdam"),
    17: (139.7, 35.7, "Tokyo"), 18: (138.3, 36.2, "Honshu"),
    19: (110.0, 30.0, "in orbit"), 20: (114.2, 22.3, "Hong Kong"),
    21: (127.0, 37.5, "Seoul"), 22: (139.7, 35.7, "Tokyo"),
    23: (77.6, 25.9, "Kuno"), 24: (77.2, 28.6, "Delhi"),
    25: (34.9, 32.1, "Tel Aviv"), 26: (36.3, 33.5, "Damascus"),
    27: (51.4, 35.7, "Tehran"), 28: (30.2, 15.6, "Khartoum"),
    29: (31.2, 30.0, "Cairo"), 30: (-95.4, 29.8, "Houston"),
    31: (-98.0, 39.0, "United States"), 32: (-81.7, 25.8, "Florida"),
    33: (-75.7, 45.4, "Ottawa"), 34: (6.1, 46.2, "Geneva"),
    35: (-74.0, 40.7, "New York"), 36: (2.3, 48.9, "Paris"),
}

# The day in UTC, approximate markers from the day's reporting.
TIMELINE = [
    ("00Z", "Asia wakes: Papua toll, RBI"),
    ("03Z", "Sarov blast reports"),
    ("06Z", "El Niño warnings roll"),
    ("09Z", "Paris fleet fallout"),
    ("12Z", "Gaza flood toll rises"),
    ("15Z", "Kennedy Center ruling"),
    ("18Z", "G20: Lavrov, not Putin"),
    ("21Z", "US flu + Texas standoff"),
]

# Checked and left out, with the reason (date discipline).
EXCLUDED = [
    "OSCE ministerial in Lugano - opened 3 Dec, no new 5 Dec development",
    "Nobel Peace Centre chief's ouster - announced 3 Dec",
    "Bitcoin's near-14% tumble - 4 Dec market close, not 5 Dec",
    "Seoul's record 2027 budget vote - passed 4 Dec",
]
