#!/usr/bin/env python3
"""S7: Poland (58), Czechoslovakia (52), Austria (44), Hungary (48)."""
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


def open_chain(suffixes_icons):
    return {"x": 2, "focuses": [(s, ic, 10, PP(40) if i % 2 == 0 else [("stab", 0.03)]) for i, (s, ic) in enumerate(suffixes_icons)]}


def reaction(n, tru, ten, dru, den):
    return {"n": n, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "triggered_only": True,
            "options": [("Выступить с нотой", "Send a protest note", [("pp", 25)]),
                        ("Выжидать", "Wait and see", [("stab", 0.03)])]}


def intro(tru, ten, dru, den, oa, ob):
    return {"n": 1, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "triggered_only": True, "options": [(oa[0], oa[1], oa[2]), (ob[0], ob[1], ob[2])]}


# ============================================================ POLAND (58)
G.NAME_OVERRIDES.update({
    "reborn_poland": ("Возрождённая Польша", "Reborn Poland"),
    "pilsudski_shadow": ("Тень Пилсудского", "The Shadow of Piłsudski"),
    "two_enemies_doctrine": ("Доктрина двух врагов", "Two Enemies Doctrine"),
    "sanation_poland": ("Польша санации", "Sanation Poland"),
    "march_on_galicia": ("Марш на Галицию", "March on Galicia"),
    "hold_the_borders": ("Держать границы", "Hold the Borders"),
})
pol_branches = [
    open_chain([("reborn_poland", "politics"), ("pilsudski_shadow", "politics"), ("army_home", "military"),
                ("eastern_borders", "diplomacy"), ("corridor_defense", "military"), ("state_program", "politics")]),
    chain(0, ["sanation_continuity", "colonels_council", "army_modernization_pol", "eastern_fortifications",
              "anti_german_deterrence", "french_alliance_watch", "pilsudski_legacy", "sanation_prep", "sanation_poland"],
          icon="politics", prereq=["state_program"], mutex=["democratic_front", "national_radicalism"],
          final_rew=[("flag", "postern_pol_sanation_path"), ("stab", 0.03)]),
    chain(1, ["democratic_front", "peasant_alliance", "workers_pact", "civil_freedoms",
              "minority_rights_basic", "democratic_government_prep", "parliamentary_renewal", "democratic_poland"],
          icon="reform", prereq=["state_program"], mutex=["sanation_continuity", "national_radicalism"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_pol_democratic_path")]),
    chain(3, ["national_radicalism", "youth_movement_pol", "national_unity_drive", "eastern_expansion_pol",
              "ukrainian_question_pressure", "belarusian_question_pressure", "radical_government_prep", "radical_poland"],
          icon="unrest", prereq=["state_program"], mutex=["sanation_continuity", "democratic_front"],
          final_rew=[("politics", "fascism", "no"), ("flag", "postern_pol_radical_path")]),
    chain(4, ["central_industrial_region", "coal_exports_pol", "gdynia_port", "armaments_industry", "war_economy_prep_pol", "economic_mobilization_pol"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_program", "eastern_army_group", "western_army_group", "cavalry_arm",
              "motorization_pol", "reserve_system", "mobilization_plan_pol"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["two_enemies_doctrine"], icon="diplomacy", cost=8, prereq=["state_program"]),
    chain(6, ["german_deterrence_pol", "danzig_watch", "corridor_defense_line"], icon="diplomacy", cost=10,
          prereq=["two_enemies_doctrine"], y0=2,
          final_rew=[("flag", "postern_pol_german_deterrence_path"), ("stab", 0.03)]),
    chain(7, ["eastern_deterrence", "kresy_defense", "eastern_war_plan"], icon="diplomacy", cost=10,
          prereq=["two_enemies_doctrine"], y0=2,
          first_rew=[("idea", "OP_POL_eastern_hedge")],
          final_rew=[("flag", "postern_pol_eastern_path"), ("war", 0.04)]),
    chain(8, ["french_alliance", "alliance_commitment"], icon="diplomacy", cost=10,
          prereq=["two_enemies_doctrine"], y0=2,
          final_rew=[("flag", "postern_pol_french_path"), ("stab", 0.02)]),
    chain(9, ["wilno_question", "wilno_negotiation"], icon="diplomacy", cost=10,
          prereq=["two_enemies_doctrine"], y0=2,
          final_rew=[("flag", "postern_pol_wilno_path"), ("tags_event", [("LIT", "postern_lithuania.51")])]),
    chain(10, ["pincers_strategy", "general_mobilization_prep", "hold_the_borders"], icon="military", cost=12,
          prereq=["sanation_continuity"],
          first_rew=[("event", "postern_poland.61")],
          final_rew=[("flag", "postern_pol_final_path"), ("war", 0.06)]),
]
print("POL focuses:", G.write_tree("POL", pol_branches, target=58)[0])

pol_events = [
    intro("Польша 1936 года: в клещах", "Poland 1936: In the Pincers",
          "Польша зажата между германским реваншем и русской империей. Доктрина двух врагов требует невозможного: держаться против обоих.",
          "Poland is squeezed between German revanchism and the Russian Empire. The Two Enemies Doctrine demands the impossible: hold out against both.",
          ("Следить за Берлином", "Watch Berlin", [("war", 0.03)]), ("Следить за Петроградом", "Watch Petrograd", [("pp", 25)])),
]
pol_events += G.pulse_list("POL", [
    ("коридор и Данциг", "the Corridor and Danzig"), ("восточные крестьяне", "eastern peasants"),
    ("французский союз", "the French alliance"), ("германский ревизионизм", "German revisionism"),
    ("украинский вопрос", "the Ukrainian question"), ("национальные меньшинства", "national minorities"),
    ("центральный промышленный район", "the Central Industrial Region"),
], start_n=2)
pol_events += [
    reaction(50, "Берлин отменил Версаль", "Berlin Tore Up Versailles",
             "Германия объявила Версаль недействительным. Варшава понимает: коридор и Данциг теперь в опасности.",
             "Germany has declared Versailles void. Warsaw understands: the Corridor and Danzig are now at risk."),
    reaction(51, "Берлин претендует на Данциг", "Berlin Claims Danzig",
             "Германия требует вернуть Данциг. Вольный город — яблоко раздора между Берлином и Варшавой.",
             "Germany demands Danzig back. The Free City is the apple of discord between Berlin and Warsaw."),
    reaction(52, "Верхняя Силезия: германские претензии", "Upper Silesia: German Claims",
             "Берлин претендует на Верхнюю Силезию. Катовице на взводе.",
             "Berlin claims Upper Silesia. Katowice is on edge."),
    reaction(53, "Прага ищет сближения", "Prague Seeks Rapprochement",
             "Чехословакия предлагает Польше сотрудничество перед лицом общих угроз.",
             "Czechoslovakia proposes cooperation with Poland in the face of common threats."),
    reaction(60, "Русский поход на Польшу", "Russia's March on Poland",
             "Русские армии движутся на запад. Польша между двумя молотом и наковальней: Берлин и Петроград.",
             "Russian armies move west. Poland is between hammer and anvil: Berlin and Petrograd."),
    {"n": 61, "title_ru": "Стратегия клещей", "title_en": "The Pincers Strategy",
     "desc_ru": "Генштаб Польши разрабатывает стратегию войны на два фронта. Победы не обещают, но сдаваться не собираются.",
     "desc_en": "Poland's general staff designs a two-front war strategy. Victory is not promised, but surrender is not considered.",
     "triggered_only": True,
     "options": [("Утвердить стратегию", "Approve the strategy", [("war", 0.05)])]},
    {"n": 62, "title_ru": "Мобилизация на восточной границе", "title_en": "Mobilisation on the Eastern Border",
     "desc_ru": "Восточная граница требует резервов. Варшава взвешивает: усилить восток или беречь силы против Германии.",
     "desc_en": "The eastern border demands reserves. Warsaw weighs strengthening the east against saving strength against Germany.",
     "triggered_only": True,
     "options": [("Усилить восток", "Strengthen the east", [("war", 0.03)]), ("Беречь силы", "Save strength", [("stab", 0.03)])]},
]
print("POL events:", G.write_events("POL", pol_events))
print("POL decisions:", G.write_decisions("POL", [
    ("sejm_session", "Сессия сейма", "Seimas Session", 40, 1, "has_completed_focus = OP_POL_reborn_poland", False),
    ("corridor_inspection", "Инспекция коридора", "Corridor Inspection", 40, 2, "has_completed_focus = OP_POL_corridor_defense", False),
    ("kresy_garrisons", "Гарнизоны восточных земель", "Eastern Garrisons", 40, 2, "has_completed_focus = OP_POL_kresy_defense", False),
    ("gdynia_dredging", "Углубление Гдыни", "Gdynia Dredging", 40, 0, "has_completed_focus = OP_POL_gdynia_port", False),
    ("french_mission", "Французская военная миссия", "French Military Mission", 50, 0, "has_completed_focus = OP_POL_french_alliance", False),
    ("peasant_delegation", "Крестьянская делегация", "Peasant Delegation", 30, 3, "has_completed_focus = OP_POL_peasant_alliance", False),
    ("danzig_note", "Нота по Данцигу", "Note on Danzig", 40, 0, "has_completed_focus = OP_POL_danzig_watch", False),
    ("colonels_council_club", "Клуб полковников", "Colonels' Club", 30, 1, "has_completed_focus = OP_POL_colonels_council", False),
    ("harvest_campaign", "Уборочная кампания", "Harvest Campaign", 30, 3, None, False),
]))
print("POL extra ideas:", G.write_extra_ideas("POL", [
    ("eastern_hedge", "military", "war_support_factor = 0.03", 300,
     "Восточная страховка", "Eastern Hedge",
     "Восточные укрепления прикрывают фланг на случай русского удара.", "Eastern fortifications cover the flank against a Russian strike."),
]))
print("POL extra characters:", G.write_extra_characters("POL", [
    ("stanislaw_kopa", "advisor", None, "male", "Станислав Копа", "Stanisław Kopa",
     "Юрист сейма, специалист по меньшинствам.", "A Seimas lawyer specialising in minorities."),
    ("maria_olszewska", "advisor", None, "female", "Мария Ольшевская", "Maria Olszewska",
     "Общественный деятель, организация крестьянок.", "A civic activist, organiser of peasant women."),
    ("wladyslaw_radzinski", "leader", "conservatism", "male", "Владислав Радзиньский", "Władysław Radziński",
     "Консерватор, сторонник сильной армии.", "A conservative, advocate of a strong army."),
])[0])

# ============================================================ CZECHOSLOVAKIA (52)
G.NAME_OVERRIDES.update({
    "masaryk_tradition": ("Традиция Масарика", "The Masaryk Tradition"),
    "sudeten_question_cze": ("Судетский вопрос", "The Sudeten Question"),
    "fortification_line": ("Линия укреплений", "The Fortification Line"),
    "republic_endures": ("Республика выстоит", "The Republic Endures"),
})
cze_branches = [
    open_chain([("masaryk_tradition", "politics"), ("benes_government", "politics"), ("sudeten_question_cze", "diplomacy"),
                ("fortification_line", "military"), ("prague_army", "military"), ("state_program", "politics")]),
    chain(0, ["democratic_continuity", "party_coalition_prague", "minority_agreements", "slovak_autonomy_deal",
              "czech_legion_tradition", "parliamentary_stability", "democratic_federation_prep", "democratic_federation"],
          icon="reform", prereq=["state_program"], mutex=["czech_priority", "left_front_prague"],
          final_rew=[("flag", "postern_cze_democratic_path"), ("stab", 0.04)]),
    chain(1, ["czech_priority", "sudeten_integration", "german_minority_pressure", "national_unity_drive_cze",
              "strong_state_prep", "strong_state_cze", "czech_first_path"],
          icon="politics", prereq=["state_program"], mutex=["democratic_continuity", "left_front_prague"],
          final_rew=[("flag", "postern_cze_national_path"), ("politics", "neutrality", "no")]),
    chain(3, ["left_front_prague", "workers_movement_cze", "social_reforms_cze", "anti_clerical_campaign",
              "left_cooperation_prep", "left_government_cze", "prague_of_workers"],
          icon="unrest", prereq=["state_program"], mutex=["democratic_continuity", "czech_priority"],
          final_rew=[("politics", "communism", "no"), ("flag", "postern_cze_left_path")]),
    chain(4, ["industrial_bohemia", "skoda_concern", "coal_ostrava", "trade_network_cze", "war_economy_prep_cze", "mobilization_economy_cze"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["fortification_buildup", "border_army", "motorization_cze", "artillery_program_cze", "mobilization_plan_cze", "hold_the_line"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["danube_diplomacy"], icon="diplomacy", cost=8, prereq=["state_program"]),
    chain(6, ["german_deterrence_cze", "sudeten_defense", "munich_watch"], icon="diplomacy", cost=10,
          prereq=["danube_diplomacy"], y0=2, first_rew=[("event", "postern_czechoslovakia.50")],
          final_rew=[("flag", "postern_cze_german_watch_path"), ("stab", 0.02)]),
    chain(7, ["polish_relations", "teschen_question"], icon="diplomacy", cost=10, prereq=["danube_diplomacy"], y0=2,
          final_rew=[("flag", "postern_cze_polish_path"), ("tags_event", [("POL", "postern_poland.53")])]),
    chain(8, ["hungarian_relations", "ruthenia_watch"], icon="diplomacy", cost=10, prereq=["danube_diplomacy"], y0=2,
          final_rew=[("flag", "postern_cze_hungarian_path"), ("tags_event", [("HUN", "postern_hungary.50")])]),
    chain(9, ["austrian_connection", "danube_cooperation_cze"], icon="diplomacy", cost=10, prereq=["danube_diplomacy"], y0=2,
          final_rew=[("flag", "postern_cze_austrian_path"), ("tags_event", [("AUS", "postern_austria.51")])]),
    chain(10, ["border_defense_plan", "republic_endures"], icon="military", cost=12, prereq=["hold_the_line"],
          final_rew=[("flag", "postern_cze_final_path"), ("war", 0.05)]),
]
print("CZE focuses:", G.write_tree("CZE", cze_branches, target=52)[0])

cze_events = [
    intro("Чехословакия 1936 года", "Czechoslovakia in 1936",
          "Демократическая федерация держится на чешской промышленности, словацкой автономии и пограничных горах. Судеты — её уязвимое место.",
          "The democratic federation rests on Czech industry, Slovak autonomy and border mountains. The Sudetenland is its vulnerable spot.",
          ("Следить за Судетами", "Watch the Sudetenland", [("stab", 0.02)]), ("Следить за Братиславой", "Watch Bratislava", [("pp", 25)])),
]
cze_events += G.pulse_list("CZE", [
    ("Судеты", "the Sudetenland"), ("Словакия и автономия", "Slovakia and autonomy"),
    ("чешская промышленность", "Czech industry"), ("германские партии", "German parties"),
    ("русинский вопрос", "the Ruthenian question"), ("Малая Антанта", "the Little Entente"),
], start_n=2)
cze_events += [
    {"n": 50, "title_ru": "Взгляд на Мюнхен", "title_en": "Eyes on Munich",
     "desc_ru": "Прага следит за германскими настроениями: судетские немцы всё громче требуют присоединения к Рейху.",
     "desc_en": "Prague watches German moods: Sudeten Germans demand ever louder union with the Reich.",
     "triggered_only": True,
     "options": [("Усилить границу", "Strengthen the border", [("war", 0.03)]), ("Переговоры с судетами", "Talks with the Sudetenland", [("pp", 25)])]},
    reaction(51, "Австрия ищет сближения", "Austria Seeks Closer Ties",
             "Вена предлагает дунайское сотрудничество. Прага приветствует, но боится германской тени.",
             "Vienna proposes Danube cooperation. Prague welcomes it but fears the German shadow."),
    reaction(52, "Венгрия смотрит на север", "Hungary Looks North",
             "Будапешт претендует на северные земли. Прага укрепляет Словакию и Русью.",
             "Budapest claims the northern lands. Prague strengthens Slovakia and Ruthenia."),
]
print("CZE events:", G.write_events("CZE", cze_events))
print("CZE decisions:", G.write_decisions("CZE", [
    ("prague_salon", "Пражский салон", "Prague Salon", 30, 1, "has_completed_focus = OP_CZE_masaryk_tradition", False),
    ("sudeten_inspection", "Инспекция Судет", "Sudeten Inspection", 40, 2, "has_completed_focus = OP_CZE_sudeten_question_cze", False),
    ("bratislava_visit", "Визит в Братиславу", "Visit to Bratislava", 40, 1, "has_completed_focus = OP_CZE_slovak_autonomy_deal", False),
    ("skoda_order", "Заказ «Шкоды»", "Škoda Order", 50, 0, "has_completed_focus = OP_CZE_skoda_concern", False),
    ("fortification_tour", "Объезд укреплений", "Fortification Tour", 40, 3, "has_completed_focus = OP_CZE_fortification_buildup", False),
    ("legion_veterans", "Ветераны легионов", "Legion Veterans", 30, 3, "has_completed_focus = OP_CZE_czech_legion_tradition", False),
    ("danube_mission", "Дунайская миссия", "Danube Mission", 40, 0, "has_completed_focus = OP_CZE_austrian_connection", False),
]))
print("CZE extra characters:", G.write_extra_characters("CZE", [
    ("vaclav_krofta", "advisor", None, "male", "Вацлав Крофта", "Václav Krofta",
     "Дипломат, эксперт по Малой Антанте.", "A diplomat, an expert on the Little Entente."),
    ("jana_masarykova", "advisor", None, "female", "Яна Масарикова", "Jana Masaryková",
     "Общественный деятель, благотворительность.", "A public figure, charity organiser."),
])[0])

# ============================================================ AUSTRIA (44)
G.NAME_OVERRIDES.update({
    "rump_republic": ("Республика-обрубок", "The Rump Republic"),
    "independent_vienna": ("Независимая Вена", "Independent Vienna"),
    "anschluss_path": ("Путь аншлюса", "The Anschluss Path"),
    "vienna_endures": ("Вена выстоит", "Vienna Endures"),
})
aus_branches = [
    open_chain([("rump_republic", "politics"), ("vienna_government", "politics"), ("danube_economy_aus", "economy"),
                ("neutrality_watch", "military"), ("german_question", "diplomacy"), ("state_program", "politics")]),
    chain(0, ["independent_austria", "federal_chancellor_course", "patriotic_front_austria", "anti_anschluss_stance",
              "alpine_defense", "independent_vienna"],
          icon="politics", prereq=["state_program"], mutex=["pan_german_movement", "red_vienna"],
          final_rew=[("flag", "postern_aus_independence_path"), ("event", "postern_austria.53"), ("stab", 0.03)]),
    chain(1, ["pan_german_movement", "anschluss_enthusiasm", "vienna_berlin_pact",
              "anschluss_prep", "anschluss_path"],
          icon="unrest", prereq=["state_program"], mutex=["independent_austria", "red_vienna"],
          final_rew=[("flag", "postern_aus_anschluss_path"), ("war", 0.04)]),
    chain(3, ["red_vienna", "socialist_municipality", "workers_defense_vienna", "anti_fascist_stance_aus",
              "social_vienna_program", "left_vienna"],
          icon="reform", prereq=["state_program"], mutex=["independent_austria", "pan_german_movement"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_aus_left_path")]),
    chain(4, ["danube_trade_aus", "alpine_tourism", "neutrality_economy", "war_economy_prep_aus", "economic_mobilization_aus"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["federal_army", "alpine_troops_aus", "border_guards_aus", "air_defense_vienna", "defense_mobilization"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["vienna_diplomacy"], icon="diplomacy", cost=8, prereq=["state_program"]),
    chain(6, ["german_relations", "anschluss_warning"], icon="diplomacy", cost=10, prereq=["vienna_diplomacy"], y0=2,
          final_rew=[("flag", "postern_aus_german_watch_path"), ("stab", 0.02)]),
    chain(7, ["italian_rapprochement", "brenner_cooperation"], icon="diplomacy", cost=10, prereq=["vienna_diplomacy"], y0=2,
          final_rew=[("flag", "postern_aus_italian_path"), ("tags_event", [("ITA", "postern_italy.53")])]),
    chain(8, ["hungarian_cooperation", "danube_pact_talks"], icon="diplomacy", cost=10, prereq=["vienna_diplomacy"], y0=2,
          final_rew=[("flag", "postern_aus_hungarian_path"), ("tags_event", [("HUN", "postern_hungary.51")])]),
    chain(9, ["czechoslovak_cooperation", "little_entente_ties"], icon="diplomacy", cost=10, prereq=["vienna_diplomacy"], y0=2,
          final_rew=[("flag", "postern_aus_czechoslovak_path"), ("tags_event", [("CZE", "postern_czechoslovakia.51")])]),
    chain(10, ["alpine_redoubt", "vienna_endures"], icon="military", cost=12, prereq=["independent_vienna"],
          final_rew=[("flag", "postern_aus_final_path"), ("war", 0.04)]),
]
print("AUS focuses:", G.write_tree("AUS", aus_branches, target=44)[0])

aus_events = [
    intro("Австрия 1936 года", "Austria in 1936",
          "Республика-обрубок между аншлюсом и независимостью. Вена колеблется: Берлин зовёт, Рим обещает, свои спорят.",
          "A rump republic between Anschluss and independence. Vienna hesitates: Berlin calls, Rome promises, its own argue.",
          ("Следить за Берлином", "Watch Berlin", [("stab", 0.02)]), ("Следить за Римом", "Watch Rome", [("pp", 25)])),
]
aus_events += G.pulse_list("AUS", [
    ("Вена и провинции", "Vienna and the provinces"), ("пангерманское движение", "the pan-German movement"),
    ("социалистическая Вена", "socialist Vienna"), ("альпийский туризм", "alpine tourism"),
    ("дунайская торговля", "Danube trade"), ("Бреннер и Италия", "the Brenner and Italy"),
], start_n=2)
aus_events += [
    reaction(50, "Берлин требует аншлюса", "Berlin Demands the Anschluss",
             "Германия заявляет права на Австрию. Вена должна дать ответ, который устроит всех и никого.",
             "Germany claims rights over Austria. Vienna must answer in a way that suits everyone and no one."),
    reaction(51, "Прага предлагает дунайский блок", "Prague Proposes a Danube Bloc",
             "Чехословакия и Австрия обсуждают сотрудничество перед лицом Германии.",
             "Czechoslovakia and Austria discuss cooperation in the face of Germany."),
    reaction(52, "Будапешт ищет согласия", "Budapest Seeks Agreement",
             "Венгрия предлагает дунайское сотрудничество. Вена взвешивает выгоды и риски.",
             "Hungary proposes Danube cooperation. Vienna weighs benefits and risks."),
    {"n": 53, "title_ru": "Венский кризис", "title_en": "The Vienna Crisis",
     "desc_ru": "Столица переживает политический кризис: независимость провозглашена, но Берлин не отступает.",
     "desc_en": "The capital suffers a political crisis: independence is proclaimed, but Berlin does not retreat.",
     "triggered_only": True,
     "options": [("Держать оборону", "Hold the defence", [("stab", 0.03), ("war", 0.03)])]},
]
print("AUS events:", G.write_events("AUS", aus_events))
print("AUS decisions:", G.write_decisions("AUS", [
    ("vienna_parliament", "Венский парламент", "Viennese Parliament", 30, 1, "has_completed_focus = OP_AUS_vienna_government", False),
    ("alpine_inspection", "Инспекция Альп", "Alpine Inspection", 40, 2, "has_completed_focus = OP_AUS_alpine_defense", False),
    ("pan_german_rally", "Пангерманский митинг", "Pan-German Rally", 30, 2, "has_completed_focus = OP_AUS_pan_german_movement", False),
    ("red_vienna_visit", "Визит в Красную Вену", "Visit to Red Vienna", 30, 3, "has_completed_focus = OP_AUS_red_vienna", False),
    ("brenner_envoy", "Посланник к Бреннеру", "Envoy to the Brenner", 40, 0, "has_completed_focus = OP_AUS_italian_rapprochement", False),
    ("danube_talks_aus", "Дунайские переговоры", "Danube Talks", 40, 0, "has_completed_focus = OP_AUS_hungarian_cooperation", False),
]))
print("AUS extra characters:", G.write_extra_characters("AUS", [
    ("karl_renner_jr", "advisor", None, "male", "Карл Реннер-мл.", "Karl Renner Jr.",
     "Юрист, специалист по конституции.", "A lawyer, a constitutional specialist."),
    ("anna_freundlich", "advisor", None, "female", "Анна Фройндлих", "Anna Freundlich",
     "Журналист, левый публицист.", "A journalist, a left-wing publicist."),
])[0])

# ============================================================ HUNGARY (48)
G.NAME_OVERRIDES.update({
    "trianon_wounds": ("Раны Трианона", "The Wounds of Trianon"),
    "regent_government": ("Правительство регента", "The Regent's Government"),
    "greater_hungary": ("Великая Венгрия", "Greater Hungary"),
    "regent_hungary": ("Венгрия регента", "The Regent's Hungary"),
})
hun_branches = [
    open_chain([("trianon_wounds", "unrest"), ("regent_government", "politics"), ("revision_hope", "diplomacy"),
                ("budapest_government", "politics"), ("danube_economy_hun", "economy"), ("state_program", "politics")]),
    chain(0, ["horthy_regency", "conservative_order_hun", "army_of_revision", "hungarian_gendarmerie",
              "revision_diplomacy_prep", "manoeuvre_army", "regent_hungary"],
          icon="politics", prereq=["state_program"], mutex=["revisionist_radicals", "progressive_front"],
          final_rew=[("flag", "postern_hun_regent_path"), ("stab", 0.03)]),
    chain(1, ["revisionist_radicals", "hungarian_irredenta", "transylvania_demand", "southern_recovery",
              "radical_revision_prep", "revisionist_ultimatum", "radical_hungary"],
          icon="unrest", prereq=["state_program"], mutex=["horthy_regency", "progressive_front"],
          final_rew=[("politics", "fascism", "no"), ("flag", "postern_hun_radical_path"), ("war", 0.04)]),
    chain(3, ["progressive_front", "land_reform_hun", "workers_unity_hun", "democratic_hungary_prep",
              "progressive_government", "democratic_hungary"],
          icon="reform", prereq=["state_program"], mutex=["horthy_regency", "revisionist_radicals"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_hun_democratic_path")]),
    chain(4, ["bauxite_industry", "grain_exports_hun", "war_economy_hun", "economic_mobilization_hun"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["honved_army", "motorized_corps_hun", "artillery_program_hun", "air_force_squadrons_hun",
              "border_defense_hun", "general_mobilization_hun"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["budapest_diplomacy"], icon="diplomacy", cost=8, prereq=["state_program"]),
    chain(6, ["transylvania_claim", "transylvanian_question", "revision_ultimatum_prep"], icon="diplomacy", cost=10,
          prereq=["budapest_diplomacy"], y0=2, first_rew=[("pp", 50), ("event", "postern_hungary.52")],
          final_rew=[("flag", "postern_hun_transylvania_path"), ("war", 0.04), ("tags_event", [("ROM", "postern_romania.50")])]),
    chain(7, ["southern_claims", "vojvodina_question"], icon="diplomacy", cost=10, prereq=["budapest_diplomacy"], y0=2,
          final_rew=[("flag", "postern_hun_southern_path"), ("tags_event", [("YUG", "postern_yugoslavia.51")])]),
    chain(8, ["northern_claims", "slovakia_question"], icon="diplomacy", cost=10, prereq=["budapest_diplomacy"], y0=2,
          final_rew=[("flag", "postern_hun_northern_path"), ("tags_event", [("CZE", "postern_czechoslovakia.52")])]),
    chain(9, ["austrian_relations_hun", "danube_cooperation"], icon="diplomacy", cost=10, prereq=["budapest_diplomacy"], y0=2,
          final_rew=[("flag", "postern_hun_austrian_path"), ("tags_event", [("AUS", "postern_austria.52")])]),
    chain(10, ["greater_hungary_plan", "greater_hungary"], icon="unrest", cost=12, prereq=["hungarian_irredenta"],
          final_rew=[("flag", "postern_hun_final_path"), ("war", 0.06)]),
]
print("HUN focuses:", G.write_tree("HUN", hun_branches, target=48)[0])

hun_events = [
    intro("Венгрия 1936 года", "Hungary in 1936",
          "Венгрия после Трианона живёт реваншем. Регент Хорти держит консервативный курс, радикалы требуют большего.",
          "Post-Trianon Hungary lives by revision. Regent Horthy holds a conservative course; radicals demand more.",
          ("Следить за регентом", "Watch the Regent", [("stab", 0.02)]), ("Следить за радикалами", "Watch the radicals", [("war", 0.03)])),
]
hun_events += G.pulse_list("HUN", [
    ("Трианон и ревизия", "Trianon and revision"), ("Трансильвания", "Transylvania"),
    ("бокситы и алюминий", "bauxite and aluminium"), ("регентство", "the Regency"),
    ("Воеводина", "Vojvodina"), ("крестьянский вопрос", "the peasant question"),
], start_n=2)
hun_events += [
    reaction(50, "Прага укрепляет север", "Prague Strengthens the North",
             "Чехословакия усиливает словацкую границу. Будапешт отвечает протестами.",
             "Czechoslovakia strengthens the Slovak border. Budapest replies with protests."),
    reaction(51, "Вена ищет согласия", "Vienna Seeks Agreement",
             "Австрия предлагает дунайское сотрудничество. Венгрия заинтересована, но осторожна.",
             "Austria proposes Danube cooperation. Hungary is interested but cautious."),
    {"n": 52, "title_ru": "Кампания за Трансильванию", "title_en": "The Campaign for Transylvania",
     "desc_ru": "Венгерские общества разворачивают кампанию за возвращение Трансильвании. Бухарест протестует.",
     "desc_en": "Hungarian societies launch a campaign for Transylvania's return. Bucharest protests.",
     "triggered_only": True,
     "options": [("Усилить кампанию", "Intensify the campaign", [("war", 0.03)]), ("Смягчить тон", "Soften the tone", [("pp", 25)])]},
]
print("HUN events:", G.write_events("HUN", hun_events))
print("HUN decisions:", G.write_decisions("HUN", [
    ("regent_audience", "Аудиенция у регента", "Audience with the Regent", 40, 1, "has_completed_focus = OP_HUN_regent_government", False),
    ("revision_society", "Общество ревизии", "Revision Society", 40, 2, "has_completed_focus = OP_HUN_revision_hope", False),
    ("bauxite_mines", "Бокситовые копи", "Bauxite Mines", 40, 0, "has_completed_focus = OP_HUN_bauxite_industry", False),
    ("honved_parade", "Парад гонведов", "Honvéd Parade", 30, 2, "has_completed_focus = OP_HUN_honved_army", False),
    ("transylvania_mission", "Миссия по Трансильвании", "Mission on Transylvania", 50, 0, "has_completed_focus = OP_HUN_transylvania_claim", False),
    ("peasant_petition", "Крестьянская петиция", "Peasant Petition", 30, 3, "has_completed_focus = OP_HUN_land_reform_hun", False),
    ("budapest_salon", "Будапештский салон", "Budapest Salon", 30, 1, "has_completed_focus = OP_HUN_budapest_government", False),
]))
print("HUN extra characters:", G.write_extra_characters("HUN", [
    ("istvan_uzonyi", "advisor", None, "male", "Иштван Узонии", "István Uzonyi",
     "Экономист, специалист по Дунаю.", "An economist, a Danube specialist."),
    ("ilona_szabo", "advisor", None, "female", "Илона Сабо", "Ilona Szabó",
     "Журналист и педагог.", "A journalist and educator."),
])[0])
