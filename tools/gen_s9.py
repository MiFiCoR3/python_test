#!/usr/bin/env python3
"""S9: Lithuania (42), Latvia (42), Estonia (42), Sweden (32), Norway (28), Denmark (28)."""
import genlib as G

PP = lambda n=50: [("pp", n)]


def chain(x, suffixes, icon="politics", cost=8, rew=None, prereq=None, mutex=None, y0=0, final_rew=None, first_rew=None):
    focuses = []
    for i, s in enumerate(suffixes):
        r = rew if rew else PP()
        if i == 0 and first_rew: r = first_rew
        if i == len(suffixes) - 1 and final_rew: r = final_rew
        focuses.append((s, icon, cost, r))
    b = {"x": x, "focuses": focuses, "y0": y0}
    if prereq: b["prereq"] = prereq
    if mutex: b["mutex"] = mutex
    return b


def open_chain(pairs):
    return {"x": 2, "focuses": [(s, ic, 10, PP(40) if i % 2 == 0 else [("stab", 0.03)]) for i, (s, ic) in enumerate(pairs)]}


def reaction(n, tru, ten, dru, den):
    return {"n": n, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "triggered_only": True,
            "options": [("Выступить с нотой", "Send a protest note", [("pp", 25)]),
                        ("Выжидать", "Wait and see", [("stab", 0.03)])]}


def intro(tru, ten, dru, den, oa, ob):
    return {"n": 1, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "triggered_only": True, "options": [(oa[0], oa[1], oa[2]), (ob[0], ob[1], ob[2])]}


def special(n, tru, ten, dru, den, opts):
    return {"n": n, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "triggered_only": True, "options": opts}


# ================= LITHUANIA (42)
G.NAME_OVERRIDES.update({
    "vilnius_question": ("Вильнюсский вопрос", "The Vilnius Question"),
    "national_lithuania": ("Национальная Литва", "National Lithuania"),
    "democratic_lithuania": ("Демократическая Литва", "Democratic Lithuania"),
    "lithuania_endures": ("Литва выстоит", "Lithuania Endures"),
    "memel_harbor": ("Клайпедский порт", "Memel Harbour"),
})
lit_branches = [
    open_chain([("kaunas_government", "politics"), ("lithuanian_statehood", "politics"), ("vilnius_question", "diplomacy"),
                ("memel_harbor", "economy"), ("army_lithuanian", "military"), ("state_program", "politics")]),
    chain(0, ["smetona_course", "national_unity_lit", "vilnius_claim_drive", "national_government_lit",
              "army_loyalty_lit", "national_lithuania_prep", "national_lithuania"],
          prereq=["state_program"], mutex=["democratic_front_lit", "workers_movement_lit"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_lit_national_path"), ("stab", 0.03)]),
    chain(1, ["democratic_front_lit", "peasant_union_lit", "parliamentary_course_lit",
              "democratic_government_lit_prep", "democratic_lithuania_prep", "democratic_lithuania"],
          icon="reform", prereq=["state_program"], mutex=["smetona_course", "workers_movement_lit"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_lit_democratic_path")]),
    chain(3, ["workers_movement_lit", "left_front_lit", "social_reforms_lit2", "left_government_lit", "red_lithuania"],
          icon="unrest", prereq=["state_program"], mutex=["smetona_course", "democratic_front_lit"],
          final_rew=[("flag", "postern_lit_left_path"), ("war", 0.04)]),
    chain(4, ["agriculture_lit", "amber_coast", "war_economy_lit"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_lit", "border_defense_lit", "memel_garrison", "defense_plan_lit"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["kaunas_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["memel_watch", "memel_defense"], icon="diplomacy", cost=10, prereq=["kaunas_diplomacy"], y0=2,
          final_rew=[("flag", "postern_lit_memel_path"), ("war", 0.03)]),
    chain(7, ["wilno_negotiation_lit", "wilno_claim"], icon="diplomacy", cost=10, prereq=["kaunas_diplomacy"], y0=2,
          first_rew=[("pp", 40), ("event", "postern_lithuania.53")],
          final_rew=[("flag", "postern_lit_wilno_path"), ("war", 0.04)]),
    chain(8, ["latvian_cooperation", "baltic_cooperation_lit"], icon="diplomacy", cost=10, prereq=["kaunas_diplomacy"], y0=2,
          final_rew=[("flag", "postern_lit_latvian_path"), ("tags_event", [("LAT", "postern_latvia.50")])]),
    chain(9, ["russian_watch_lit", "baltic_orientation_lit"], icon="diplomacy", cost=10, prereq=["kaunas_diplomacy"], y0=2,
          final_rew=[("flag", "postern_lit_baltic_path")]),
    chain(10, ["baltic_defense_plan", "lithuania_endures"], icon="military", cost=12, prereq=["vilnius_claim_drive"],
          final_rew=[("flag", "postern_lit_final_path"), ("war", 0.04)]),
]
print("LIT focuses:", G.write_tree("LIT", lit_branches, target=42)[0])
lit_events = [
    intro("Литва 1936 года", "Lithuania in 1936",
          "Националистическая Литва оплакивает Вильнюс в Каунасе. Мемель, поляки и соседи — вечные вопросы маленькой страны.",
          "National Lithuania mourns Vilnius from Kaunas. Memel, the Poles and neighbours are the eternal questions of a small country.",
          ("Следить за Каунасом", "Watch Kaunas", [("pp", 25)]), ("Следить за Вильнюсом", "Watch Vilnius", [("stab", 0.02)])),
]
lit_events += G.pulse_list("LIT", [
    ("Вильнюс", "Vilnius"), ("Клайпеда и порт", "Klaipeda and the port"),
    ("немецкое меньшинство", "the German minority"), ("латышское сотрудничество", "Latvian cooperation"),
], start_n=2)
lit_events += [
    reaction(50, "Берлин претендует на Мемель", "Berlin Claims Memel",
             "Германия претендует на Мемельский край. Каунас отвечает твёрдостью и гарнизонами.",
             "Germany claims the Memel territory. Kaunas answers with firmness and garrisons."),
    reaction(51, "Варшава и Вильнюс", "Warsaw and Vilnius",
             "Польша предлагает переговоры по Вильнюсу. Каунас не намерен уступать столичную мечту.",
             "Poland proposes talks on Vilnius. Kaunas will not yield its capital dream."),
    reaction(52, "Рига предлагает сотрудничество", "Riga Proposes Cooperation",
             "Латвия ищет балтийского сотрудничества. Каунас приветствует.",
             "Latvia seeks Baltic cooperation. Kaunas welcomes it."),
    special(53, "Напряжённость вокруг Вильнюса", "Tension around Vilnius",
            "Вильнюсский вопрос вновь обостряется: граница, газеты и армия на взводе.",
            "The Vilnius question sharpens again: border, press and army on edge.",
            [("Поднять гарнизоны", "Raise the garrisons", [("war", 0.04)]), ("Дипломатическая пауза", "A diplomatic pause", [("pp", 25)])]),
]
print("LIT events:", G.write_events("LIT", lit_events))
print("LIT decisions:", G.write_decisions("LIT", [
    ("kaunas_salon", "Каунасский салон", "Kaunas Salon", 30, 1, "has_completed_focus = OP_LIT_kaunas_government", False),
    ("vilnius_committee", "Вильнюсский комитет", "Vilnius Committee", 40, 2, "has_completed_focus = OP_LIT_vilnius_question", False),
    ("memel_port_board", "Совет Клайпедского порта", "Memel Port Board", 40, 0, "has_completed_focus = OP_LIT_memel_harbor", False),
    ("baltic_envoy_lit", "Балтийский посланник", "Baltic Envoy", 40, 0, "has_completed_focus = OP_LIT_latvian_cooperation", False),
    ("farmers_delegation_lit", "Крестьянская делегация", "Farmers' Delegation", 30, 3, "has_completed_focus = OP_LIT_peasant_union_lit", False),
]))
print("LIT extra characters:", G.write_extra_characters("LIT", [
    ("vincas_mickevicius", "advisor", None, "male", "Винцас Мицкявичюс", "Vincas Mickevičius",
     "Дипломат, балтийский эксперт.", "A diplomat, a Baltic expert."),
])[0])

# ================= LATVIA (42)
G.NAME_OVERRIDES.update({
    "ulmanis_course": ("Курс Улманиса", "Ulmanis Course"),
    "national_latvia": ("Национальная Латвия", "National Latvia"),
    "democratic_latvia": ("Демократическая Латвия", "Democratic Latvia"),
    "latvia_endures": ("Латвия выстоит", "Latvia Endures"),
})
lat_branches = [
    open_chain([("riga_government", "politics"), ("ulmanis_course", "politics"), ("latvian_statehood", "politics"),
                ("riga_transit", "economy"), ("army_latvian", "military"), ("state_program", "politics")]),
    chain(0, ["ulmanis_regime", "national_government_lat", "latvian_riflemen_tradition", "authoritarian_course_lat",
              "farmers_union_rule", "national_latvia_prep", "national_latvia"],
          prereq=["state_program"], mutex=["democratic_front_lat", "workers_movement_lat"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_lat_national_path"), ("stab", 0.03)]),
    chain(1, ["democratic_front_lat", "social_democrats_lat", "parliamentary_latvia", "democratic_government_lat_prep",
              "democratic_latvia_prep", "democratic_latvia"],
          icon="reform", prereq=["state_program"], mutex=["ulmanis_regime", "workers_movement_lat"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_lat_democratic_path")]),
    chain(3, ["workers_movement_lat", "left_front_lat", "left_government_lat_prep", "left_latvia_prep", "red_latvia"],
          icon="unrest", prereq=["state_program"], mutex=["ulmanis_regime", "democratic_front_lat"],
          final_rew=[("flag", "postern_lat_left_path"), ("war", 0.04)]),
    chain(4, ["riga_port_trade", "agriculture_lat", "war_economy_lat"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_lat", "border_defense_lat", "kurzeme_garrisons", "defense_plan_lat"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["riga_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["lithuanian_cooperation_lat", "baltic_cooperation_lat"], icon="diplomacy", cost=10, prereq=["riga_diplomacy"], y0=2,
          final_rew=[("flag", "postern_lat_lithuanian_path"), ("tags_event", [("LIT", "postern_lithuania.52")])]),
    chain(7, ["estonian_cooperation_lat", "gulf_cooperation_lat"], icon="diplomacy", cost=10, prereq=["riga_diplomacy"], y0=2,
          final_rew=[("flag", "postern_lat_estonian_path"), ("tags_event", [("EST", "postern_estonia.51")])]),
    chain(8, ["eastern_watch_lat", "western_watch_lat"], icon="diplomacy", cost=10, prereq=["riga_diplomacy"], y0=2,
          final_rew=[("flag", "postern_lat_watch_path"), ("stab", 0.02)]),
    chain(10, ["latvian_defense_plan", "latvia_endures"], icon="military", cost=12, prereq=["ulmanis_regime"],
          final_rew=[("flag", "postern_lat_final_path"), ("war", 0.04)]),
]
print("LAT focuses:", G.write_tree("LAT", lat_branches, target=42)[0])
lat_events = [
    intro("Латвия 1936 года", "Latvia in 1936",
          "Латвия Улманиса: порядок, фермы и рижский транзит. Между Германией и Россией приходится балансировать.",
          "Ulmanis' Latvia: order, farms and Riga transit. Balancing between Germany and Russia is the art of survival.",
          ("Следить за Ригой", "Watch Riga", [("pp", 25)]), ("Следить за Курземе", "Watch Kurzeme", [("stab", 0.02)])),
]
lat_events += G.pulse_list("LAT", [
    ("Рига и транзит", "Riga and transit"), ("Латгалия", "Latgale"), ("латышские стрелки", "the Latvian riflemen"),
    ("Курземе", "Kurzeme"), ("земельная реформа", "land reform"),
], start_n=2)
lat_events += [
    reaction(50, "Каунас предлагает сотрудничество", "Kaunas Proposes Cooperation",
             "Литва ищет балтийского сотрудничества. Рига заинтересована.",
             "Lithuania seeks Baltic cooperation. Riga is interested."),
    reaction(51, "Таллин предлагает сотрудничество", "Tallinn Proposes Cooperation",
             "Эстония ищет балтийского сотрудничества. Рига приветствует.",
             "Estonia seeks Baltic cooperation. Riga welcomes it."),
]
print("LAT events:", G.write_events("LAT", lat_events))
print("LAT decisions:", G.write_decisions("LAT", [
    ("riga_salon", "Рижский салон", "Riga Salon", 30, 1, "has_completed_focus = OP_LAT_riga_government", False),
    ("transit_board", "Совет транзита", "Transit Board", 40, 0, "has_completed_focus = OP_LAT_riga_transit", False),
    ("kurzeme_inspection", "Инспекция Курземе", "Kurzeme Inspection", 40, 2, "has_completed_focus = OP_LAT_kurzeme_garrisons", False),
    ("riflemen_visit", "Визит стрелков", "Riflemen Visit", 30, 3, "has_completed_focus = OP_LAT_latvian_riflemen_tradition", False),
    ("baltic_envoy_lat", "Балтийский посланник", "Baltic Envoy", 40, 0, "has_completed_focus = OP_LAT_lithuanian_cooperation_lat", False),
]))
print("LAT extra characters:", G.write_extra_characters("LAT", [
    ("fridis_ozols", "advisor", None, "male", "Фридис Озолс", "Frīdis Ozols",
     "Аграрий, специалист по транзиту.", "An agrarian, a transit specialist."),
])[0])

# ================= ESTONIA (42)
G.NAME_OVERRIDES.update({
    "pats_government": ("Правительство Пятса", "The Päts Government"),
    "national_estonia": ("Национальная Эстония", "National Estonia"),
    "democratic_estonia": ("Демократическая Эстония", "Democratic Estonia"),
    "estonia_endures": ("Эстония выстоит", "Estonia Endures"),
})
est_branches = [
    open_chain([("tallinn_government", "politics"), ("pats_government", "politics"), ("estonian_statehood", "politics"),
                ("gulf_defense", "military"), ("army_estonian", "military"), ("state_program", "politics")]),
    chain(0, ["pats_regime", "national_unity_est", "quiet_order_est", "farmers_movement_est",
              "authoritarian_course_est", "national_estonia_prep", "national_estonia"],
          prereq=["state_program"], mutex=["democratic_front_est", "workers_movement_est"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_est_national_path"), ("stab", 0.03)]),
    chain(1, ["democratic_front_est", "social_democrats_est", "parliamentary_estonia", "democratic_estonia_prep",
              "democratic_estonia_prep2", "democratic_estonia"],
          icon="reform", prereq=["state_program"], mutex=["pats_regime", "workers_movement_est"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_est_democratic_path")]),
    chain(3, ["workers_movement_est", "left_front_est", "left_government_est_prep", "left_estonia_prep", "red_estonia"],
          icon="unrest", prereq=["state_program"], mutex=["pats_regime", "democratic_front_est"],
          final_rew=[("flag", "postern_est_left_path"), ("war", 0.04)]),
    chain(4, ["oil_shale_est", "timber_est", "port_tallinn", "war_economy_est"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_est", "island_defense_est", "border_defense_est", "reserves_est", "defense_plan_est"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["tallinn_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["latvian_cooperation_est", "baltic_cooperation_est"], icon="diplomacy", cost=10, prereq=["tallinn_diplomacy"], y0=2,
          final_rew=[("flag", "postern_est_latvian_path"), ("tags_event", [("LAT", "postern_latvia.51")])]),
    chain(7, ["finnish_cooperation_est", "gulf_pact_est"], icon="diplomacy", cost=10, prereq=["tallinn_diplomacy"], y0=2,
          final_rew=[("flag", "postern_est_finnish_path"), ("tags_event", [("FIN", "postern_finland.52")])]),
    chain(8, ["russian_watch_est", "eastern_border_est"], icon="diplomacy", cost=10, prereq=["tallinn_diplomacy"], y0=2,
          final_rew=[("flag", "postern_est_eastern_watch_path")]),
    chain(10, ["estonian_defense_plan", "estonia_endures"], icon="military", cost=12, prereq=["pats_regime"],
          final_rew=[("flag", "postern_est_final_path"), ("war", 0.04)]),
]
print("EST focuses:", G.write_tree("EST", est_branches, target=42)[0])
est_events = [
    intro("Эстония 1936 года", "Estonia in 1936",
          "Эстония Пятса: земельная реформа, островные проливы и вечный восточный сосед.",
          "Päts' Estonia: land reform, island straits and the eternal eastern neighbour.",
          ("Следить за Таллином", "Watch Tallinn", [("pp", 25)]), ("Следить за островами", "Watch the islands", [("stab", 0.02)])),
]
est_events += G.pulse_list("EST", [
    ("Таллин и залив", "Tallinn and the Gulf"), ("острова Сааремаа", "Saaremaa island"),
    ("эстонские крестьяне", "Estonian peasants"), ("нефтяной сланец", "oil shale"), ("пограничная гвардия", "the border guard"),
], start_n=2)
est_events += [
    reaction(50, "Хельсинки предлагает сотрудничество", "Helsinki Proposes Cooperation",
             "Финляндия ищет сотрудничества в Финском заливе. Таллин приветствует.",
             "Finland seeks cooperation in the Gulf of Finland. Tallinn welcomes it."),
    reaction(51, "Рига предлагает сотрудничество", "Riga Proposes Cooperation",
             "Латвия ищет балтийского сотрудничества. Таллин заинтересован.",
             "Latvia seeks Baltic cooperation. Tallinn is interested."),
]
print("EST events:", G.write_events("EST", est_events))
# FINLAND reaction 52/53 referenced from EST/SWE chains: defined via extra file below in S11 finalize? FIN file already written in S8 without 52/53.
print("EST decisions:", G.write_decisions("EST", [
    ("tallinn_salon", "Таллинский салон", "Tallinn Salon", 30, 1, "has_completed_focus = OP_EST_tallinn_government", False),
    ("island_inspection", "Инспекция островов", "Island Inspection", 40, 2, "has_completed_focus = OP_EST_island_defense_est", False),
    ("shale_board", "Комитет сланца", "Shale Board", 40, 0, "has_completed_focus = OP_EST_oil_shale_est", False),
    ("gulf_envoy_est", "Посланник в залив", "Envoy to the Gulf", 40, 0, "has_completed_focus = OP_EST_finnish_cooperation_est", False),
    ("farmers_delegation_est", "Крестьянская делегация", "Farmers' Delegation", 30, 3, "has_completed_focus = OP_EST_farmers_movement_est", False),
]))
print("EST extra characters:", G.write_extra_characters("EST", [
    ("anud_pajula", "advisor", None, "female", "Ануд Паюла", "Anud Pajula",
     "Педагог и публицист.", "An educator and publicist."),
])[0])

# ================= SWEDEN (32)
G.NAME_OVERRIDES.update({
    "neutral_sweden": ("Нейтральная Швеция", "Neutral Sweden"),
    "armed_sweden": ("Вооружённая Швеция", "Armed Sweden"),
    "sweden_endures": ("Швеция выстоит", "Sweden Endures"),
})
swe_branches = [
    open_chain([("neutral_sweden", "politics"), ("stockholm_government", "politics"), ("ore_exports", "economy"),
                ("coast_defense_swe", "military"), ("state_program", "politics")]),
    chain(0, ["armed_neutrality", "defense_rearmament_swe", "gotland_fortress", "air_defense_swe",
              "armed_sweden_prep", "armed_sweden"],
          prereq=["state_program"], mutex=["social_democratic_course"],
          final_rew=[("flag", "postern_swe_armed_path"), ("war", 0.04)]),
    chain(1, ["social_democratic_course", "welfare_program_swe", "workers_agreement_swe", "democratic_sweden_prep",
              "folk_home_program", "democratic_sweden"],
          icon="reform", prereq=["state_program"], mutex=["armed_neutrality"],
          final_rew=[("flag", "postern_swe_social_path"), ("stab", 0.04)]),
    chain(4, ["iron_ore_trade", "engineering_industry_swe", "shipbuilding_swe", "war_economy_swe"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_swe", "northern_defense_swe", "gotland_garrison", "air_force_swe"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["stockholm_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["finnish_cooperation_swe", "aland_cooperation"], icon="diplomacy", cost=10, prereq=["stockholm_diplomacy"], y0=2,
          final_rew=[("flag", "postern_swe_finnish_path"), ("tags_event", [("FIN", "postern_finland.53")])]),
    chain(7, ["norwegian_cooperation_swe", "narvik_watch_swe"], icon="diplomacy", cost=10, prereq=["stockholm_diplomacy"], y0=2,
          final_rew=[("flag", "postern_swe_norwegian_path"), ("tags_event", [("NOR", "postern_norway.50")])]),
    chain(8, ["swedish_defense_plan", "sweden_endures"], icon="military", cost=12, prereq=["armed_neutrality"],
          final_rew=[("flag", "postern_swe_final_path"), ("war", 0.04)]),
]
print("SWE focuses:", G.write_tree("SWE", swe_branches, target=32)[0])
swe_events = [
    intro("Швеция 1936 года", "Sweden in 1936",
          "Вооружённая нейтральная Швеция продаёт руду обоим лагерям и укрепляет Готланд.",
          "Armed-neutral Sweden sells ore to both camps and fortifies Gotland.",
          ("Следить за рудой", "Watch the ore", [("pp", 25)]), ("Следить за Готландом", "Watch Gotland", [("stab", 0.02)])),
]
swe_events += G.pulse_list("SWE", [
    ("железная руда", "iron ore"), ("Готланд", "Gotland"),
    ("шведская промышленность", "Swedish industry"), ("нейтралитет", "neutrality"),
], start_n=2)
swe_events += [
    reaction(50, "Хельсинки и Аландские острова", "Helsinki and the Åland Islands",
             "Финляндия ищет сотрудничества по Аландам. Стокгольм приветствует осторожно.",
             "Finland seeks cooperation over Åland. Stockholm welcomes it cautiously."),
    reaction(51, "Осло ищет сотрудничества", "Oslo Seeks Cooperation",
             "Норвегия предлагает сотрудничество по руде и Нарвику. Стокгольм заинтересован.",
             "Norway proposes cooperation on ore and Narvik. Stockholm is interested."),
    special(52, "Руда и война", "Ore and War",
            "Вопрос поставок железной руды становится предметом большой политики: Берлин и Лондон спорят за шведскую руду.",
            "Iron ore supplies become great-power politics: Berlin and London compete for Swedish ore.",
            [("Продавать всем", "Sell to everyone", [("pp", 40)]), ("Ограничить поставки", "Restrict supplies", [("stab", 0.03)])]),
]
print("SWE events:", G.write_events("SWE", swe_events))
print("SWE decisions:", G.write_decisions("SWE", [
    ("stockholm_salon", "Стокгольмский салон", "Stockholm Salon", 30, 1, "has_completed_focus = OP_SWE_stockholm_government", False),
    ("ore_contracts_swe", "Рудные контракты", "Ore Contracts", 40, 0, "has_completed_focus = OP_SWE_ore_exports", False),
    ("gotland_tour", "Объезд Готланда", "Gotland Tour", 40, 2, "has_completed_focus = OP_SWE_gotland_fortress", False),
    ("narvik_envoy_swe", "Посланник в Нарвик", "Envoy to Narvik", 40, 0, "has_completed_focus = OP_SWE_norwegian_cooperation_swe", False),
]))
print("SWE extra characters:", G.write_extra_characters("SWE", [
    ("dag_hammarskjold_jr", "advisor", None, "male", "Даг Хаммаршельд-мл.", "Dag Hammarskjöld Jr.",
     "Чиновник и экономист.", "An official and economist."),
])[0])

# ================= NORWAY (28)
G.NAME_OVERRIDES.update({
    "neutral_norway": ("Нейтральная Норвегия", "Neutral Norway"),
    "norway_endures": ("Норвегия выстоит", "Norway Endures"),
})
nor_branches = [
    open_chain([("neutral_norway", "politics"), ("oslo_government", "politics"), ("fjord_defense", "military"),
                ("narvik_route", "economy"), ("state_program", "politics")]),
    chain(0, ["labour_government_nor", "social_reforms_nor", "neutral_defense_nor", "coastal_defense_nor",
              "labour_norway_prep", "labour_norway"],
          icon="reform", prereq=["state_program"], mutex=["conservative_course_nor"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_nor_labour_path")]),
    chain(1, ["conservative_course_nor", "farmers_party_nor", "conservative_government_nor", "conservative_norway"],
          prereq=["state_program"], mutex=["labour_government_nor"],
          final_rew=[("flag", "postern_nor_conservative_path"), ("stab", 0.03)]),
    chain(4, ["merchant_shipping_nor", "fish_exports_nor", "war_economy_nor"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_nor", "fjord_garrisons", "northern_defense_nor"], icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["oslo_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["swedish_cooperation_nor", "ore_route_agreement"], icon="diplomacy", cost=10, prereq=["oslo_diplomacy"], y0=2,
          final_rew=[("flag", "postern_nor_swedish_path"), ("tags_event", [("SWE", "postern_sweden.51")])]),
    chain(7, ["british_friendship_nor", "narvik_guarantee"], icon="diplomacy", cost=10, prereq=["oslo_diplomacy"], y0=2,
          final_rew=[("flag", "postern_nor_british_path"), ("stab", 0.02)]),
    chain(8, ["norwegian_defense_plan", "norway_endures"], icon="military", cost=12, prereq=["labour_government_nor"],
          final_rew=[("flag", "postern_nor_final_path"), ("war", 0.04)]),
]
print("NOR focuses:", G.write_tree("NOR", nor_branches, target=28)[0])
nor_events = [
    intro("Норвегия 1936 года", "Norway in 1936",
          "Нейтральная Норвегия стережёт Нарвик и фьорды. Руда, рыба и торговый флот — её богатство и уязвимость.",
          "Neutral Norway guards Narvik and the fjords. Ore, fish and the merchant fleet are its wealth and vulnerability.",
          ("Следить за Осло", "Watch Oslo", [("pp", 25)]), ("Следить за Нарвиком", "Watch Narvik", [("stab", 0.02)])),
]
nor_events += G.pulse_list("NOR", [
    ("Нарвик", "Narvik"), ("фьорды", "the fjords"), ("торговый флот", "the merchant fleet"),
], start_n=2)
nor_events += [
    reaction(50, "Стокгольм предлагает сотрудничество", "Stockholm Proposes Cooperation",
             "Швеция предлагает сотрудничество по руде и Нарвику. Осло заинтересован.",
             "Sweden proposes cooperation on ore and Narvik. Oslo is interested."),
    special(51, "Вопрос Нарвика", "The Narvik Question",
            "Нарвик и рудный маршрут привлекают внимание великих держав. Норвегия укрепляет север.",
            "Narvik and the ore route attract great-power attention. Norway strengthens the north.",
            [("Укрепить север", "Strengthen the north", [("war", 0.03)]), ("Нейтральная дипломатия", "Neutral diplomacy", [("pp", 25)])]),
]
print("NOR events:", G.write_events("NOR", nor_events))
print("NOR decisions:", G.write_decisions("NOR", [
    ("oslo_salon", "Салон в Осло", "Oslo Salon", 30, 1, "has_completed_focus = OP_NOR_oslo_government", False),
    ("narvik_inspection", "Инспекция Нарвика", "Narvik Inspection", 40, 2, "has_completed_focus = OP_NOR_narvik_route", False),
    ("fjord_tour", "Объезд фьордов", "Fjord Tour", 40, 2, "has_completed_focus = OP_NOR_fjord_defense", False),
    ("ore_envoy_nor", "Рудный посланник", "Ore Envoy", 40, 0, "has_completed_focus = OP_NOR_swedish_cooperation_nor", False),
]))

# ================= DENMARK (28)
G.NAME_OVERRIDES.update({
    "straits_denmark": ("Проливы Дании", "The Straits of Denmark"),
    "social_denmark": ("Социальная Дания", "Social Denmark"),
    "conservative_denmark": ("Консервативная Дания", "Conservative Denmark"),
    "denmark_endures": ("Дания выстоит", "Denmark Endures"),
    "schleswig_watch": ("Взгляд на Шлезвиг", "Eyes on Schleswig"),
})
den_branches = [
    open_chain([("straits_denmark", "politics"), ("copenhagen_government", "politics"), ("schleswig_watch", "diplomacy"),
                ("jutland_defense", "military"), ("state_program", "politics")]),
    chain(0, ["social_government_den", "welfare_denmark", "neutral_defense_den", "straits_fortifications_den",
              "social_denmark_prep", "social_denmark"],
          icon="reform", prereq=["state_program"], mutex=["conservative_course_den"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_den_social_path")]),
    chain(1, ["conservative_course_den", "farmers_bloc_den", "conservative_unity_den", "conservative_denmark"],
          prereq=["state_program"], mutex=["social_government_den"],
          final_rew=[("flag", "postern_den_conservative_path"), ("stab", 0.03)]),
    chain(4, ["agriculture_exports_den", "shipping_denmark", "war_economy_den"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_den", "jutland_garrisons", "air_defense_den"], icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["copenhagen_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["schleswig_negotiation", "border_watch_den"], icon="diplomacy", cost=10, prereq=["copenhagen_diplomacy"], y0=2,
          final_rew=[("flag", "postern_den_schleswig_path"), ("stab", 0.02), ("event", "postern_denmark.51")]),
    chain(7, ["british_friendship_den", "straits_understanding"], icon="diplomacy", cost=10, prereq=["copenhagen_diplomacy"], y0=2,
          final_rew=[("flag", "postern_den_british_path"), ("pp", 30)]),
    chain(8, ["danish_defense_plan", "denmark_endures"], icon="military", cost=12, prereq=["social_government_den"],
          final_rew=[("flag", "postern_den_final_path"), ("war", 0.04)]),
]
print("DEN focuses:", G.write_tree("DEN", den_branches, target=28)[0])
den_events = [
    intro("Дания 1936 года", "Denmark in 1936",
          "Дания на Проливах, отражённая в Шлезвиге. Северный Шлезвиг недавно вернулся, южный — германский.",
          "Denmark astride the Straits, mirrored in Schleswig. Northern Schleswig recently returned; the south is German.",
          ("Следить за Копенгагеном", "Watch Copenhagen", [("pp", 25)]), ("Следить за Шлезвигом", "Watch Schleswig", [("stab", 0.02)])),
]
den_events += G.pulse_list("DEN", [
    ("Ютландия", "Jutland"), ("проливы", "the straits"), ("сельское хозяйство", "agriculture"),
], start_n=2)
den_events += [
    reaction(50, "Берлин претендует на Шлезвиг", "Berlin Claims Schleswig",
             "Германия претендует на Северный Шлезвиг. Копенгаген отвечает твёрдостью.",
             "Germany claims Northern Schleswig. Copenhagen answers firmly."),
    special(51, "Шлезвигская напряжённость", "Schleswig Tension",
            "Граница по Шлезвигу вновь в центре внимания. Обе стороны укрепляют позиции.",
            "The Schleswig border is again in focus. Both sides strengthen positions.",
            [("Укрепить границу", "Fortify the border", [("war", 0.03)]), ("Переговоры", "Negotiate", [("pp", 25)])]),
]
print("DEN events:", G.write_events("DEN", den_events))
print("DEN decisions:", G.write_decisions("DEN", [
    ("copenhagen_salon", "Копенгагенский салон", "Copenhagen Salon", 30, 1, "has_completed_focus = OP_DEN_copenhagen_government", False),
    ("schleswig_visit", "Визит в Шлезвиг", "Visit to Schleswig", 40, 2, "has_completed_focus = OP_DEN_schleswig_watch", False),
    ("jutland_tour", "Объезд Ютландии", "Jutland Tour", 40, 2, "has_completed_focus = OP_DEN_jutland_defense", False),
    ("straits_board", "Комитет проливов", "Straits Committee", 40, 0, "has_completed_focus = OP_DEN_straits_denmark", False),
]))
print("DEN extra characters:", G.write_extra_characters("DEN", [
    ("thorvald_stauning_jr", "advisor", None, "male", "Торвальд Стаунинг-мл.", "Thorvald Stauning Jr.",
     "Социал-демократ, организатор.", "A Social Democrat, an organiser."),
])[0])
