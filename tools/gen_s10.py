#!/usr/bin/env python3
"""S10: Spain (56), Netherlands (32), Belgium (32), Switzerland (30),
Portugal (28), Ireland (26), Albania (26), Danzig (24)."""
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


# ================= SPAIN (56, pad +1)
G.NAME_OVERRIDES.update({
    "fragile_republic": ("Хрупкая республика", "The Fragile Republic"),
    "republic_triumphs": ("Республика торжествует", "The Republic Triumphs"),
    "nationalist_spain": ("Националистическая Испания", "Nationalist Spain"),
    "restored_monarchy": ("Восстановленная монархия", "The Restored Monarchy"),
    "spain_endures": ("Испания выстоит", "Spain Endures"),
})
spa_branches = [
    open_chain([("fragile_republic", "politics"), ("azana_government", "politics"), ("army_loyalty_spa", "military"),
                ("church_question_spa", "unrest"), ("catalonia_question", "politics"), ("state_program", "politics")]),
    chain(0, ["republican_defense", "popular_front_spain", "workers_militias", "anti_fascist_stance_spa",
              "foreign_support_seek_spa", "republican_army_buildup", "catalan_cooperation", "basque_cooperation",
              "republic_saves_spain_prep", "republic_triumphs"],
          icon="reform", prereq=["state_program"], mutex=["military_conspiracy", "monarchist_plot"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_spa_republic_path"), ("stab", 0.03)]),
    chain(1, ["military_conspiracy", "generals_pact", "uprising_preparation", "african_army_crossing",
              "nationalist_junta", "falangist_militias", "anti_republican_drive", "nationalist_offensive",
              "burgos_government_prep", "nationalist_spain"],
          icon="unrest", prereq=["state_program"], mutex=["republican_defense", "monarchist_plot"],
          first_rew=[("pp", 50), ("event", "postern_spain.52")],
          final_rew=[("politics", "fascism", "no"), ("flag", "postern_spa_nationalist_path"), ("war", 0.05)]),
    chain(3, ["monarchist_plot", "carlist_legitimists", "restoration_negotiation", "alfonsine_restoration",
              "monarchy_restored_prep", "restored_monarchy_prep", "restored_monarchy"],
          prereq=["state_program"], mutex=["republican_defense", "military_conspiracy"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_spa_monarchist_path")]),
    chain(4, ["agrarian_reform_spa", "industrial_catalonia", "mining_asturias", "gold_reserves_spa",
              "war_economy_spa", "economic_mobilization_spa"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_spa", "militia_organization", "carabineros_expansion", "air_force_spa",
              "african_garrisons_spa", "mobilization_spa"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["madrid_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["french_support_seek", "pyrenees_cooperation"], icon="diplomacy", cost=10, prereq=["madrid_diplomacy"], y0=2,
          final_rew=[("flag", "postern_spa_french_path"), ("pp", 30)]),
    chain(7, ["intervention_watch_spa", "foreign_legions_response"], icon="diplomacy", cost=10, prereq=["madrid_diplomacy"], y0=2,
          final_rew=[("flag", "postern_spa_intervention_watch_path"), ("stab", 0.02)]),
    chain(8, ["portuguese_border_watch", "iberian_rapprochement"], icon="diplomacy", cost=10, prereq=["madrid_diplomacy"], y0=2,
          final_rew=[("flag", "postern_spa_portuguese_path"), ("tags_event", [("POR", "postern_portugal.51")])]),
    chain(9, ["civil_war_showdown_prep", "spain_decided", "spain_endures"], icon="unrest", cost=12, prereq=["republic_triumphs"],
          final_rew=[("flag", "postern_spa_final_path"), ("event", "postern_spain.50"), ("war", 0.05)]),
]
print("SPA focuses:", G.write_tree("SPA", spa_branches, target=56)[0])
spa_events = [
    intro("Испания 1936 года: республика на краю", "Spain 1936: A Republic on the Edge",
          "Хрупкая республика в одном выборах от гражданской войны. Армия, церковь и регионы тянут страну в разные стороны.",
          "A fragile republic one election from civil war. Army, Church and regions pull the country apart.",
          ("Следить за Мадридом", "Watch Madrid", [("pp", 25)]), ("Следить за армией", "Watch the army", [("stab", 0.02)])),
]
spa_events += G.pulse_list("SPA", [
    ("Каталония", "Catalonia"), ("Страна Басков", "the Basque Country"), ("Астурия и шахтёры", "Asturias and the miners"),
    ("церковь и республика", "Church and Republic"), ("армия Африки", "the African army"), ("земельная реформа", "land reform"),
], start_n=2)
spa_events += [
    special(50, "Испания решена", "Spain Decided",
            "Испанский вопрос разрешается силой или компромиссом. Страна выходит из кризиса другой.",
            "The Spanish question resolves by force or compromise. The country emerges from crisis changed.",
            [("Новая Испания", "A new Spain", [("stab", 0.03), ("war", 0.03)])]),
    reaction(51, "Лиссабон смотрит на границу", "Lisbon Watches the Border",
             "Португалия обеспокоена испанской границей и предлагает сближение.",
             "Portugal is concerned about the Spanish border and proposes rapprochement."),
    special(52, "Признаки гражданской войны", "Signs of Civil War",
            "Генералы совещаются, офицеры переезжают гарнизоны. Республика чувствует запах мятежа.",
            "Generals confer; officers move between garrisons. The Republic smells mutiny.",
            [("Усилить верные части", "Strengthen loyal units", [("war", 0.04)]), ("Арестовать заговорщиков", "Arrest the plotters", [("stab", 0.03)])]),
]
print("SPA events:", G.write_events("SPA", spa_events))
print("SPA decisions:", G.write_decisions("SPA", [
    ("madrid_cortes", "Сессия кортесов", "Cortes Session", 40, 1, "has_completed_focus = OP_SPA_azana_government", False),
    ("militia_muster", "Сбор ополчения", "Militia Muster", 40, 2, "has_completed_focus = OP_SPA_workers_militias", False),
    ("generals_watch", "Наблюдение за генералами", "Watch on the Generals", 40, 2, "has_completed_focus = OP_SPA_military_conspiracy", False),
    ("catalan_visit", "Визит в Барселону", "Visit to Barcelona", 40, 1, "has_completed_focus = OP_SPA_catalan_cooperation", False),
    ("gold_of_moscow_watch", "Вопрос о золоте", "The Gold Question", 50, 0, "has_completed_focus = OP_SPA_gold_reserves_spa", False),
    ("church_negotiation", "Переговоры с церковью", "Church Negotiations", 40, 3, "has_completed_focus = OP_SPA_church_question_spa", False),
    ("africa_inspection_spa", "Инспекция Африки", "African Inspection", 40, 2, "has_completed_focus = OP_SPA_african_garrisons_spa", False),
]))

# ================= NETHERLANDS (32, pad +2)
G.NAME_OVERRIDES.update({
    "neutral_netherlands": ("Нейтральные Нидерланды", "The Neutral Netherlands"),
    "waterline_defense": ("Водная линия", "The Waterline"),
    "fortress_holland": ("Крепость Голландия", "Fortress Holland"),
    "holland_endures": ("Голландия выстоит", "Holland Endures"),
})
hol_branches = [
    open_chain([("neutral_netherlands", "politics"), ("the_hague_government", "politics"), ("waterline_defense", "military"),
                ("colonial_indies", "diplomacy"), ("state_program", "politics")]),
    chain(0, ["armed_neutrality_hol", "fortress_holland", "waterline_mobilization", "colonial_defense_hol",
              "fortress_holland_prep", "fortress_holland_path"],
          icon="military", prereq=["state_program"], mutex=["social_democratic_hol"],
          final_rew=[("flag", "postern_hol_fortress_path"), ("event", "postern_netherlands.51"), ("stab", 0.03)]),
    chain(1, ["social_democratic_hol", "workers_front_hol", "welfare_hol", "democratic_hol_prep", "democratic_holland"],
          icon="reform", prereq=["state_program"], mutex=["armed_neutrality_hol"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_hol_social_path")]),
    chain(4, ["rotterdam_trade", "colonial_resources_hol", "war_economy_hol"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_hol", "waterline_garrisons", "air_defense_hol", "indies_garrison"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["the_hague_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["german_watch_hol", "border_defense_hol"], icon="diplomacy", cost=10, prereq=["the_hague_diplomacy"], y0=2,
          final_rew=[("flag", "postern_hol_german_watch_path"), ("stab", 0.02)]),
    chain(7, ["british_understanding_hol", "indies_cooperation"], icon="diplomacy", cost=10, prereq=["the_hague_diplomacy"], y0=2,
          final_rew=[("flag", "postern_hol_british_path"), ("pp", 30)]),
    chain(8, ["dutch_defense_plan", "holland_endures"], icon="military", cost=12, prereq=["armed_neutrality_hol"],
          final_rew=[("flag", "postern_hol_final_path"), ("war", 0.04)]),
]
print("HOL focuses:", G.write_tree("HOL", hol_branches, target=32)[0])
hol_events = [
    intro("Нидерланды 1936 года", "The Netherlands in 1936",
          "Нейтральные Нидерланды водяных линий и Индии. Море, дамбы и колонии — щит и уязвимость.",
          "The neutral Netherlands of waterlines and the Indies. Sea, dikes and colonies — shield and vulnerability.",
          ("Следить за Гаагой", "Watch The Hague", [("pp", 25)]), ("Следить за Индиями", "Watch the Indies", [("stab", 0.02)])),
]
hol_events += G.pulse_list("HOL", [
    ("водная линия", "the waterline"), ("Роттердам", "Rotterdam"), ("Ост-Индия", "the East Indies"),
    ("дамбы и море", "dikes and the sea"), ("нейтралитет", "neutrality"),
], start_n=2)
hol_events += [
    reaction(50, "Брюссель ищет сотрудничества", "Brussels Seeks Cooperation",
             "Бельгия предлагает сотрудничество по Шельде. Гаага заинтересована.",
             "Belgium proposes cooperation on the Scheldt. The Hague is interested."),
    special(51, "Тревога водной линии", "Waterline Alarm",
            "Инженеры водной линии требуют готовности: шлюзы и дамбы — оружие страны.",
            "Waterline engineers demand readiness: sluices and dikes are the country's weapon.",
            [("Готовить шлюзы", "Prepare the sluices", [("war", 0.03), ("stab", 0.02)])]),
]
print("HOL events:", G.write_events("HOL", hol_events))
print("HOL decisions:", G.write_decisions("HOL", [
    ("hague_parliament", "Парламент Гааги", "Hague Parliament", 30, 1, "has_completed_focus = OP_HOL_the_hague_government", False),
    ("waterline_inspection", "Инспекция водной линии", "Waterline Inspection", 40, 2, "has_completed_focus = OP_HOL_waterline_defense", False),
    ("indies_review", "Смотр Индий", "Indies Review", 40, 0, "has_completed_focus = OP_HOL_colonial_indies", False),
    ("rotterdam_board", "Совет Роттердама", "Rotterdam Board", 30, 0, "has_completed_focus = OP_HOL_rotterdam_trade", False),
    ("scheldt_envoy", "Посланник к Шельде", "Envoy to the Scheldt", 40, 0, "has_completed_focus = OP_HOL_british_understanding_hol", False),
]))

# ================= BELGIUM (32)
G.NAME_OVERRIDES.update({
    "belgian_state": ("Бельгийское государство", "The Belgian State"),
    "eupen_question": ("Эйпенский вопрос", "The Eupen Question"),
    "rexist_belgium": ("Рексистская Бельгия", "Rexist Belgium"),
    "belgium_endures": ("Бельгия выстоит", "Belgium Endures"),
})
bel_branches = [
    open_chain([("belgian_state", "politics"), ("brussels_government", "politics"), ("eupen_question", "diplomacy"),
                ("antwerp_fortress", "military"), ("state_program", "politics")]),
    chain(0, ["armed_neutrality_bel", "fortress_line_bel", "antwerp_defense_bel", "neutrality_patrols_bel",
              "belgian_fortress_prep", "fortress_belgium"],
          icon="military", prereq=["state_program"], mutex=["rexist_movement", "socialist_unity_bel"],
          final_rew=[("flag", "postern_bel_neutrality_path"), ("stab", 0.03)]),
    chain(1, ["rexist_movement", "rexist_shadow", "rexist_government_prep", "rexist_belgium"],
          icon="unrest", prereq=["state_program"], mutex=["armed_neutrality_bel", "socialist_unity_bel"],
          final_rew=[("politics", "fascism", "no"), ("flag", "postern_bel_rexist_path")]),
    chain(3, ["socialist_unity_bel", "workers_front_bel", "socialist_belgium_prep", "socialist_belgium"],
          icon="reform", prereq=["state_program"], mutex=["armed_neutrality_bel", "rexist_movement"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_bel_socialist_path")]),
    chain(4, ["antwerp_trade", "coal_wallonia", "war_economy_bel"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_bel", "border_fortifications_bel", "air_defense_bel"], icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["brussels_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["french_cooperation_bel", "meuse_defense"], icon="diplomacy", cost=10, prereq=["brussels_diplomacy"], y0=2,
          final_rew=[("flag", "postern_bel_french_path"), ("stab", 0.02)]),
    chain(7, ["dutch_cooperation_bel", "scheldt_agreement"], icon="diplomacy", cost=10, prereq=["brussels_diplomacy"], y0=2,
          final_rew=[("flag", "postern_bel_dutch_path"), ("tags_event", [("HOL", "postern_netherlands.50")])]),
    chain(8, ["belgian_defense_plan", "belgium_endures"], icon="military", cost=12, prereq=["armed_neutrality_bel"],
          final_rew=[("flag", "postern_bel_final_path"), ("event", "postern_belgium.52"), ("war", 0.04)]),
]
print("BEL focuses:", G.write_tree("BEL", bel_branches, target=32)[0])
bel_events = [
    intro("Бельгия 1936 года", "Belgium in 1936",
          "Бельгия выбирает между гарантиями и одиночеством. Эйпен, Маас и Антверпен — её вечные вопросы.",
          "Belgium chooses between guarantees and solitude. Eupen, the Meuse and Antwerp are its eternal questions.",
          ("Следить за Брюсселем", "Watch Brussels", [("pp", 25)]), ("Следить за Маасом", "Watch the Meuse", [("stab", 0.02)])),
]
bel_events += G.pulse_list("BEL", [
    ("Эйпен и Мальмеди", "Eupen and Malmedy"), ("Антверпен", "Antwerp"),
    ("валлонская промышленность", "Walloon industry"), ("фламандский вопрос", "the Flemish question"),
], start_n=2)
bel_events += [
    reaction(50, "Берлин претендует на Эйпен", "Berlin Claims Eupen",
             "Германия претендует на Эйпен-Мальмеди. Брюссель отвечает твёрдостью.",
             "Germany claims Eupen-Malmedy. Brussels answers firmly."),
    reaction(51, "Париж предлагает союз", "Paris Proposes Alliance",
             "Франция предлагает военное сотрудничество. Брюссель колеблется между Парижем и нейтралитетом.",
             "France proposes military cooperation. Brussels hesitates between Paris and neutrality."),
    special(52, "Бельгия выстоит", "Belgium Endures",
            "Бельгийская оборона готова к худшему: крепости Мааса и гарнизоны Антверпена ждут.",
            "Belgian defences are ready for the worst: Meuse fortresses and Antwerp garrisons stand by.",
            [("Держать оборону", "Hold the defence", [("war", 0.04), ("stab", 0.03)])]),
]
print("BEL events:", G.write_events("BEL", bel_events))
print("BEL decisions:", G.write_decisions("BEL", [
    ("brussels_parliament", "Брюссельский парламент", "Brussels Parliament", 30, 1, "has_completed_focus = OP_BEL_brussels_government", False),
    ("meuse_inspection", "Инспекция Мааса", "Meuse Inspection", 40, 2, "has_completed_focus = OP_BEL_french_cooperation_bel", False),
    ("eupen_visit", "Визит в Эйпен", "Visit to Eupen", 30, 2, "has_completed_focus = OP_BEL_eupen_question", False),
    ("antwerp_board", "Совет Антверпена", "Antwerp Board", 30, 0, "has_completed_focus = OP_BEL_antwerp_trade", False),
    ("rexist_watch", "Наблюдение за рексистами", "Watch on the Rexists", 30, 2, "has_completed_focus = OP_BEL_rexist_movement", False),
]))

# ================= SWITZERLAND (30)
G.NAME_OVERRIDES.update({
    "swiss_confederation": ("Швейцарская Конфедерация", "The Swiss Confederation"),
    "alpine_redoubt_swi": ("Альпийский редут", "The Alpine Redoubt"),
    "frontist_switzerland": ("Швейцария фронта", "Frontist Switzerland"),
    "switzerland_endures": ("Швейцария выстоит", "Switzerland Endures"),
})
swi_branches = [
    open_chain([("swiss_confederation", "politics"), ("bern_government", "politics"), ("militia_system_swi", "military"),
                ("alpine_defense_open", "military"), ("state_program", "politics")]),
    chain(0, ["armed_neutrality_swi", "militia_mobilization", "alpine_redoubt_swi", "border_brigades_swi",
              "redoubt_prep", "redoubt_switzerland"],
          icon="military", prereq=["state_program"], mutex=["frontist_movement", "social_democratic_swi"],
          first_rew=[("pp", 50), ("event", "postern_switzerland.50")],
          final_rew=[("flag", "postern_swi_armed_path"), ("stab", 0.04)]),
    chain(1, ["frontist_movement", "national_front_swi", "frontist_switzerland"],
          icon="unrest", prereq=["state_program"], mutex=["armed_neutrality_swi", "social_democratic_swi"],
          final_rew=[("politics", "fascism", "no"), ("flag", "postern_swi_frontist_path")]),
    chain(3, ["social_democratic_swi", "workers_unity_swi", "democratic_switzerland"],
          icon="reform", prereq=["state_program"], mutex=["armed_neutrality_swi", "frontist_movement"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_swi_social_path")]),
    chain(4, ["transit_trade_swi", "precision_industry_swi", "war_economy_swi"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_swi", "gothard_fortifications", "air_defense_swi"], icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["bern_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["german_watch_swi", "border_defense_swi"], icon="diplomacy", cost=10, prereq=["bern_diplomacy"], y0=2,
          final_rew=[("flag", "postern_swi_german_watch_path"), ("stab", 0.02)]),
    chain(7, ["alpine_cooperation", "pass_defense_watch"], icon="diplomacy", cost=10, prereq=["bern_diplomacy"], y0=2,
          final_rew=[("flag", "postern_swi_alpine_path"), ("pp", 30)]),
    chain(8, ["swiss_defense_plan", "switzerland_endures"], icon="military", cost=12, prereq=["armed_neutrality_swi"],
          final_rew=[("flag", "postern_swi_final_path"), ("event", "postern_switzerland.51"), ("war", 0.03)]),
]
print("SWI focuses:", G.write_tree("SWI", swi_branches, target=30)[0])
swi_events = [
    intro("Швейцария 1936 года", "Switzerland in 1936",
          "Швейцария — дикобраз перевалов и ополчения. Берн держит нейтралитет между Германией, Францией и Италией.",
          "Switzerland is a porcupine of passes and militia. Bern holds neutrality between Germany, France and Italy.",
          ("Следить за Берном", "Watch Bern", [("pp", 25)]), ("Следить за перевалами", "Watch the passes", [("stab", 0.02)])),
]
swi_events += G.pulse_list("SWI", [
    ("перевалы", "the passes"), ("ополчение", "the militia"), ("транзитная торговля", "transit trade"),
], start_n=2)
swi_events += [
    special(50, "Альпийская тревога", "Alpine Alarm",
            "Ополчение поднимается в горы: нейтралитет будет вооружённым.",
            "The militia rises to the mountains: neutrality will be armed.",
            [("Мобилизовать ополчение", "Mobilise the militia", [("war", 0.03), ("stab", 0.03)])]),
    special(51, "Швейцария выстоит", "Switzerland Endures",
            "Редут готов. Перевалы заминированы, гарнизоны на позициях.",
            "The redoubt is ready. The passes are mined, garrisons in position.",
            [("Держать перевалы", "Hold the passes", [("war", 0.03)])]),
]
print("SWI events:", G.write_events("SWI", swi_events))
print("SWI decisions:", G.write_decisions("SWI", [
    ("bern_council", "Совет Берна", "Bern Council", 30, 1, "has_completed_focus = OP_SWI_bern_government", False),
    ("militia_muster_swi", "Сбор ополчения", "Militia Muster", 40, 2, "has_completed_focus = OP_SWI_militia_system_swi", False),
    ("gothard_inspection", "Инспекция Готарда", "Gothard Inspection", 40, 2, "has_completed_focus = OP_SWI_gothard_fortifications", False),
    ("transit_board_swi", "Совет транзита", "Transit Board", 30, 0, "has_completed_focus = OP_SWI_transit_trade_swi", False),
]))

# ================= PORTUGAL (28)
G.NAME_OVERRIDES.update({
    "salazar_regime": ("Режим Салазара", "The Salazar Regime"),
    "estado_novo_path": ("Путь Эстаду Нову", "The Estado Novo Path"),
    "democratic_portugal": ("Демократическая Португалия", "Democratic Portugal"),
    "portugal_endures": ("Португалия выстоит", "Portugal Endures"),
})
por_branches = [
    open_chain([("salazar_regime", "politics"), ("corporative_state_por", "politics"), ("lisbon_government", "politics"),
                ("army_portuguese", "military"), ("state_program", "politics")]),
    chain(0, ["estado_novo_course", "corporative_chamber_por", "national_union_party", "salazar_discipline",
              "estado_novo_prep", "estado_novo_path"],
          prereq=["state_program"], mutex=["democratic_opposition_por"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_por_novo_path"), ("stab", 0.04)]),
    chain(1, ["democratic_opposition_por", "republican_front_por", "anti_dictatorship_drive", "democratic_portugal_prep",
              "democratic_portugal"],
          icon="reform", prereq=["state_program"], mutex=["estado_novo_course"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_por_democratic_path")]),
    chain(4, ["colonial_trade_por", "war_economy_por"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_por", "colonial_garrisons_por", "air_defense_por"], icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["lisbon_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["spanish_border_por", "iberian_rapprochement_por"], icon="diplomacy", cost=10, prereq=["lisbon_diplomacy"], y0=2,
          first_rew=[("pp", 40), ("event", "postern_portugal.50")],
          final_rew=[("flag", "postern_por_iberian_path"), ("tags_event", [("SPA", "postern_spain.51")])]),
    chain(7, ["british_alliance_por", "azores_cooperation"], icon="diplomacy", cost=10, prereq=["lisbon_diplomacy"], y0=2,
          final_rew=[("flag", "postern_por_british_path"), ("stab", 0.02)]),
    chain(8, ["portuguese_defense_plan", "portugal_endures"], icon="military", cost=12, prereq=["estado_novo_course"],
          final_rew=[("flag", "postern_por_final_path"), ("war", 0.03)]),
]
print("POR focuses:", G.write_tree("POR", por_branches, target=28)[0])
por_events = [
    intro("Португалия 1936 года", "Portugal in 1936",
          "Корпоративная Португалия Салазара за атлантическим спокойствием наблюдает за испанским хаосом.",
          "Salazar's corporative Portugal watches Spanish chaos from Atlantic calm.",
          ("Следить за Лиссабоном", "Watch Lisbon", [("pp", 25)]), ("Следить за Мадридом", "Watch Madrid", [("stab", 0.02)])),
]
por_events += G.pulse_list("POR", [
    ("Салазар и бюджет", "Salazar and the budget"), ("колонии", "the colonies"),
    ("испанская граница", "the Spanish border"), ("Азорские острова", "the Azores"),
], start_n=2)
por_events += [
    special(50, "Взгляд на Испанию", "Eyes on Spain",
            "Лиссабон следит за испанской границей: война в Испании заставит Португалию выбирать сторону.",
            "Lisbon watches the Spanish border: war in Spain will force Portugal to choose a side.",
            [("Усилить границу", "Strengthen the border", [("war", 0.03)]), ("Строгий нейтралитет", "Strict neutrality", [("stab", 0.03)])]),
    reaction(51, "Мадрид ищет сближения", "Madrid Seeks Rapprochement",
             "Испания предлагает иберийское сближение. Лиссабон осторожен, но заинтересован.",
             "Spain proposes Iberian rapprochement. Lisbon is cautious but interested."),
]
print("POR events:", G.write_events("POR", por_events))
print("POR decisions:", G.write_decisions("POR", [
    ("lisbon_salon_por", "Лиссабонский салон", "Lisbon Salon", 30, 1, "has_completed_focus = OP_POR_lisbon_government", False),
    ("border_watch_por", "Граница с Испанией", "Spanish Border Watch", 40, 2, "has_completed_focus = OP_POR_spanish_border_por", False),
    ("colonial_review_por", "Смотр колоний", "Colonial Review", 40, 0, "has_completed_focus = OP_POR_colonial_trade_por", False),
    ("azores_mission", "Азорская миссия", "Azores Mission", 40, 0, "has_completed_focus = OP_POR_azores_cooperation", False),
]))

# ================= IRELAND (26)
G.NAME_OVERRIDES.update({
    "irish_state": ("Ирландское государство", "The Irish State"),
    "de_valera_path": ("Путь Де Валеры", "The De Valera Path"),
    "blueshirt_ireland": ("Ирландия синих рубашек", "Blueshirt Ireland"),
    "ireland_endures": ("Ирландия выстоит", "Ireland Endures"),
})
ire_branches = [
    open_chain([("irish_state", "politics"), ("dublin_government", "politics"), ("dominion_link_question", "diplomacy"),
                ("defenses_irish", "military"), ("state_program", "politics")]),
    chain(0, ["de_valera_course", "republican_government_ire", "constitutional_reforms_ire", "treaty_ports_recovery",
              "de_valera_prep", "de_valera_path"],
          prereq=["state_program"], mutex=["blueshirt_movement"],
          final_rew=[("flag", "postern_ire_republican_path"), ("event", "postern_ireland.51"), ("stab", 0.03)]),
    chain(1, ["blueshirt_movement", "national_corporatism_ire", "blueshirt_ireland"],
          icon="unrest", prereq=["state_program"], mutex=["de_valera_course"],
          final_rew=[("politics", "fascism", "no"), ("flag", "postern_ire_blueshirt_path")]),
    chain(4, ["peat_industry_ire", "war_economy_ire"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_ire", "coastal_defense_ire", "air_corps_ire"], icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["dublin_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["british_relations_ire", "treaty_ports_negotiation"], icon="diplomacy", cost=10, prereq=["dublin_diplomacy"], y0=2,
          first_rew=[("pp", 40), ("event", "postern_ireland.50")],
          final_rew=[("flag", "postern_ire_british_path"), ("pp", 30)]),
    chain(7, ["american_friendship_ire", "diaspora_cooperation"], icon="diplomacy", cost=10, prereq=["dublin_diplomacy"], y0=2,
          final_rew=[("flag", "postern_ire_american_path")]),
    chain(8, ["irish_defense_plan", "ireland_endures"], icon="military", cost=12, prereq=["de_valera_course"],
          final_rew=[("flag", "postern_ire_final_path"), ("war", 0.03)]),
]
print("IRE focuses:", G.write_tree("IRE", ire_branches, target=26)[0])
ire_events = [
    intro("Ирландия 1936 года", "Ireland in 1936",
          "Ирландия шаг за шагом сбрасывает связь с доминионом. Порты, конституция и нейтралитет — в центре политики.",
          "Ireland sheds the dominion link step by step. Ports, constitution and neutrality are at the centre of politics.",
          ("Следить за Дублином", "Watch Dublin", [("pp", 25)]), ("Следить за Лондоном", "Watch London", [("stab", 0.02)])),
]
ire_events += G.pulse_list("IRE", [
    ("договорные порты", "the treaty ports"), ("конституция", "the constitution"), ("нейтралитет", "neutrality"),
], start_n=2)
ire_events += [
    special(50, "Переговоры о портах", "The Ports Negotiations",
            "Дублин требует вернуть договорные порты. Лондон неохотно уступает — история пишется на наших глазах.",
            "Dublin demands the treaty ports back. London reluctantly yields — history is being written before our eyes.",
            [("Вернуть порты", "Recover the ports", [("stab", 0.04)]), ("Компромисс", "Compromise", [("pp", 25)])]),
    special(51, "Шаг к республике", "A Step to the Republic",
            "Ирландия продолжает конституционный путь от доминиона. Формы меняются, суть остаётся ирландской.",
            "Ireland continues its constitutional path from dominion status. Forms change; the essence remains Irish.",
            [("Продолжить путь", "Continue the path", [("stab", 0.03)])]),
]
print("IRE events:", G.write_events("IRE", ire_events))
print("IRE decisions:", G.write_decisions("IRE", [
    ("dublin_parliament", "Дублинский парламент", "Dublin Parliament", 30, 1, "has_completed_focus = OP_IRE_dublin_government", False),
    ("ports_negotiation_dec", "Переговоры о портах", "Ports Negotiation", 50, 0, "has_completed_focus = OP_IRE_treaty_ports_negotiation", True),
    ("coastal_watch_ire", "Береговая стража", "Coastal Watch", 30, 2, "has_completed_focus = OP_IRE_coastal_defense_ire", False),
    ("diaspora_appeal", "Обращение к диаспоре", "Appeal to the Diaspora", 30, 3, "has_completed_focus = OP_IRE_american_friendship_ire", False),
]))

# ================= ALBANIA (26)
G.NAME_OVERRIDES.update({
    "zog_kingdom": ("Королевство Зогу", "King Zog's Kingdom"),
    "royal_albania": ("Королевская Албания", "Royal Albania"),
    "satellite_albania": ("Албания-сателлит", "Satellite Albania"),
    "albania_endures": ("Албания выстоит", "Albania Endures"),
})
alb_branches = [
    open_chain([("zog_kingdom", "politics"), ("tirana_government", "politics"), ("army_albanian", "military"),
                ("mountain_defense_alb", "military"), ("state_program", "politics")]),
    chain(0, ["zog_regime", "royal_authority_alb", "gendarmerie_reform", "albania_unity_prep", "royal_albania"],
          prereq=["state_program"], mutex=["italian_influence_alb"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_alb_zog_path"), ("stab", 0.03)]),
    chain(1, ["italian_influence_alb", "rome_tirana_pact", "satellite_course_prep", "satellite_albania"],
          icon="diplomacy", prereq=["state_program"], mutex=["zog_regime"],
          final_rew=[("flag", "postern_alb_satellite_path"), ("event", "postern_albania.50"), ("pp", 30)]),
    chain(4, ["oil_concessions_alb", "war_economy_alb"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_alb", "mountain_garrisons_alb", "coastal_defense_alb"], icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["tirana_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["yugoslav_relations_alb", "northern_border_watch"], icon="diplomacy", cost=10, prereq=["tirana_diplomacy"], y0=2,
          final_rew=[("flag", "postern_alb_yugoslav_path")]),
    chain(7, ["greek_relations_alb", "southern_border_watch"], icon="diplomacy", cost=10, prereq=["tirana_diplomacy"], y0=2,
          final_rew=[("flag", "postern_alb_greek_path")]),
    chain(8, ["albanian_defense_plan", "albania_endures"], icon="military", cost=12, prereq=["zog_regime"],
          final_rew=[("flag", "postern_alb_final_path"), ("war", 0.03)]),
]
print("ALB focuses:", G.write_tree("ALB", alb_branches, target=26)[0])
alb_events = [
    intro("Албания 1936 года", "Albania in 1936",
          "Албания Зогу между Белградом, Афинами и Римом. Горы — крепость, соседи — соблазн.",
          "Zog's Albania between Belgrade, Athens and Rome. The mountains are a fortress; neighbours a temptation.",
          ("Следить за Тираной", "Watch Tirana", [("pp", 25)]), ("Следить за горами", "Watch the mountains", [("stab", 0.02)])),
]
alb_events += G.pulse_list("ALB", [
    ("горная Албания", "mountain Albania"), ("нефтяные концессии", "the oil concessions"),
    ("северная граница", "the northern border"), ("король Зогу", "King Zog"),
], start_n=2)
alb_events += [
    special(50, "Объятия Рима", "The Embrace of Rome",
            "Албания всё теснее сближается с Италией. Независимость становится формальностью или сохраняется в обмен на защиту.",
            "Albania draws ever closer to Italy. Independence becomes a formality — or is preserved in exchange for protection.",
            [("Принять покровительство", "Accept the patronage", [("pp", 30)]), ("Держать дистанцию", "Keep distance", [("stab", 0.03)])]),
]
print("ALB events:", G.write_events("ALB", alb_events))
print("ALB decisions:", G.write_decisions("ALB", [
    ("tirana_court", "Тирана и двор", "Tirana and the Court", 30, 1, "has_completed_focus = OP_ALB_tirana_government", False),
    ("gendarmerie_tour", "Объезд жандармерии", "Gendarmerie Tour", 30, 2, "has_completed_focus = OP_ALB_gendarmerie_reform", False),
    ("oil_negotiation_alb", "Нефтяные переговоры", "Oil Negotiations", 40, 0, "has_completed_focus = OP_ALB_oil_concessions_alb", False),
    ("rome_visit_alb", "Визит в Рим", "Visit to Rome", 40, 0, "has_completed_focus = OP_ALB_rome_tirana_pact", False),
]))

# ================= DANZIG (24)
G.NAME_OVERRIDES.update({
    "free_city": ("Вольный город", "The Free City"),
    "danzig_german_path": ("Германский путь Данцига", "Danzig's German Path"),
    "danish_polish_path": ("Польский путь Данцига", "Danzig's Polish Path"),
    "free_danzig_path": ("Путь свободного Данцига", "The Free Danzig Path"),
    "free_city_endures": ("Вольный город выстоит", "The Free City Endures"),
})
dan_branches = [
    open_chain([("free_city", "politics"), ("senate_government", "politics"), ("league_mandate_dan", "diplomacy"),
                ("corridor_tension", "diplomacy"), ("city_program_dan", "politics")]),
    chain(0, ["german_national_cause", "senate_german_bloc", "danzig_german_unity", "german_takeover_prep", "danzig_german_path"],
          icon="unrest", prereq=["city_program_dan"], mutex=["polish_friendship_dan", "free_city_neutrality"],
          first_rew=[("pp", 50), ("event", "postern_danzig.52")],
          final_rew=[("politics", "fascism", "no"), ("flag", "postern_dan_german_path")]),
    chain(1, ["polish_friendship_dan", "port_cooperation_pol", "danzig_polish_treaty", "danish_polish_path"],
          icon="diplomacy", prereq=["city_program_dan"], mutex=["german_national_cause", "free_city_neutrality"],
          final_rew=[("flag", "postern_dan_polish_path"), ("stab", 0.03)]),
    chain(3, ["free_city_neutrality", "league_arbiter_trust", "senate_balance_policy", "free_danzig_path"],
          icon="reform", prereq=["city_program_dan"], mutex=["german_national_cause", "polish_friendship_dan"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_dan_free_path")]),
    chain(4, ["port_trade_dan", "shipyards_danzig"], icon="economy", cost=10, prereq=["city_program_dan"]),
    chain(5, ["city_guard_dan"], icon="military", cost=8, prereq=["city_program_dan"]),
    chain(6, ["berlin_guarantee_dan"], icon="diplomacy", cost=10, prereq=["city_program_dan"]),
    chain(7, ["warsaw_guarantee_dan"], icon="diplomacy", cost=10, prereq=["city_program_dan"]),
    chain(8, ["free_city_endures"], icon="unrest", cost=12, prereq=["free_city_neutrality"],
          final_rew=[("flag", "postern_dan_final_path"), ("event", "postern_danzig.51"), ("stab", 0.03)]),
]
print("DAN focuses:", G.write_tree("DAN", dan_branches, target=24)[0])
dan_events = [
    intro("Данциг 1936 года: вольный город", "Danzig 1936: The Free City",
          "Вольный город балансирует Берлин, Варшаву и Женеву. Немцы, поляки и Лига Наций смотрят на Вислу.",
          "The Free City balances Berlin, Warsaw and Geneva. Germans, Poles and the League watch the Vistula.",
          ("Следить за сенатом", "Watch the Senate", [("pp", 25)]), ("Следить за Вислой", "Watch the Vistula", [("stab", 0.02)])),
]
dan_events += G.pulse_list("DAN", [
    ("порт и Висла", "the port and the Vistula"), ("два соседа", "two neighbours"),
], start_n=2)
dan_events += [
    reaction(50, "Берлин требует Данциг", "Berlin Demands Danzig",
             "Германия требует возвращения Данцига. Сенат в кризисе между Берлином и Варшавой.",
             "Germany demands Danzig's return. The Senate is in crisis between Berlin and Warsaw."),
    special(51, "Вольный город выстоит", "The Free City Endures",
            "Данциг заявляет: вольный город останется свободным — между двумя соседями, но своим хозяином.",
            "Danzig declares: the Free City will stay free — between two neighbours, but its own master.",
            [("Держать курс свободы", "Hold the free course", [("stab", 0.04)])]),
    special(52, "Сенатский кризис", "Senate Crisis",
            "Немецкая фракция в сенате усиливается. Данциг на перепутье между Берлином и Женевой.",
            "The German faction in the Senate grows stronger. Danzig stands at the crossroads of Berlin and Geneva.",
            [("Поддержать Берлин", "Support Berlin", [("war", 0.03)]), ("Держаться Лиги", "Hold to the League", [("stab", 0.03)])]),
]
print("DAN events:", G.write_events("DAN", dan_events))
print("DAN decisions:", G.write_decisions("DAN", [
    ("senate_session", "Сессия сената", "Senate Session", 30, 1, "has_completed_focus = OP_DAN_senate_government", False),
    ("port_board_dan", "Совет порта", "Port Board", 30, 0, "has_completed_focus = OP_DAN_port_trade_dan", False),
    ("league_petition", "Петиция Лиге", "Petition to the League", 40, 0, "has_completed_focus = OP_DAN_league_mandate_dan", False),
    ("guard_muster", "Сбор городской стражи", "City Guard Muster", 30, 2, "has_completed_focus = OP_DAN_city_guard_dan", False),
]))
