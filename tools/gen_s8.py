#!/usr/bin/env python3
"""S8: Romania (50), Yugoslavia (52), Bulgaria (44), Greece (46), Turkey (54), Finland (48)."""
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


# ================= ROMANIA (50)
G.NAME_OVERRIDES.update({
    "greater_romania": ("Великая Румыния", "Greater Romania"),
    "royal_romania": ("Королевская Румыния", "Royal Romania"),
    "legionary_romania": ("Легионерская Румыния", "Legionary Romania"),
    "democratic_romania": ("Демократическая Румыния", "Democratic Romania"),
    "romania_endures": ("Румыния выстоит", "Romania Endures"),
})
rom_branches = [
    open_chain([("greater_romania", "politics"), ("carol_court", "politics"), ("oil_fields_rom", "economy"),
                ("danube_trade_rom", "economy"), ("army_romania", "military"), ("state_program", "politics")]),
    chain(0, ["royal_authoritarian_course", "corporative_chamber_rom", "army_loyalty_rom", "anti_legionary_stance",
              "royal_government_prep", "carol_court_order", "royal_romania_prep", "royal_romania"],
          prereq=["state_program"], mutex=["legionary_movement", "peasant_alliance_rom"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_rom_royal_path")]),
    chain(1, ["legionary_movement", "iron_guard_rise", "anti_communist_drive_rom", "legionary_press",
              "march_on_bucharest_prep", "legionary_takeover_prep", "legionary_romania"],
          icon="unrest", prereq=["state_program"], mutex=["royal_authoritarian_course", "peasant_alliance_rom"],
          final_rew=[("politics", "fascism", "no"), ("flag", "postern_rom_legionary_path")]),
    chain(3, ["peasant_alliance_rom", "democratic_reforms_rom", "land_reform_rom", "minority_rights_rom",
              "democratic_romania_prep", "democratic_romania"],
          icon="reform", prereq=["state_program"], mutex=["royal_authoritarian_course", "legionary_movement"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_rom_democratic_path")]),
    chain(4, ["oil_exports", "grain_exports_rom", "danube_shipping", "arms_industry_rom", "war_economy_rom", "economic_mobilization_rom"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_rom", "mountain_corps_rom", "motorization_rom", "bessarabia_defense", "mobilization_rom"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["bucharest_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["bessarabian_defense_diplomacy", "bessarabia_fortification", "dniester_line"], icon="diplomacy", cost=10,
          prereq=["bucharest_diplomacy"], y0=2, first_rew=[("pp", 40), ("event", "postern_romania.51")],
          final_rew=[("flag", "postern_rom_bessarabia_path"), ("stab", 0.03)]),
    chain(7, ["transylvania_defense", "transylvanian_negotiation"], icon="diplomacy", cost=10,
          prereq=["bucharest_diplomacy"], y0=2, final_rew=[("flag", "postern_rom_transylvania_path"), ("stab", 0.02)]),
    chain(8, ["yugoslav_cooperation", "little_entente_rom"], icon="diplomacy", cost=10,
          prereq=["bucharest_diplomacy"], y0=2,
          final_rew=[("flag", "postern_rom_yugoslav_path"), ("tags_event", [("YUG", "postern_yugoslavia.52")])]),
    chain(9, ["bulgarian_relations_rom", "dobruja_question"], icon="diplomacy", cost=10,
          prereq=["bucharest_diplomacy"], y0=2,
          final_rew=[("flag", "postern_rom_bulgarian_path"), ("tags_event", [("BUL", "postern_bulgaria.50")])]),
    chain(10, ["greater_romania_plan", "romania_endures"], icon="unrest", cost=12, prereq=["royal_authoritarian_course"],
          final_rew=[("flag", "postern_rom_final_path"), ("war", 0.05)]),
]
print("ROM focuses:", G.write_tree("ROM", rom_branches, target=50)[0])
rom_events = [
    intro("Румыния 1936 года", "Romania in 1936",
          "Великая Румыния продаёт нефть всем и обещает всем защиту. Бессарабия, Трансильвания и Добруджа — три вопроса, три претензии соседей.",
          "Greater Romania sells oil to everyone and promises protection to everyone. Bessarabia, Transylvania and Dobruja — three questions, three neighbours' claims.",
          ("Следить за Бухарестом", "Watch Bucharest", [("pp", 25)]), ("Следить за соседями", "Watch the neighbours", [("stab", 0.02)])),
]
rom_events += G.pulse_list("ROM", [
    ("нефть Плоешти", "Ploesti oil"), ("Бессарабия", "Bessarabia"), ("Трансильвания", "Transylvania"),
    ("крестьянский вопрос", "the peasant question"), ("железная гвардия", "the Iron Guard"),
    ("дунайская торговля", "Danube trade"),
], start_n=2)
rom_events += [
    reaction(50, "Венгрия требует Трансильванию", "Hungary Demands Transylvania",
             "Будапешт претендует на Трансильванию. Бухарест отвечает: ни пяди земли.",
             "Budapest claims Transylvania. Bucharest replies: not an inch of land."),
    special(51, "Напряжённость в Бессарабии", "Tension in Bessarabia",
            "Советские требования по Бессарабии растут. Бухарест укрепляет Днестр и ждёт.",
            "Soviet demands over Bessarabia grow. Bucharest fortifies the Dniester and waits.",
            [("Укрепить Днестр", "Fortify the Dniester", [("war", 0.04)]), ("Дипломатическая нота", "A diplomatic note", [("pp", 25)])]),
    reaction(52, "Белград предлагает сотрудничество", "Belgrade Proposes Cooperation",
             "Югославия ищет дунайского сотрудничества. Бухарест заинтересован.",
             "Yugoslavia seeks Danube cooperation. Bucharest is interested."),
    reaction(53, "Болгария смотрит на Добруджу", "Bulgaria Eyes Dobruja",
             "София претендует на южную Добруджу. Бухарест протестует.",
             "Sofia claims southern Dobruja. Bucharest protests."),
]
print("ROM events:", G.write_events("ROM", rom_events))
print("ROM decisions:", G.write_decisions("ROM", [
    ("oil_contracts", "Нефтяные контракты", "Oil Contracts", 40, 0, "has_completed_focus = OP_ROM_oil_fields_rom", False),
    ("legionary_watch", "Наблюдение за легионерами", "Watch on the Legionaries", 40, 2, "has_completed_focus = OP_ROM_iron_guard_rise", False),
    ("dniester_tour", "Объезд Днестра", "Dniester Tour", 40, 2, "has_completed_focus = OP_ROM_bessarabia_defense", False),
    ("transylvanian_visit", "Визит в Трансильванию", "Visit to Transylvania", 40, 1, "has_completed_focus = OP_ROM_transylvania_defense", False),
    ("peasant_delegation_rom", "Крестьянская делегация", "Peasant Delegation", 30, 3, "has_completed_focus = OP_ROM_peasant_alliance_rom", False),
    ("danube_mission_rom", "Дунайская миссия", "Danube Mission", 40, 0, "has_completed_focus = OP_ROM_yugoslav_cooperation", False),
    ("court_ball_rom", "Бал при дворе", "Court Ball", 30, 1, "has_completed_focus = OP_ROM_carol_court", False),
]))
print("ROM extra characters:", G.write_extra_characters("ROM", [
    ("nicolae_tatarescu_jr", "advisor", None, "male", "Николае Татареску-мл.", "Nicolae Tătărescu Jr.",
     "Дипломат, специалист по Малой Антанте.", "A diplomat, a Little Entente specialist."),
    ("ana_paunescu", "advisor", None, "female", "Ана Паунеску", "Ana Păunescu",
     "Публицист, защитница крестьян.", "A publicist, a defender of the peasantry."),
])[0])

# ================= YUGOSLAVIA (52)
G.NAME_OVERRIDES.update({
    "yugoslav_kingdom": ("Югославское королевство", "The Yugoslav Kingdom"),
    "centralist_yugoslavia": ("Централистская Югославия", "Centralist Yugoslavia"),
    "federal_yugoslavia": ("Федеративная Югославия", "Federal Yugoslavia"),
    "partisan_yugoslavia": ("Партизанская Югославия", "Partisan Yugoslavia"),
    "kingdom_endures": ("Королевство выстоит", "The Kingdom Endures"),
})
yug_branches = [
    open_chain([("yugoslav_kingdom", "politics"), ("belgrade_centralism", "politics"), ("zagreb_question", "politics"),
                ("army_yugoslav", "military"), ("danube_economy_yug", "economy"), ("state_program", "politics")]),
    chain(0, ["royal_centralism", "prince_paul_regency", "army_unity_yug", "serbian_officers_pact",
              "centralist_government_prep", "belgrade_discipline", "yugoslav_unity_drive", "centralist_yugoslavia_prep", "centralist_yugoslavia"],
          prereq=["state_program"], mutex=["croatian_autonomy", "partisan_movement"],
          final_rew=[("flag", "postern_yug_centralist_path"), ("stab", 0.03)]),
    chain(1, ["croatian_autonomy", "banovina_croatia", "zagreb_negotiation", "federal_yugoslavia_prep",
              "croatian_parties_pact", "banovina_government", "federal_yugoslavia", "croatian_yugoslavia"],
          icon="reform", prereq=["state_program"], mutex=["royal_centralism", "partisan_movement"],
          final_rew=[("flag", "postern_yug_federal_path"), ("stab", 0.04)]),
    chain(3, ["partisan_movement", "communist_cells_yug", "workers_front_yug", "partisan_uprising_prep",
              "partisan_yugoslavia_prep", "partisan_yugoslavia"],
          icon="unrest", prereq=["state_program"], mutex=["royal_centralism", "croatian_autonomy"],
          final_rew=[("politics", "communism", "no"), ("flag", "postern_yug_partisan_path")]),
    chain(4, ["danube_shipping_yug", "mining_serbia", "agrarian_reform_yug", "war_economy_yug", "economic_mobilization_yug"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_yug", "mountain_divisions_yug", "frontier_fortifications", "motorization_yug", "mobilization_yug", "hold_the_frontier_yug"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["belgrade_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["adriatic_defense", "dalmatian_watch", "italian_pressure_response"], icon="diplomacy", cost=10,
          prereq=["belgrade_diplomacy"], y0=2,
          final_rew=[("flag", "postern_yug_adriatic_path"), ("event", "postern_yugoslavia.53"), ("war", 0.03)]),
    chain(7, ["hungarian_watch_yug", "vojvodina_defense"], icon="diplomacy", cost=10, prereq=["belgrade_diplomacy"], y0=2,
          final_rew=[("flag", "postern_yug_hungarian_path")]),
    chain(8, ["romanian_cooperation", "little_entente_yug"], icon="diplomacy", cost=10, prereq=["belgrade_diplomacy"], y0=2,
          final_rew=[("flag", "postern_yug_romanian_path"), ("tags_event", [("ROM", "postern_romania.52")])]),
    chain(9, ["bulgarian_watch_yug", "macedonian_question_yug"], icon="diplomacy", cost=10, prereq=["belgrade_diplomacy"], y0=2,
          final_rew=[("flag", "postern_yug_bulgarian_path"), ("tags_event", [("BUL", "postern_bulgaria.51")])]),
    chain(10, ["yugoslav_defense_plan", "kingdom_endures"], icon="military", cost=12, prereq=["royal_centralism"],
          final_rew=[("flag", "postern_yug_final_path"), ("war", 0.05)]),
]
print("YUG focuses:", G.write_tree("YUG", yug_branches, target=52)[0])
yug_events = [
    intro("Югославия 1936 года", "Yugoslavia in 1936",
          "Королевство сербов, хорватов и словенцев трещит: Белград хочет централизма, Загреб — автономии. Италия смотрит на Далмацию.",
          "The Kingdom of Serbs, Croats and Slovenes is cracking: Belgrade wants centralism, Zagreb autonomy. Italy eyes Dalmatia.",
          ("Следить за Белградом", "Watch Belgrade", [("pp", 25)]), ("Следить за Загребом", "Watch Zagreb", [("stab", 0.02)])),
]
yug_events += G.pulse_list("YUG", [
    ("Белград и Загреб", "Belgrade and Zagreb"), ("Далмация", "Dalmatia"), ("Македония", "Macedonia"),
    ("дунайская торговля", "Danube trade"), ("армия королевства", "the royal army"),
], start_n=2)
yug_events += [
    reaction(50, "Рим претендует на Адриатику", "Rome Claims the Adriatic",
             "Италия объявляет Адриатику своей сферой. Белград отвечает мобилизацией берегов.",
             "Italy declares the Adriatic its sphere. Belgrade answers by mobilising the coast."),
    reaction(51, "Венгрия смотрит на Воеводину", "Hungary Eyes Vojvodina",
             "Будапешт претендует на Воеводину. Белград усиливает северную границу.",
             "Budapest claims Vojvodina. Belgrade strengthens the northern border."),
    reaction(52, "Бухарест предлагает сотрудничество", "Bucharest Proposes Cooperation",
             "Румыния ищет дунайского сотрудничества с Белградом.",
             "Romania seeks Danube cooperation with Belgrade."),
    special(53, "Адриатическая тревога", "Adriatic Alarm",
            "Итальянские приготовления у Далмации вызывают тревогу. Генштаб требует готовности.",
            "Italian preparations off Dalmatia raise the alarm. The general staff demands readiness.",
            [("Мобилизовать побережье", "Mobilise the coast", [("war", 0.04)])]),
]
print("YUG events:", G.write_events("YUG", yug_events))
print("YUG decisions:", G.write_decisions("YUG", [
    ("belgrade_council", "Белградский совет", "Belgrade Council", 40, 1, "has_completed_focus = OP_YUG_royal_centralism", False),
    ("zagreb_visit", "Визит в Загреб", "Visit to Zagreb", 40, 1, "has_completed_focus = OP_YUG_zagreb_negotiation", False),
    ("dalmatian_watch_post", "Далматинский пост", "Dalmatian Post", 40, 2, "has_completed_focus = OP_YUG_dalmatian_watch", False),
    ("macedonian_garrison", "Македонский гарнизон", "Macedonian Garrison", 40, 2, "has_completed_focus = OP_YUG_macedonian_question_yug", False),
    ("danube_mission_yug", "Дунайская миссия", "Danube Mission", 40, 0, "has_completed_focus = OP_YUG_romanian_cooperation", False),
    ("partisan_watch", "Наблюдение за партизанами", "Watch on the Partisans", 40, 2, "has_completed_focus = OP_YUG_partisan_movement", False),
    ("royal_parade_yug", "Королевский парад", "Royal Parade", 30, 1, "has_completed_focus = OP_YUG_yugoslav_kingdom", False),
]))
print("YUG extra characters:", G.write_extra_characters("YUG", [
    ("milan_stojadinovic_jr", "advisor", None, "male", "Милан Стоядинович-мл.", "Milan Stojadinović Jr.",
     "Экономист, премьерская канцелярия.", "An economist, the premier's chancellery."),
    ("ivana_macek", "leader", "centrism", "female", "Ивана Мачек", "Ivana Maček",
     "Хорватский посредник между Белградом и Загребом.", "A Croatian mediator between Belgrade and Zagreb."),
])[0])

# ================= BULGARIA (44)
G.NAME_OVERRIDES.update({
    "tsar_boris": ("Царь Борис", "Tsar Boris"),
    "tsarist_bulgaria": ("Царская Болгария", "Tsarist Bulgaria"),
    "greater_bulgaria": ("Великая Болгария", "Greater Bulgaria"),
    "democratic_bulgaria": ("Демократическая Болгария", "Democratic Bulgaria"),
    "revisionist_bulgaria": ("Ревизионистская Болгария", "Revisionist Bulgaria"),
})
bul_branches = [
    open_chain([("tsar_boris", "politics"), ("sofia_government", "politics"), ("macedonian_question_bul", "diplomacy"),
                ("aegean_dream", "diplomacy"), ("army_bulgarian", "military"), ("state_program", "politics")]),
    chain(0, ["tsarist_rule", "royal_cabinet_bul", "army_loyalty_bul", "conservative_government_bul",
              "tsarist_order_prep", "tsarist_bulgaria_prep", "tsarist_bulgaria"],
          prereq=["state_program"], mutex=["national_radicals_bul", "agrarian_union_bul"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_bul_royal_path"), ("stab", 0.03)]),
    chain(1, ["national_radicals_bul", "macedonian_committees", "revisionist_drive_bul", "greater_bulgaria_push",
              "national_government_bul", "revisionist_bulgaria_prep", "revisionist_bulgaria"],
          icon="unrest", prereq=["state_program"], mutex=["tsarist_rule", "agrarian_union_bul"],
          final_rew=[("flag", "postern_bul_radical_path"), ("war", 0.05)]),
    chain(3, ["agrarian_union_bul", "peasant_government_bul", "land_reform_bul", "democratic_bulgaria_prep", "democratic_bulgaria"],
          icon="reform", prereq=["state_program"], mutex=["tsarist_rule", "national_radicals_bul"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_bul_democratic_path")]),
    chain(4, ["tobacco_exports", "danube_trade_bul", "war_economy_bul"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_bul", "mountain_troops_bul", "aegean_corps_bul", "mobilization_bul"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["sofia_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["macedonian_claims", "macedonian_negotiation"], icon="diplomacy", cost=10, prereq=["sofia_diplomacy"], y0=2,
          first_rew=[("pp", 40), ("event", "postern_bulgaria.52")], final_rew=[("flag", "postern_bul_macedonian_path")]),
    chain(7, ["aegean_claims", "western_thrace_question"], icon="diplomacy", cost=10, prereq=["sofia_diplomacy"], y0=2,
          first_rew=[("pp", 40), ("event", "postern_bulgaria.53")],
          final_rew=[("flag", "postern_bul_aegean_path"), ("tags_event", [("GRE", "postern_greece.50")])]),
    chain(8, ["dobruja_claims", "southern_dobruja_question"], icon="diplomacy", cost=10, prereq=["sofia_diplomacy"], y0=2,
          final_rew=[("flag", "postern_bul_dobruja_path"), ("tags_event", [("ROM", "postern_romania.53")])]),
    chain(9, ["turkish_relations_bul", "aegean_cooperation_bul"], icon="diplomacy", cost=10, prereq=["sofia_diplomacy"], y0=2,
          final_rew=[("flag", "postern_bul_turkish_path"), ("tags_event", [("TUR", "postern_turkey.52")])]),
    chain(10, ["greater_bulgaria_plan", "san_stefano_dream", "greater_bulgaria"], icon="unrest", cost=12, prereq=["tsarist_rule"],
          final_rew=[("flag", "postern_bul_final_path"), ("war", 0.05)]),
]
print("BUL focuses:", G.write_tree("BUL", bul_branches, target=44)[0])
bul_events = [
    intro("Болгария 1936 года", "Bulgaria in 1936",
          "Царское королевство смотрит на Македонию и Эгеиду. Нейтралитет Бориса III против соблазна ревизий.",
          "The tsarist kingdom eyes Macedonia and the Aegean. Boris III's neutrality versus the temptation of revision.",
          ("Следить за Софией", "Watch Sofia", [("pp", 25)]), ("Следить за Салониками", "Watch Thessaloniki", [("war", 0.03)])),
]
bul_events += G.pulse_list("BUL", [
    ("Македония", "Macedonia"), ("табак и экспорт", "tobacco and exports"),
    ("дунайская граница", "the Danube border"), ("царский двор", "the royal court"),
], start_n=2)
bul_events += [
    reaction(50, "Бухарест и Добруджа", "Bucharest and Dobruja",
             "Болгария претендует на южную Добруджу. Бухарест протестует решительно.",
             "Bulgaria claims southern Dobruja. Bucharest protests sharply."),
    reaction(51, "Белград и Македония", "Belgrade and Macedonia",
             "Болгарские заявления по Македонии тревожат Белград.",
             "Bulgarian statements on Macedonia alarm Belgrade."),
    special(52, "Македонские комитеты", "Macedonian Committees",
            "Македонские комитеты активизируются. София должна решить: сдерживать или использовать.",
            "Macedonian committees stir. Sofia must decide: restrain them or use them.",
            [("Использовать комитеты", "Use the committees", [("war", 0.04)]), ("Сдерживать комитеты", "Restrain the committees", [("stab", 0.03)])]),
    special(53, "Эгейская мечта", "The Aegean Dream",
            "Общественные организации требуют выхода к Эгейскому морю. Политики взвешивают цену.",
            "Public organisations demand access to the Aegean Sea. Politicians weigh the price.",
            [("Держать курс на Эгеиду", "Hold course to the Aegean", [("war", 0.03)]), ("Сдержанная дипломатия", "Cautious diplomacy", [("pp", 25)])]),
    reaction(54, "Афины смотрят на Фракию", "Athens Eyes Thrace",
             "Греция предупреждает Софию по фракийскому вопросу.",
             "Greece warns Sofia over the Thrace question."),
    reaction(55, "Анкара ищет понимания", "Ankara Seeks Understanding",
             "Турция предлагает эгейское сотрудничество. София заинтересована.",
             "Turkey proposes Aegean cooperation. Sofia is interested."),
]
print("BUL events:", G.write_events("BUL", bul_events))
print("BUL decisions:", G.write_decisions("BUL", [
    ("tsar_audience_bul", "Аудиенция у царя", "Audience with the Tsar", 40, 1, "has_completed_focus = OP_BUL_tsar_boris", False),
    ("macedonian_society", "Македонское общество", "Macedonian Society", 40, 2, "has_completed_focus = OP_BUL_macedonian_question_bul", False),
    ("tobacco_board", "Табачный комитет", "Tobacco Board", 30, 0, "has_completed_focus = OP_BUL_tobacco_exports", False),
    ("aegean_corps_review", "Смотр эгейского корпуса", "Aegean Corps Review", 40, 2, "has_completed_focus = OP_BUL_aegean_corps_bul", False),
    ("agrarian_delegation", "Аграрная делегация", "Agrarian Delegation", 30, 3, "has_completed_focus = OP_BUL_agrarian_union_bul", False),
    ("sofia_salon_bul", "Софийский салон", "Sofia Salon", 30, 1, "has_completed_focus = OP_BUL_sofia_government", False),
]))
print("BUL extra characters:", G.write_extra_characters("BUL", [
    ("georgi_kyoseivanov_jr", "advisor", None, "male", "Георгий Кьосеиванов-мл.", "Georgi Kyoseivanov Jr.",
     "Дипломат, специалист по балканским делам.", "A diplomat, a Balkan specialist."),
])[0])

# ================= GREECE (46)
G.NAME_OVERRIDES.update({
    "kingdom_of_hellas": ("Королевство Греция", "The Kingdom of Greece"),
    "venizelist_greece": ("Венизелистская Греция", "Venizelist Greece"),
    "regime_of_order": ("Режим порядка", "The Regime of Order"),
    "red_greece": ("Красная Греция", "Red Greece"),
    "greece_endures": ("Греция выстоит", "Greece Endures"),
})
gre_branches = [
    open_chain([("kingdom_of_hellas", "politics"), ("venizelos_shadow", "politics"), ("royalist_camp", "politics"),
                ("aegean_watch", "military"), ("athens_government", "politics"), ("state_program", "politics")]),
    chain(0, ["venizelist_movement", "liberal_government_gre", "republican_sympathizers", "crete_base_gre",
              "aegean_fleet_gre", "liberal_reforms_gre", "venizelist_greece_prep", "venizelist_greece"],
          icon="reform", prereq=["state_program"], mutex=["metaxas_course", "left_movement_gre"],
          first_rew=[("pp", 50), ("event", "postern_greece.52")],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_gre_venizelist_path")]),
    chain(1, ["metaxas_course", "august_regime", "anti_communist_watch_gre", "royal_authority_gre",
              "order_government_gre", "hellenic_course", "regime_of_order_prep", "regime_of_order"],
          prereq=["state_program"], mutex=["venizelist_movement", "left_movement_gre"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_gre_royalist_path")]),
    chain(3, ["left_movement_gre", "communist_cells_gre", "peoples_front_gre", "left_government_gre", "red_greece"],
          icon="unrest", prereq=["state_program"], mutex=["venizelist_movement", "metaxas_course"],
          final_rew=[("politics", "communism", "no"), ("flag", "postern_gre_left_path")]),
    chain(4, ["shipping_greece", "tobacco_exports_gre", "war_economy_gre"], icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_reform_gre", "mountain_corps_gre", "aegean_garrisons", "epirus_defense", "mobilization_gre"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["athens_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["turkish_friendship", "aegean_agreement_gre"], icon="diplomacy", cost=10, prereq=["athens_diplomacy"], y0=2,
          final_rew=[("flag", "postern_gre_turkish_path"), ("tags_event", [("TUR", "postern_turkey.53")])]),
    chain(7, ["italian_pressure_watch", "epirote_defense"], icon="diplomacy", cost=10, prereq=["athens_diplomacy"], y0=2,
          first_rew=[("pp", 40), ("event", "postern_greece.51")], final_rew=[("flag", "postern_gre_epirus_path"), ("war", 0.03)]),
    chain(8, ["bulgarian_watch_gre", "thrace_defense"], icon="diplomacy", cost=10, prereq=["athens_diplomacy"], y0=2,
          final_rew=[("flag", "postern_gre_thrace_path"), ("tags_event", [("BUL", "postern_bulgaria.54")])]),
    chain(9, ["british_friendship_gre", "mediterranean_cooperation_gre"], icon="diplomacy", cost=10, prereq=["athens_diplomacy"], y0=2,
          final_rew=[("flag", "postern_gre_british_path"), ("stab", 0.02)]),
    chain(10, ["greek_defense_plan", "greece_endures"], icon="military", cost=12, prereq=["metaxas_course"],
          final_rew=[("flag", "postern_gre_final_path"), ("war", 0.05)]),
]
print("GRE focuses:", G.write_tree("GRE", gre_branches, target=46)[0])
gre_events = [
    intro("Греция 1936 года", "Greece in 1936",
          "Венизелисты против роялистов в эгейском королевстве. Италия смотрит на Эпир, Болгария — на Фракию.",
          "Venizelists against royalists in the Aegean kingdom. Italy eyes Epirus, Bulgaria Thrace.",
          ("Следить за Афинами", "Watch Athens", [("pp", 25)]), ("Следить за Салониками", "Watch Thessaloniki", [("stab", 0.02)])),
]
gre_events += G.pulse_list("GRE", [
    ("Венизелос и его тень", "Venizelos and his shadow"), ("Крит", "Crete"), ("Эпир", "Epirus"),
    ("греческое судоходство", "Greek shipping"), ("король и армия", "the King and the army"),
], start_n=2)
gre_events += [
    reaction(50, "София смотрит на Фракию", "Sofia Eyes Thrace",
             "Болгария претендует на западную Фракию. Афины отвечают протестом и укреплениями.",
             "Bulgaria claims western Thrace. Athens replies with protest and fortifications."),
    special(51, "Эпирская тревога", "Epirus Alarm",
            "Итальянские приготовления против Эпира вызывают тревогу. Генштаб требует готовности.",
            "Italian preparations against Epirus raise the alarm. The general staff demands readiness.",
            [("Укрепить Эпир", "Strengthen Epirus", [("war", 0.04)])]),
    special(52, "Тень Венизелоса", "The Shadow of Venizelos",
            "Наследие Элефтериоса Венизелоса вновь будоражит политику: либералы требуют комиссии о монархии.",
            "Eleftherios Venizelos' legacy stirs politics again: liberals demand a commission on the monarchy.",
            [("Выслушать либералов", "Hear the liberals", [("pp", 25)]), ("Запретить дискуссию", "Ban the discussion", [("stab", 0.03)])]),
]
print("GRE events:", G.write_events("GRE", gre_events))
print("GRE decisions:", G.write_decisions("GRE", [
    ("athens_salon_gre", "Афинский салон", "Athens Salon", 30, 1, "has_completed_focus = OP_GRE_athens_government", False),
    ("crete_inspection", "Инспекция Крита", "Crete Inspection", 40, 2, "has_completed_focus = OP_GRE_crete_base_gre", False),
    ("epirus_tour", "Объезд Эпира", "Epirus Tour", 40, 2, "has_completed_focus = OP_GRE_epirus_defense", False),
    ("shipping_board", "Комитет судоходства", "Shipping Board", 30, 0, "has_completed_focus = OP_GRE_shipping_greece", False),
    ("venizelist_club", "Венизелистский клуб", "Venizelist Club", 30, 3, "has_completed_focus = OP_GRE_venizelist_movement", False),
    ("royalist_council_gre", "Совет роялистов", "Royalist Council", 30, 1, "has_completed_focus = OP_GRE_royalist_camp", False),
]))
print("GRE extra characters:", G.write_extra_characters("GRE", [
    ("georgios_kondilis_jr", "advisor", None, "male", "Георгиос Кондилис-мл.", "Georgios Kondilis Jr.",
     "Военный администратор, эксперт по Фракии.", "A military administrator, a Thrace expert."),
])[0])

# ================= TURKEY (54)
G.NAME_OVERRIDES.update({
    "kemalist_republic": ("Кемалистская республика", "The Kemalist Republic"),
    "kemalist_turkey": ("Кемалистская Турция", "Kemalist Turkey"),
    "traditional_turkey": ("Традиционная Турция", "Traditional Turkey"),
    "progressive_turkey": ("Прогрессивная Турция", "Progressive Turkey"),
    "master_of_straits": ("Хозяин Проливов", "Master of the Straits"),
    "straits_sovereignty": ("Суверенитет над Проливами", "Sovereignty over the Straits"),
})
tur_branches = [
    open_chain([("kemalist_republic", "politics"), ("ataturk_era", "politics"), ("straits_sovereignty", "diplomacy"),
                ("army_turkish", "military"), ("anatolian_economy", "economy"), ("state_program", "politics")]),
    chain(0, ["kemalist_continuity", "chp_unity", "secular_reforms_tur", "army_loyalty_tur", "single_party_course",
              "anatolian_modernization", "kemalist_order_prep", "kemalist_turkey_prep", "kemalist_turkey"],
          prereq=["state_program"], mutex=["conservative_turn_tur", "left_kemalists"],
          final_rew=[("flag", "postern_tur_kemalist_path"), ("stab", 0.04)]),
    chain(1, ["conservative_turn_tur", "traditionalist_bloc", "waqf_restoration", "conservative_government_tur",
              "mosque_and_state_tur", "traditional_turkey_prep", "traditional_turkey"],
          icon="unrest", prereq=["state_program"], mutex=["kemalist_continuity", "left_kemalists"],
          final_rew=[("politics", "neutrality", "no"), ("flag", "postern_tur_conservative_path")]),
    chain(3, ["left_kemalists", "workers_reforms_tur", "land_reform_tur", "socialist_course_tur",
              "progressive_turkey_prep", "progressive_turkey"],
          icon="reform", prereq=["state_program"], mutex=["kemalist_continuity", "conservative_turn_tur"],
          final_rew=[("flag", "postern_tur_left_path"), ("stab", 0.03)]),
    chain(4, ["railways_anatolia", "mining_anatolia", "industrial_program_tur", "war_economy_tur", "economic_mobilization_tur"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_modernization_tur", "straits_garrisons", "thrace_army_tur", "eastern_army_tur", "air_force_tur", "straits_defense_plan_tur"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["ankara_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["straits_watch", "straits_fortification_tur", "straits_ultimatum_response"], icon="diplomacy", cost=10,
          prereq=["ankara_diplomacy"], y0=2, first_rew=[("pp", 40), ("event", "postern_turkey.60")],
          final_rew=[("flag", "postern_tur_straits_path"), ("war", 0.04)]),
    chain(7, ["greek_friendship_tur", "aegean_pact_tur"], icon="diplomacy", cost=10, prereq=["ankara_diplomacy"], y0=2,
          final_rew=[("flag", "postern_tur_greek_path"), ("stab", 0.02)]),
    chain(8, ["italian_watch_tur", "dodecanese_question"], icon="diplomacy", cost=10, prereq=["ankara_diplomacy"], y0=2,
          final_rew=[("flag", "postern_tur_italian_watch_path")]),
    chain(9, ["british_understanding_tur", "straits_diplomacy_west"], icon="diplomacy", cost=10, prereq=["ankara_diplomacy"], y0=2,
          final_rew=[("flag", "postern_tur_british_path"), ("stab", 0.02)]),
    chain(10, ["bulgarian_understanding", "thrace_cooperation"], icon="diplomacy", cost=10, prereq=["ankara_diplomacy"], y0=2,
          final_rew=[("flag", "postern_tur_bulgarian_path"), ("tags_event", [("BUL", "postern_bulgaria.55")])]),
    chain(11, ["keeper_of_straits", "straits_master_plan", "master_of_straits"], icon="unrest", cost=12, prereq=["kemalist_continuity"],
          final_rew=[("flag", "postern_tur_final_path"), ("war", 0.06)]),
]
print("TUR focuses:", G.write_tree("TUR", tur_branches, target=54)[0])
tur_events = [
    intro("Турция 1936 года: страж Проливов", "Turkey 1936: Keeper of the Straits",
          "Кемалистская Турция держит рычаг Проливов. Россия хочет прохода, Британия — гарантий, Италия — Эгеиды.",
          "Kemalist Turkey holds the Straits lever. Russia wants passage, Britain guarantees, Italy the Aegean.",
          ("Следить за Проливами", "Watch the Straits", [("stab", 0.02)]), ("Следить за Анкарой", "Watch Ankara", [("pp", 25)])),
]
tur_events += G.pulse_list("TUR", [
    ("Проливы и Монтрё", "the Straits and Montreux"), ("Анатолия", "Anatolia"),
    ("фракийская армия", "the Thrace army"), ("хром и торговля", "chromite and trade"),
], start_n=2)
tur_events += [
    reaction(50, "Россия требует Проливов", "Russia Demands the Straits",
             "Петроград требует пересмотра режима Проливов. Анкара отвечает твёрдостью.",
             "Petrograd demands revision of the Straits regime. Ankara answers firmly."),
    reaction(51, "Италия смотрит на Эгеиду", "Italy Eyes the Aegean",
             "Рим претендует на Додеканес и Эгейское море. Анкара укрепляет берега.",
             "Rome claims the Dodecanese and Aegean. Ankara strengthens the shores."),
    reaction(52, "София предлагает сотрудничество", "Sofia Proposes Cooperation",
             "Болгария ищет эгейского сотрудничества с Турцией.",
             "Bulgaria seeks Aegean cooperation with Turkey."),
    reaction(53, "Афины предлагают дружбу", "Athens Proposes Friendship",
             "Греция предлагает эгейский пакт. Анкара приветствует, но осторожно.",
             "Greece proposes an Aegean pact. Ankara welcomes it cautiously."),
    special(60, "Тревога у Проливов", "Alarm at the Straits",
            "Укрепления Проливов усиливаются. Мир смотрит: ключ от Чёрного моря снова в турецких руках.",
            "The Straits fortifications are strengthened. The world watches: the key to the Black Sea is in Turkish hands again.",
            [("Держать Проливы закрытыми", "Keep the Straits closed", [("stab", 0.04), ("war", 0.03)])]),
]
print("TUR events:", G.write_events("TUR", tur_events))
print("TUR decisions:", G.write_decisions("TUR", [
    ("ankara_salon_tur", "Анкарский салон", "Ankara Salon", 30, 1, "has_completed_focus = OP_TUR_kemalist_republic", False),
    ("straits_inspection", "Инспекция Проливов", "Straits Inspection", 40, 2, "has_completed_focus = OP_TUR_straits_watch", False),
    ("anatolia_railway", "Анатолийская железная дорога", "Anatolian Railway", 50, 0, "has_completed_focus = OP_TUR_railways_anatolia", False),
    ("thrace_manoeuvres", "Манёвры во Фракии", "Thrace Manoeuvres", 40, 2, "has_completed_focus = OP_TUR_thrace_army_tur", False),
    ("chp_congress", "Конгресс НРП", "CHP Congress", 30, 1, "has_completed_focus = OP_TUR_chp_unity", False),
    ("greek_visit_tur", "Визит греков", "Greek Visit", 40, 0, "has_completed_focus = OP_TUR_greek_friendship_tur", False),
    ("chromite_deals", "Хромовые сделки", "Chromite Deals", 40, 3, "has_completed_focus = OP_TUR_mining_anatolia", False),
]))
print("TUR extra characters:", G.write_extra_characters("TUR", [
    ("ismet_inonu_jr", "advisor", None, "male", "Исмет Инёню-мл.", "İsmet İnönü Jr.",
     "Государственник, преемник кемалистского курса.", "A statesman, heir to the Kemalist course."),
    ("halide_edib_jr", "advisor", None, "female", "Халиде Эдиб-мл.", "Halide Edib Jr.",
     "Писатель и педагог, защитница образования.", "A writer and educator, champion of education."),
])[0])

# ================= FINLAND (48)
G.NAME_OVERRIDES.update({
    "grand_duchy": ("Великое княжество", "The Grand Duchy"),
    "autonomous_finland": ("Автономная Финляндия", "Autonomous Finland"),
    "independent_finland": ("Независимая Финляндия", "Independent Finland"),
    "peoples_finland": ("Народная Финляндия", "People's Finland"),
    "finland_endures": ("Финляндия выстоит", "Finland Endures"),
})
fin_branches = [
    open_chain([("grand_duchy", "politics"), ("helsinki_government", "politics"), ("imperial_crown_link", "diplomacy"),
                ("border_defense_fin", "military"), ("lakes_defense", "military"), ("state_program", "politics")]),
    chain(0, ["autonomy_loyalists", "helsinki_pact_imperial", "finnish_guards", "imperial_orientation_fin",
              "autonomy_government_prep", "imperial_link_fin", "autonomous_finland_prep", "autonomous_finland"],
          prereq=["state_program"], mutex=["independence_movement_fin", "social_democrats_fin"],
          final_rew=[("flag", "postern_fin_autonomy_path"), ("stab", 0.04)]),
    chain(1, ["independence_movement_fin", "break_with_empire", "border_fortifications_fin", "finnish_statehood_prep",
              "independence_proclamation_prep", "independent_finland_prep", "independent_finland"],
          icon="unrest", prereq=["state_program"], mutex=["autonomy_loyalists", "social_democrats_fin"],
          final_rew=[("flag", "postern_fin_independence_path"), ("event", "postern_finland.50"), ("war", 0.04)]),
    chain(3, ["social_democrats_fin", "workers_movement_fin", "land_reform_fin", "left_helsinki",
              "social_government_fin", "peoples_finland"],
          icon="reform", prereq=["state_program"], mutex=["autonomy_loyalists", "independence_movement_fin"],
          final_rew=[("politics", "democratic", "yes"), ("flag", "postern_fin_left_path")]),
    chain(4, ["timber_exports_fin", "paper_industry_fin", "nickel_mines_fin", "war_economy_fin"],
          icon="economy", cost=10, prereq=["state_program"]),
    chain(5, ["army_finland", "border_guards_fin", "air_defense_fin", "reserves_fin", "isthmus_defense"],
          icon="military", cost=10, prereq=["state_program"]),
    chain(6, ["helsinki_diplomacy"], icon="diplomacy", prereq=["state_program"]),
    chain(6, ["imperial_ties_fin", "autonomy_negotiation_fin", "imperial_link_secured"], icon="diplomacy", cost=10,
          prereq=["helsinki_diplomacy"], y0=2, first_rew=[("pp", 40), ("event", "postern_finland.51")],
          final_rew=[("flag", "postern_fin_imperial_path"), ("stab", 0.03)]),
    chain(7, ["swedish_cooperation_fin", "aland_question"], icon="diplomacy", cost=10, prereq=["helsinki_diplomacy"], y0=2,
          final_rew=[("flag", "postern_fin_swedish_path"), ("tags_event", [("SWE", "postern_sweden.50")])]),
    chain(8, ["estonian_cooperation_fin", "gulf_cooperation"], icon="diplomacy", cost=10, prereq=["helsinki_diplomacy"], y0=2,
          final_rew=[("flag", "postern_fin_estonian_path"), ("tags_event", [("EST", "postern_estonia.50")])]),
    chain(9, ["german_watch_fin", "ore_trade_negotiation"], icon="diplomacy", cost=10, prereq=["helsinki_diplomacy"], y0=2,
          final_rew=[("flag", "postern_fin_german_watch_path")]),
    chain(10, ["finnish_defense_plan", "finland_endures"], icon="military", cost=12, prereq=["independence_movement_fin"],
          final_rew=[("flag", "postern_fin_final_path"), ("war", 0.05)]),
]
print("FIN focuses:", G.write_tree("FIN", fin_branches, target=48)[0])
fin_events = [
    intro("Финляндия 1936 года", "Finland in 1936",
          "Автономное Великое княжество под имперской короной: Хельсинки держит автономию, Петроград — нити. Вопрос независимости витает в воздухе.",
          "An autonomous Grand Duchy under the imperial crown: Helsinki holds autonomy, Petrograd the threads. The independence question hangs in the air.",
          ("Следить за Хельсинки", "Watch Helsinki", [("pp", 25)]), ("Следить за Петроградом", "Watch Petrograd", [("stab", 0.02)])),
]
fin_events += G.pulse_list("FIN", [
    ("озёрный край", "the lake country"), ("лесная промышленность", "the timber industry"),
    ("Аландские острова", "the Åland Islands"), ("финские гарнизоны", "Finnish garrisons"),
    ("северная граница", "the northern border"),
], start_n=2)
fin_events += [
    special(50, "Провозглашение независимости", "Proclamation of Independence",
            "Хельсинки провозглашает полную независимость от империи. Петроград шокирован, мир заинтригован.",
            "Helsinki proclaims full independence from the empire. Petrograd is shocked; the world is intrigued.",
            [("За независимую Финляндию", "For an independent Finland", [("war", 0.05), ("stab", 0.03)])]),
    reaction(52, "Таллин предлагает сотрудничество", "Tallinn Proposes Cooperation",
             "Эстония ищет сотрудничества в Финском заливе. Хельсинки приветствует.",
             "Estonia seeks cooperation in the Gulf of Finland. Helsinki welcomes it."),
    reaction(53, "Стокгольм предлагает сотрудничество", "Stockholm Proposes Cooperation",
             "Швеция предлагает сотрудничество, в том числе по Аландам. Хельсинки заинтересован.",
             "Sweden proposes cooperation, including over Åland. Helsinki is interested."),
    special(51, "Петроград напоминает об автономии", "Petrograd Recalls Autonomy",
            "Имперский двор напоминает Хельсинки о пределах автономии. Переговоры неизбежны.",
            "The imperial court reminds Helsinki of autonomy's limits. Negotiations are inevitable.",
            [("Переговоры о статусе", "Negotiate the status", [("pp", 25)]), ("Твёрдая автономия", "Firm autonomy", [("stab", 0.03)])]),
]
print("FIN events:", G.write_events("FIN", fin_events))
print("FIN decisions:", G.write_decisions("FIN", [
    ("helsinki_salon", "Хельсинкский салон", "Helsinki Salon", 30, 1, "has_completed_focus = OP_FIN_helsinki_government", False),
    ("isthmus_inspection", "Инспекция перешейка", "Isthmus Inspection", 40, 2, "has_completed_focus = OP_FIN_isthmus_defense", False),
    ("imperial_visit_fin", "Визит в Петроград", "Visit to Petrograd", 40, 0, "has_completed_focus = OP_FIN_imperial_ties_fin", False),
    ("timber_board_fin", "Лесной комитет", "Timber Board", 30, 0, "has_completed_focus = OP_FIN_timber_exports_fin", False),
    ("aland_negotiation", "Переговоры по Аландам", "Åland Negotiations", 40, 3, "has_completed_focus = OP_FIN_aland_question", False),
    ("independence_rally", "Митинг независимости", "Independence Rally", 30, 2, "has_completed_focus = OP_FIN_independence_movement_fin", False),
]))
print("FIN extra characters:", G.write_extra_characters("FIN", [
    ("miina_sillanpaa_jr", "advisor", None, "female", "Миина Силланпяя-мл.", "Miina Sillanpää Jr.",
     "Социалистка, защитница женских прав.", "A socialist, a champion of women's rights."),
])[0])
