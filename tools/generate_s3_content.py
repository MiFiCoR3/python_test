#!/usr/bin/env python3
"""Generate S3 starting history for Operation Postern.

Outputs:
  OperationPostern/history/countries/<TAG - Name>.txt   (29 countries + SOV/SPR stubs)
  OperationPostern/history/units/<TAG>_1936.txt         (land OOB: templates + divisions)
  OperationPostern/common/bookmarks/postern_1936.txt
  OperationPostern/localisation/{russian,english}/postern_global_l_*.yml (bookmark keys)

Capital state/province ids are the vanilla 1.20 capitals (cross-checked against the
1.20.1 state list). Characters are recruited (from S2 files) BEFORE set_politics, as
the engine requires. Air and naval OOBs are intentionally deferred to the country
stages (they need DLC-split variant files); see docs/S3_NOTES.md.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD = ROOT / "OperationPostern"

# tag, history filename, capital state, capital province, ruling party,
# last_election, freq months, elections_allowed, popularities (dem, com, fas, neu),
# stability, war_support, research slots, laws (conscription, economy, trade),
# tech tier (land/air/airlite), divisions (infantry, cavalry, mountain),
# bookmark desc EN, bookmark desc RU
DATA = [
 ("GER","GER - Germany.txt",64,6521,"democratic","1934.1.15",48,"yes",(55,10,25,10),0.45,0.35,4,("volunteer_only","civilian_economy","export_focus"),"land",(9,1,1),"Germany between Kaiser, Reichstag and National Renewal.","Германия между кайзером, рейхстагом и Национальным обновлением."),
 ("RUS","RUS - Russia.txt",219,6380,"democratic","1935.2.1",60,"yes",(45,5,5,45),0.55,0.45,4,("extensive_conscription","early_economy","limited_exports"),"air",(58,8,2),"Alexei II's constitutional empire of three court cliques.","Конституционная империя Алексея II и трёх придворных клик."),
 ("FRA","FRA - France.txt",16,11506,"democratic","1932.5.8",48,"yes",(62,28,5,5),0.50,0.40,4,("limited_conscription","early_economy","limited_exports"),"air",(42,0,4),"The Republic behind the Maginot Line, arguing over prevention.","Республика за линией Мажино, спорящая о превентиве."),
 ("ENG","ENG - United Kingdom.txt",126,6103,"democratic","1935.11.14",60,"yes",(85,10,1,4),0.65,0.35,4,("volunteer_only","civilian_economy","free_trade"),"air",(18,0,0),"An overstretched empire facing a succession year.","Перенапряжённая империя в год смены монарха."),
 ("ITA","ITA - Italy.txt",2,9904,"fascism","1934.3.25",48,"no",(5,5,80,10),0.60,0.40,4,("limited_conscription","war_economy","limited_exports"),"air",(34,0,4),"Fascist Italy choosing between Adriatic and Mediterranean.","Фашистская Италия выбирает между Адриатикой и Средиземноморьем."),
 ("POL","POL - Poland.txt",10,3544,"neutrality","1935.9.8",60,"no",(20,15,10,55),0.45,0.40,3,("limited_conscription","early_economy","limited_exports"),"air",(26,2,0),"Poland in the pincers of Berlin and Petrograd.","Польша в клещах Берлина и Петрограда."),
 ("CZE","CZE - Czechoslovakia.txt",9,11542,"democratic","1935.5.19",72,"yes",(65,12,3,20),0.55,0.40,3,("limited_conscription","early_economy","limited_exports"),"air",(21,0,3),"A democratic federation holding its border mountains.","Демократическая федерация держит свои пограничные горы."),
 ("AUS","AUS - Austria.txt",4,11666,"neutrality","1933.11.19",48,"no",(25,20,20,35),0.40,0.30,2,("volunteer_only","civilian_economy","limited_exports"),"land",(8,0,0),"A rump republic between Anschluss and independence.","Республика-обрубок между аншлюсом и независимостью."),
 ("HUN","HUN - Hungary.txt",43,9660,"neutrality","1935.3.31",48,"no",(15,5,20,60),0.45,0.40,3,("limited_conscription","early_economy","limited_exports"),"land",(8,2,0),"Trianon Hungary under the Regent, dreaming of revision.","Венгрия после Трианона при регенте мечтает о ревизии."),
 ("ROM","ROM - Romania.txt",46,9617,"neutrality","1933.12.20",48,"no",(30,5,10,55),0.45,0.35,3,("limited_conscription","early_economy","limited_exports"),"air",(18,0,0),"Greater Romania selling oil to every bidder.","Великая Румыния продаёт нефть всем претендентам."),
 ("YUG","YUG - Yugoslavia.txt",107,11586,"neutrality","1935.5.5",48,"no",(20,5,10,65),0.35,0.40,3,("limited_conscription","civilian_economy","limited_exports"),"land",(18,0,2),"A kingdom split between Belgrade centralism and Zagreb.","Королевство между белградским централизмом и Загребом."),
 ("BUL","BUL - Bulgaria.txt",48,949,"neutrality","1934.5.6",48,"no",(20,10,15,55),0.40,0.35,2,("limited_conscription","early_economy","limited_exports"),"land",(10,0,0),"A tsarist kingdom eyeing Macedonia and the Aegean.","Царское королевство смотрит на Македонию и Эгеиду."),
 ("GRE","GRE - Greece.txt",47,4109,"neutrality","1936.1.26",48,"no",(30,10,10,50),0.35,0.35,2,("limited_conscription","civilian_economy","limited_exports"),"land",(10,0,2),"Venizelists against royalists over an Aegean kingdom.","Венизелисты против роялистов в эгейском королевстве."),
 ("TUR","TUR - Turkey.txt",49,11747,"neutrality","1935.2.8",48,"no",(45,0,0,55),0.60,0.45,3,("limited_conscription","early_economy","closed_economy"),"air",(18,2,2),"Kemalist Turkey holding the Straits lever.","Кемалистская Турция держит рычаг Проливов."),
 ("SPA","SPA - Spain.txt",41,3938,"democratic","1936.2.16",48,"yes",(55,25,8,12),0.30,0.25,3,("limited_conscription","civilian_economy","limited_exports"),"air",(14,0,2),"A fragile republic one election from civil war.","Хрупкая республика в одном выборах от гражданской войны."),
 ("FIN","FIN - Finland.txt",111,11105,"democratic","1933.6.21",48,"yes",(60,12,8,20),0.50,0.40,2,("volunteer_only","civilian_economy","export_focus"),"airlite",(6,0,2),"An autonomous Grand Duchy under the imperial crown.","Автономное Великое княжество под имперской короной."),
 ("LIT","LIT - Lithuania.txt",11,6296,"neutrality","1936.6.14",48,"no",(15,5,15,65),0.45,0.35,2,("limited_conscription","civilian_economy","limited_exports"),"land",(7,0,0),"National Lithuania mourning Vilnius at Kaunas.","Националистическая Литва оплакивает Вильнюс в Каунасе."),
 ("LAT","LAT - Latvia.txt",808,9340,"neutrality","1934.5.15",48,"no",(25,10,10,55),0.45,0.35,2,("limited_conscription","civilian_economy","export_focus"),"land",(7,0,0),"Ulmanis Latvia of order, farms and Riga transit.","Латвия Улманиса: порядок, фермы и рижский транзит."),
 ("EST","EST - Estonia.txt",812,3152,"neutrality","1936.2.23",48,"no",(25,10,15,50),0.50,0.40,2,("limited_conscription","civilian_economy","export_focus"),"land",(6,0,0),"Päts Estonia of land reform and island straits.","Эстония Пятса: земельная реформа и островные проливы."),
 ("SWE","SWE - Sweden.txt",141,6050,"democratic","1932.9.18",48,"yes",(70,10,1,19),0.65,0.25,3,("limited_conscription","early_economy","export_focus"),"air",(8,0,0),"Armed-neutral Sweden selling iron ore to both camps.","Вооружённая нейтральная Швеция продаёт руду обоим лагерям."),
 ("NOR","NOR - Norway.txt",110,6115,"democratic","1933.10.16",48,"yes",(68,12,2,18),0.60,0.25,2,("volunteer_only","civilian_economy","export_focus"),"land",(6,0,0),"Neutral Norway guarding Narvik and the fjords.","Нейтральная Норвегия стережёт Нарвик и фьорды."),
 ("DEN","DEN - Denmark.txt",37,6287,"democratic","1935.10.22",48,"yes",(72,8,1,19),0.65,0.25,2,("volunteer_only","civilian_economy","export_focus"),"land",(6,0,0),"Denmark astride the straits, mirrored in Schleswig.","Дания на Проливах, отражённая в Шлезвиге."),
 ("HOL","HOL - Netherlands.txt",7,391,"democratic","1933.4.26",48,"yes",(75,12,2,11),0.55,0.30,3,("limited_conscription","early_economy","export_focus"),"land",(10,0,0),"Neutral Netherlands of waterlines and the Indies.","Нейтральные Нидерланды водяных линий и Индии."),
 ("BEL","BEL - Belgium.txt",6,516,"democratic","1932.11.27",48,"yes",(70,18,4,8),0.50,0.30,3,("limited_conscription","early_economy","limited_exports"),"land",(12,0,0),"Belgium choosing between guarantees and solitude.","Бельгия выбирает между гарантиями и одиночеством."),
 ("SWI","SWI - Switzerland.txt",3,9620,"democratic","1935.10.27",48,"yes",(78,14,1,7),0.65,0.20,2,("volunteer_only","civilian_economy","export_focus"),"land",(6,0,0),"Switzerland, a porcupine of passes and militia.","Швейцария — дикобраз перевалов и ополчения."),
 ("POR","POR - Portugal.txt",112,11805,"neutrality","1934.12.16",48,"no",(10,2,13,75),0.55,0.25,2,("volunteer_only","civilian_economy","closed_economy"),"land",(10,0,0),"Salazar's corporative Portugal behind Atlantic calm.","Корпоративная Португалия Салазара за атлантическим спокойствием."),
 ("IRE","IRE - Ireland.txt",113,11293,"democratic","1933.1.24",72,"yes",(90,3,2,5),0.45,0.30,2,("volunteer_only","civilian_economy","export_focus"),"land",(6,0,0),"Ireland shedding the dominion link step by step.","Ирландия шаг за шагом сбрасывает связь с доминионом."),
 ("ALB","ALB - Albania.txt",44,9914,"neutrality","1933.11.21",48,"no",(5,0,5,90),0.40,0.30,2,("volunteer_only","civilian_economy","closed_economy"),"land",(5,0,0),"Zog's Albania between Belgrade, Athens and Rome.","Албания Зогу между Белградом, Афинами и Римом."),
 ("DAN","DAN - Danzig.txt",85,None,"democratic","1935.11.6",48,"yes",(55,8,22,15),0.45,0.30,2,("volunteer_only","civilian_economy","free_trade"),"land",(0,0,0),"The Free City balancing Berlin, Warsaw and Geneva.","Вольный город балансирует Берлин, Варшаву и Женеву."),
]

TECHS = {
    "land": ["infantry_weapons", "infantry_weapons1", "gw_artillery", "basic_train"],
    "airlite": ["infantry_weapons", "infantry_weapons1", "gw_artillery", "basic_train", "early_fighter"],
    "air": ["infantry_weapons", "infantry_weapons1", "gw_artillery", "interwar_antiair", "basic_train", "early_fighter", "early_bomber"],
}

RUS_STARTERS = ["OP_RUS_constitutional_monarchy", "OP_RUS_galician_annexation",
                "OP_RUS_trans_siberian_lifeline", "OP_RUS_straits_question"]

# Placeholder flag palettes (top, bottom, emblem) as RGB. These are synthetic
# interim banners in the exact vanilla sizes; country stages may replace them
# with designed flags. No extremist symbology is used anywhere.
FLAG_PALETTE = {
    "GER": ((36, 36, 38), (36, 36, 38), (212, 175, 55)),
    "RUS": ((58, 95, 160), (240, 240, 235), (212, 175, 55)),
    "FRA": ((38, 74, 141), (214, 64, 70), (240, 240, 235)),
    "ENG": ((25, 55, 120), (170, 35, 45), (245, 245, 240)),
    "ITA": ((28, 110, 70), (190, 45, 50), (245, 245, 240)),
    "POL": ((220, 220, 215), (190, 45, 55), (120, 40, 45)),
    "CZE": ((245, 245, 240), (75, 110, 170), (30, 80, 150)),
    "AUS": ((190, 45, 55), (190, 45, 55), (245, 245, 240)),
    "HUN": ((190, 55, 60), (245, 245, 240), (40, 120, 70)),
    "ROM": ((45, 85, 155), (215, 165, 45), (190, 45, 55)),
    "YUG": ((75, 110, 170), (245, 245, 240), (190, 45, 55)),
    "BUL": ((240, 240, 235), (45, 130, 80), (190, 45, 55)),
    "GRE": ((45, 95, 165), (45, 95, 165), (245, 245, 240)),
    "TUR": ((195, 45, 50), (195, 45, 50), (245, 245, 240)),
    "SPA": ((195, 60, 45), (240, 200, 70), (195, 60, 45)),
    "FIN": ((245, 245, 250), (245, 245, 250), (30, 70, 140)),
    "LIT": ((240, 200, 60), (55, 130, 80), (190, 55, 45)),
    "LAT": ((150, 40, 45), (150, 40, 45), (245, 245, 240)),
    "EST": ((45, 85, 155), (40, 40, 40), (245, 245, 240)),
    "SWE": ((45, 95, 160), (45, 95, 160), (240, 200, 60)),
    "NOR": ((190, 45, 50), (190, 45, 50), (245, 245, 240)),
    "DEN": ((195, 45, 50), (195, 45, 50), (245, 245, 240)),
    "HOL": ((190, 60, 45), (245, 245, 240), (45, 85, 155)),
    "BEL": ((40, 40, 42), (240, 200, 60), (190, 45, 55)),
    "SWI": ((205, 45, 50), (205, 45, 50), (245, 245, 240)),
    "POR": ((55, 120, 75), (195, 50, 45), (245, 245, 240)),
    "IRE": ((50, 140, 85), (245, 245, 240), (235, 130, 60)),
    "ALB": ((205, 45, 50), (205, 45, 50), (40, 40, 40)),
    "DAN": ((200, 55, 45), (245, 245, 240), (200, 55, 45)),
    "SOV": ((180, 35, 35), (180, 35, 35), (245, 210, 80)),
    "SPR": ((195, 60, 45), (240, 200, 70), (195, 60, 45)),
}


def write_flag_tga(path, width, height, top, bottom, emblem):
    """Write an uncompressed 32-bit TGA (top-left origin) placeholder flag."""
    header = bytearray(18)
    header[2] = 2  # truecolor image
    header[12:14] = width.to_bytes(2, "little")
    header[14:16] = height.to_bytes(2, "little")
    header[16] = 32
    header[17] = 0x20  # top-left origin
    pixels = bytearray()
    cx, cy = (width - 1) / 2.0, (height - 1) / 2.0
    rx, ry = max(width * 0.16, 1.0), max(height * 0.24, 1.0)
    for y in range(height):
        for x in range(width):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                rgb = emblem
            elif y < height * 0.55:
                rgb = top
            else:
                rgb = bottom
            r, g, b = rgb
            pixels += bytes((b, g, r, 255))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(bytes(header) + bytes(pixels))


def generate_flags(tags):
    gfx = MOD / "gfx" / "flags"
    for tag in tags:
        top, bottom, emblem = FLAG_PALETTE[tag]
        write_flag_tga(gfx / f"{tag}.tga", 82, 52, top, bottom, emblem)
        write_flag_tga(gfx / "medium" / f"{tag}.tga", 41, 26, top, bottom, emblem)
        write_flag_tga(gfx / "small" / f"{tag}.tga", 10, 7, top, bottom, emblem)


def s2_ids(tag, folder, pattern):
    path = MOD / folder / f"postern_{tag.lower()}.txt"
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    seen = []
    for m in re.finditer(pattern, text, re.M):
        if m.group(1) not in seen:
            seen.append(m.group(1))
    return seen


def template_block(tag, kind, with_artillery_support):
    lines = []
    if kind == "inf":
        name = f"{tag} Infantry Division"
        regiments = [("infantry", x, y) for x in range(3) for y in range(3)] + [("artillery_brigade", 3, 1)]
    elif kind == "cav":
        name = f"{tag} Cavalry Division"
        regiments = [("cavalry", x, y) for x in range(2) for y in range(3)]
    else:
        name = f"{tag} Mountain Division"
        regiments = [("mountaineers", x, y) for x in range(2) for y in range(3)]
    lines.append("division_template = {")
    lines.append(f'\tname = "{name}"')
    lines.append("\tregiments = {")
    for unit, x, y in regiments:
        lines.append(f"\t\t{unit} = {{ x = {x} y = {y} }}")
    lines.append("\t}")
    if with_artillery_support:
        lines.append("\tsupport = {")
        lines.append("\t\tartillery = { x = 0 y = 0 }")
        lines.append("\t}")
    lines.append("}")
    return name, lines


def make_oob(row):
    tag, _fn, _cs, cap_prov, _rp, _le, _fq, _ea, _pop, _st, _ws, _rs, _laws, _tech, divs, _be, _br = row
    inf_n, cav_n, mnt_n = divs
    lines = [f"# Operation Postern (S3) land OOB for {tag}.",
             "# Deployment is concentrated at the capital province in this skeleton;",
             "# redistribution to borders is done in the country stages with the map."]
    templates = []
    if inf_n or tag == "DAN":
        templates.append(("inf", True))
    if cav_n:
        templates.append(("cav", False))
    if mnt_n:
        templates.append(("mnt", False))
    names = {}
    for kind, support in templates:
        name, block = template_block(tag, kind, support)
        names[kind] = name
        lines += block
    lines.append("")
    lines.append("units = {")
    counter = 0
    equip = "1" if tag == "GER" else "0.85"
    experi = "0.2" if tag in ("GER", "RUS", "FRA", "ENG", "ITA") else "0.1"
    for kind, count in (("inf", inf_n), ("cav", cav_n), ("mnt", mnt_n)):
        for _ in range(count):
            counter += 1
            lines.append("\tdivision = {")
            lines.append(f'\t\tname = "{counter}. {names[kind]}"')
            lines.append(f"\t\tlocation = {cap_prov}")
            lines.append(f'\t\tdivision_template = "{names[kind]}"')
            lines.append(f"\t\tstart_experience_factor = {experi}")
            lines.append(f"\t\tstart_equipment_factor = {equip}")
            lines.append("\t}")
    lines.append("}")
    return "\n".join(lines) + "\n"


def make_history(row, char_ids, idea_ids):
    (tag, _fn, cap_state, _cap_prov, ruling, last_election, freq, allowed, pop,
     stability, war_support, research, laws, tech_tier, _divs, _be, _br) = row
    lines = [f"# Operation Postern (S3) starting history for {tag}.",
             "# Characters are recruited before set_politics (engine requirement).",
             f"capital = {cap_state}", f'oob = "{tag}_1936"', ""]
    for cid in char_ids:
        lines.append(f"recruit_character = {cid}")
    lines += [
        "",
        "set_politics = {",
        f"\truling_party = {ruling}",
        f'\tlast_election = "{last_election}"',
        f"\telection_frequency = {freq}",
        f"\telections_allowed = {allowed}",
        "}",
        "set_popularities = {",
        f"\tdemocratic = {pop[0]}",
        f"\tcommunism = {pop[1]}",
        f"\tfascism = {pop[2]}",
        f"\tneutrality = {pop[3]}",
        "}",
        "add_ideas = {",
    ]
    for law in laws:
        lines.append(f"\t{law}")
    for iid in idea_ids:
        lines.append(f"\t{iid}")
    lines += [
        "}",
        f"set_research_slots = {research}",
        "set_technology = {",
    ]
    for tech in TECHS[tech_tier]:
        lines.append(f"\t{tech} = 1")
    lines += [
        "}",
        f"set_stability = {stability:.2f}",
        f"set_war_support = {war_support:.2f}",
        "",
    ]
    return "\n".join(lines)


def starter_ideas(tag, idea_ids):
    if tag == "GER":
        return idea_ids[:5]
    if tag == "RUS":
        return [i for i in RUS_STARTERS if i in idea_ids]
    return idea_ids[:4]


STUBS = [
    ("SOV", "SOV - Soviet Union.txt", 219, "communism", "1936.1.1"),
    ("SPR", "SPR - Spain.txt", 41, "democratic", "1936.2.16"),
]


def make_stub(tag, filename, capital, ruling, last_election):
    return (
        f"# Operation Postern (S3) landless stub for {tag}: its states are bulk-transferred\n"
        f"# to the mod's main tag by tools/build_from_vanilla.py; this tag remains only\n"
        f"# re-creatable. No army, no recruited characters.\n"
        f"capital = {capital}\n\n"
        "set_politics = {\n"
        f"\truling_party = {ruling}\n"
        f'\tlast_election = "{last_election}"\n'
        "\telection_frequency = 48\n"
        "\telections_allowed = no\n"
        "}\n"
        "set_popularities = {\n"
        f"\t{ruling} = 100\n"
        "}\n"
        "set_stability = 0.50\n"
        "set_war_support = 0.50\n"
    )


def esc(text):
    return text.replace("\\", "\\\\").replace('"', '\\"')


def main():
    total_divs = 0
    bookmark_tags = []
    loc = {"russian": {}, "english": {}}
    loc["english"]["postern_1936"] = "Operation Postern — 1936"
    loc["russian"]["postern_1936"] = "Операция Постерн — 1936"
    loc["english"]["postern_1936_desc"] = "An alternate 1936: Germany defeated in 1918, a constitutional Russian Empire, and a Europe armed by grievances."
    loc["russian"]["postern_1936_desc"] = "Альтернативный 1936 год: Германия разбита в 1918 году, конституционная Российская империя и Европа, вооружённая обидами."

    hist_dir = MOD / "history" / "countries"
    units_dir = MOD / "history" / "units"
    hist_dir.mkdir(parents=True, exist_ok=True)
    units_dir.mkdir(parents=True, exist_ok=True)

    for row in DATA:
        tag = row[0]
        char_ids = s2_ids(tag, "common/characters", rf"^\t({tag}_[A-Za-z0-9_]+) =")
        all_ideas = s2_ids(tag, "common/ideas", rf"^\t\t(OP_{tag}_[A-Za-z0-9_]+) =")
        starters = starter_ideas(tag, all_ideas)
        assert sum(row[8]) == 100, f"{tag} popularities sum {sum(row[8])} != 100"
        assert char_ids, f"{tag}: no S2 characters found"
        assert starters, f"{tag}: no starter ideas found"
        (hist_dir / row[1]).write_text(make_history(row, char_ids, starters), encoding="utf-8")
        (units_dir / f"{tag}_1936.txt").write_text(make_oob(row), encoding="utf-8")
        total_divs += sum(row[14])
        bookmark_tags.append(tag)
        loc["english"][f"{tag}_postern_desc"] = row[15]
        loc["russian"][f"{tag}_postern_desc"] = row[16]
        print(f"{tag}: chars={len(char_ids)} starter_ideas={len(starters)} divisions={sum(row[14])}")

    for tag, filename, capital, ruling, last_election in STUBS:
        (hist_dir / filename).write_text(make_stub(tag, filename, capital, ruling, last_election), encoding="utf-8")
        print(f"{tag}: landless stub history")

    generate_flags([r[0] for r in DATA] + [s[0] for s in STUBS])
    print(f"flags: {len(DATA) + len(STUBS)} tags x 3 sizes written")

    # bookmark
    blines = [
        "# Operation Postern (S3) bookmark: 1936 scenario with this mod's country set.",
        "bookmarks = {",
        "\tbookmark = {",
        "\t\tname = postern_1936",
        "\t\tdesc = postern_1936_desc",
        "\t\tdate = 1936.1.1.12",
        "\t\tpicture = GFX_select_date_1936",
        "\t\tdefault = yes",
        "\t\tdefault_country = GER",
        "\t\teffect = {",
        "\t\t\trandomize_weather = yes",
        "\t\t}",
    ]
    for tag in bookmark_tags:
        blines.append(f"\t\t{tag} = {{")
        blines.append(f"\t\t\thistory = {tag}_postern_desc")
        blines.append("\t\t}")
    blines += ["\t}", "}"]
    bpath = MOD / "common" / "bookmarks" / "postern_1936.txt"
    bpath.parent.mkdir(parents=True, exist_ok=True)
    bpath.write_text("\n".join(blines) + "\n", encoding="utf-8")

    for lang, header in (("russian", "l_russian:"), ("english", "l_english:")):
        body = "\n".join(f' {k}:0 "{esc(v)}"' for k, v in sorted(loc[lang].items()))
        suffix = "_l_russian.yml" if lang == "russian" else "_l_english.yml"
        out = MOD / "localisation" / lang / f"postern_global{suffix}"
        out.write_bytes(b"\xef\xbb\xbf" + f"{header}\n{body}\n".encode("utf-8"))

    print(f"total divisions: {total_divs}")
    print(f"history files: {len(DATA) + len(STUBS)} (incl. stubs), bookmark tags: {len(bookmark_tags)}")


if __name__ == "__main__":
    main()
