#!/usr/bin/env python3
"""S6: France (74), Britain (68), Italy (64) content."""
import genlib as G

PP = lambda n=50: [("pp", n)]


def reaction(n, tru, ten, dru, den, a_ru="Выступить с нотой", a_en="Send a protest note"):
    return {"n": n, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "triggered_only": True,
            "options": [(a_ru, a_en, [("pp", 25)]), ("Выжидать", "Wait and see", [("stab", 0.03)])]}


def intro(n, tru, ten, dru, den, oa, ob):
    return {"n": n, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "triggered_only": True, "options": oa if oa else ob}


# ============================================================ FRANCE (74)
G.NAME_OVERRIDES.update({
    "third_republic": ("Третья республика", "The Third Republic"),
    "maginot_line": ("Линия Мажино", "The Maginot Line"),
    "rhine_watch": ("Стража Рейна", "Guard of the Rhine"),
    "german_question": ("Германский вопрос", "The German Question"),
    "fortress_france": ("Франция-крепость", "Fortress France"),
    "preventive_strike_rhine": ("Превентивный удар через Рейн", "Preventive Strike across the Rhine"),
    "france_of_commons": ("Франция коммун", "France of the Communes"),
    "entente_commitment": ("Обязательство Антанты", "Entente Commitment"),
})
fra_branches = [
    {"x": 2, "focuses": [
        ("third_republic", "politics", 10, PP(40)),
        ("maginot_line", "military", 10, [("stab", 0.03)]),
        ("rhine_watch", "military", 10, [("war", 0.03)]),
        ("empire_resources", "economy", 10, PP(40)),
        ("german_question", "diplomacy", 10, PP(40)),
        ("state_program", "politics", 10, [("stab", 0.03)]),
    ]},
    {"x": 0, "prereq": ["state_program"], "mutex": ["revanche_movement", "popular_front_unity"], "focuses": [
        ("national_defense_union", "politics", 8, PP()),
        ("army_modernization", "military", 10, PP()),
        ("air_rearmament", "military", 10, [("war", 0.03)]),
        ("fortification_extension", "military", 10, [("stab", 0.03)]),
        ("colonial_troops_program", "military", 8, PP(40)),
        ("rhine_deterrence", "diplomacy", 8, [("stab", 0.02)]),
        ("defensive_doctrine", "military", 10, PP()),
        ("fortress_france_prep", "military", 10, [("stab", 0.03)]),
        ("fortress_france", "military", 12, [("flag", "postern_fra_defense_path"), ("stab", 0.04)]),
    ]},
    {"x": 1, "prereq": ["state_program"], "mutex": ["national_defense_union", "popular_front_unity"], "focuses": [
        ("revanche_movement", "unrest", 8, PP() + [("idea", "OP_FRA_revanche_movement")]),
        ("preventive_strike_plan", "military", 10, PP()),
        ("german_weakness_assessment", "military", 8, PP(40)),
        ("rhine_crossing_prep", "military", 10, [("war", 0.04)]),
        ("saar_seizure_prep", "military", 10, PP()),
        ("offensive_air_force", "military", 10, [("war", 0.03)]),
        ("armored_reserves", "military", 10, PP()),
        ("preventive_diplomacy_cover", "diplomacy", 8, PP(40)),
        ("strike_ready", "military", 10, [("war", 0.04)]),
        ("preventive_strike_rhine", "unrest", 12, [("flag", "postern_fra_preventive_path"), ("war", 0.08), ("event", "postern_france.60"), ("tags_event", [("GER", "postern_germany.61")])]),
    ]},
    {"x": 3, "prereq": ["state_program"], "mutex": ["national_defense_union", "revanche_movement"], "focuses": [
        ("popular_front_unity", "politics", 8, PP()),
        ("union_mobilization", "unrest", 8, PP(40)),
        ("workers_defense", "unrest", 8, [("stab", 0.03)]),
        ("anti_fascist_pact", "politics", 8, PP()),
        ("social_reforms", "reform", 8, [("stab", 0.03)]),
        ("popular_militia", "military", 8, [("war", 0.03)]),
        ("left_government_prep", "politics", 10, PP()),
        ("france_of_commons", "unrest", 12, [("politics", "communism", "no"), ("flag", "postern_fra_left_path")]),
    ]},
    {"x": 4, "prereq": ["state_program"], "focuses": [
        ("franc_stabilization", "economy", 8, [("stab", 0.04)]),
        ("arms_industry_program", "economy", 10, PP()),
        ("aviation_industry", "economy", 10, PP()),
        ("colonial_resources_program", "economy", 8, PP(40)),
        ("public_works_program", "economy", 8, [("stab", 0.03)]),
        ("railways_modernization", "economy", 8, PP()),
        ("agricultural_support", "economy", 7, PP(40)),
        ("war_economy_preparation", "economy", 10, [("war", 0.04)]),
        ("planned_production", "economy", 10, PP()),
        ("economic_mobilization", "economy", 12, [("war", 0.05)]),
    ]},
    {"x": 5, "prereq": ["state_program"], "focuses": [
        ("army_reform", "military", 10, PP()),
        ("motorized_divisions", "military", 10, PP()),
        ("artillery_program", "military", 10, [("war", 0.03)]),
        ("fortifications_extension", "military", 10, [("idea", "OP_FRA_maginot_extension")]),
        ("colonial_army_expansion", "military", 8, PP(40)),
        ("alpine_troops", "military", 8, PP(40)),
        ("rhine_army", "military", 10, [("war", 0.04)]),
        ("reserves_mobilization", "military", 10, PP()),
        ("doctrine_offensive_debate", "military", 8, PP(40)),
        ("army_of_rhine", "military", 12, [("war", 0.05)]),
    ]},
    {"x": 6, "prereq": ["state_program"], "focuses": [
        ("mediterranean_fleet", "military", 8, PP(40)),
        ("atlantic_patrols", "military", 8, PP(40)),
        ("battleship_program", "military", 12, [("war", 0.04)]),
        ("submarine_fleet", "military", 10, PP()),
        ("colonial_bases_network", "diplomacy", 8, PP(40)),
        ("two_ocean_navy", "military", 12, [("war", 0.05), ("flag", "postern_fra_navy_path")]),
    ]},
    {"x": 7, "prereq": ["state_program"], "focuses": [
        ("continuous_diplomacy", "diplomacy", 8, PP()),
    ]},
    {"x": 7, "y0": 2, "prereq": ["continuous_diplomacy"], "focuses": [
        ("belgian_guarantee", "diplomacy", 10, PP(40)),
        ("belgian_staff_talks", "diplomacy", 10, PP()),
        ("belgian_alliance", "diplomacy", 12, [("stab", 0.03), ("flag", "postern_fra_belgian_path"), ("tags_event", [("BEL", "postern_belgium.51")])]),
    ]},
    {"x": 8, "y0": 2, "prereq": ["continuous_diplomacy"], "focuses": [
        ("british_entente", "diplomacy", 10, PP(40)),
        ("london_staff_talks", "diplomacy", 10, PP()),
        ("entente_commitment", "diplomacy", 12, [("stab", 0.03), ("flag", "postern_fra_entente_path"), ("tags_event", [("ENG", "postern_britain.55")])]),
    ]},
    {"x": 9, "y0": 2, "prereq": ["continuous_diplomacy"], "focuses": [
        ("german_deterrence", "diplomacy", 10, PP(40)),
        ("rhine_ultimatum_prep", "diplomacy", 10, [("war", 0.03)]),
        ("rhine_guarantees", "diplomacy", 12, [("stab", 0.03), ("flag", "postern_fra_rhine_path")]),
    ]},
    {"x": 10, "prereq": ["preventive_strike_rhine"], "focuses": [
        ("rhine_offensive_plan", "military", 12, [("war", 0.05)]),
        ("saar_occupation", "military", 12, [("war", 0.05), ("flag", "postern_fra_saar_path")]),
        ("ruhr_occupation", "military", 12, [("war", 0.05)]),
        ("rhine_frontier", "unrest", 14, [("flag", "postern_fra_final_path"), ("war", 0.08), ("stab", 0.03)]),
    ]},
]
print("FRA focuses:", G.write_tree("FRA", fra_branches, target=74)[0])

fra_events = [
    intro(1, "Франция 1936 года", "France in 1936",
          "Третья республика стоит за линией Мажино, но спор о Германии расколол страну: ждать, сдерживать или ударить первой.",
          "The Third Republic stands behind the Maginot Line, but the argument over Germany splits the country: wait, deter, or strike first.",
          [("Следить за Рейном", "Watch the Rhine", [("pp", 25)]), ("Следить за Парижем", "Watch Paris", [("stab", 0.02)])], None),
]
fra_events += G.pulse_list("FRA", [
    ("линия Мажино", "the Maginot Line"), ("колониальные войска", "colonial troops"),
    ("франк и бюджет", "the franc and the budget"), ("Рейх и Рейн", "the Reich and the Rhine"),
    ("авиационный паритет", "air parity"), ("рабочее движение", "the labour movement"),
    ("британские гарантии", "British guarantees"),
], start_n=2)
fra_events += [
    reaction(50, "Берлин просит пересмотра репараций", "Berlin Asks for Reparations Revision",
             "Германия требует переговоров о репарациях. Париж должен решить, чем отвечать: уступками или твёрдостью.",
             "Germany asks for reparations negotiations. Paris must decide: concessions or firmness."),
    reaction(51, "Рейнская зона нарушена", "The Rhineland Violated",
             "Немецкие войска вошли в демилитаризованную зону. Французский истеблишмент в ярости, генералы требуют ответа.",
             "German troops have entered the demilitarised zone. The French establishment is furious; generals demand action."),
    reaction(52, "Версаль отменён Берлином", "Versailles Torn Up by Berlin",
             "Берлин объявил Версальский договор недействительным. Франция созывает совещание по безопасности.",
             "Berlin has declared the Versailles Treaty void. France convenes a security conference."),
    reaction(53, "Саарский вопрос", "The Saar Question",
             "Берлин претендует на Саарский мандат. Париж отвечает, что мандат действует до срока Лиги Наций.",
             "Berlin claims the Saar mandate. Paris replies that the mandate runs its League term."),
    reaction(54, "Эльзасский вопрос", "The Alsace Question",
             "Германские заявления по Эльзасу вызывают гнев в Париже: Эльзас — французский, и точка.",
             "German claims on Alsace anger Paris: Alsace is French, full stop."),
    reaction(55, "Колониальные притязания Берлина", "Berlin's Colonial Claims",
             "Германия требует колонии. Франция не намерена делиться империей.",
             "Germany demands colonies. France will not share its empire."),
    reaction(56, "Лондон предлагает Антанту", "London Proposes an Entente",
             "Британия предлагает укрепить сотрудничество. Париж приветствует, но хочет твёрдых обязательств.",
             "Britain proposes closer cooperation. Paris welcomes it but wants firm commitments."),
    {"n": 60, "title_ru": "Превентивный удар через Рейн", "title_en": "The Preventive Strike across the Rhine",
     "desc_ru": "Французские армии переходят Рейн, чтобы упредить германский реванш. Операция начинается: Саар и Рур — первые цели.",
     "desc_en": "French armies cross the Rhine to pre-empt German revanchism. The operation begins: the Saar and the Ruhr are the first targets.",
     "triggered_only": True,
     "options": [("Через Рейн!", "Across the Rhine!", [("war", 0.10)])]},
    {"n": 61, "title_ru": "Продление линии Мажино", "title_en": "Extending the Maginot Line",
     "desc_ru": "Инженеры предлагают замкнуть линию укреплений до моря через Бельгию. Стоимость огромна, но безопасность бесценна.",
     "desc_en": "Engineers propose closing the fortification line to the sea through Belgium. The cost is huge, but safety is priceless.",
     "triggered_only": True,
     "options": [("Замкнуть линию", "Close the line", [("pp", -30), ("stab", 0.04)]),
                 ("Только модернизация", "Modernise only", [("pp", 20)])]},
]
print("FRA events:", G.write_events("FRA", fra_events))

fra_decisions = [
    ("maginot_inspection", "Инспекция Мажино", "Maginot Inspection", 40, 1, "has_completed_focus = OP_FRA_maginot_line", False),
    ("rhine_ultimatum", "Рейнский ультиматум", "Rhine Ultimatum", 60, 2, "has_completed_focus = OP_FRA_rhine_ultimatum_prep", True),
    ("colonial_recruitment", "Колониальный набор", "Colonial Recruitment", 40, 2, "has_completed_focus = OP_FRA_colonial_troops_program", False),
    ("franc_devaluation", "Девальвация франка", "Franc Devaluation", 50, 0, "has_completed_focus = OP_FRA_franc_stabilization", True),
    ("strike_breaking", "Переговоры с забастовщиками", "Talks with Strikers", 40, 1, "has_completed_focus = OP_FRA_union_mobilization", False),
    ("london_visit", "Визит в Лондон", "Visit to London", 40, 0, "has_completed_focus = OP_FRA_british_entente", False),
    ("verdict_on_germany", "Вердикт по Германии", "Verdict on Germany", 60, 2, "has_completed_focus = OP_FRA_german_deterrence", False),
    ("general_staff_council", "Совет генштаба", "General Staff Council", 40, 3, "has_completed_focus = OP_FRA_army_reform", False),
    ("parade_in_paris", "Парад в Париже", "Parade in Paris", 30, 1, None, False),
    ("empire_census", "Перепись империи", "Empire Census", 40, 3, "has_completed_focus = OP_FRA_empire_resources", False),
]
print("FRA decisions:", G.write_decisions("FRA", fra_decisions))
print("FRA extra ideas:", G.write_extra_ideas("FRA", [
    ("maginot_extension", "restriction", "stability_factor = 0.03", 300,
     "Продление линии Мажино", "Maginot Extension",
     "Укрепления тянутся к морю, закрывая брешь для германского обхода.", "Fortifications reach the sea, closing the gap for a German bypass."),
    ("revanche_movement", "unrest", "war_support_factor = 0.03", 300,
     "Движение реванша", "Revanche Movement",
     "«Хватит ждать» — лозунг тех, кто хочет ударить по Германии первой.", "\"No more waiting\" — the slogan of those who want to strike Germany first."),
]))
print("FRA extra characters:", G.write_extra_characters("FRA", [
    ("lucien_charvet", "advisor", None, "male", "Люсьен Шарве", "Lucien Charvet",
     "Дипломат, специалист по германским делам.", "A diplomat specialising in German affairs."),
    ("suzanne_lacore", "advisor", None, "female", "Сюзанна Лакор", "Suzanne Lacore",
     "Социалистка, защитница детства и образования.", "A socialist champion of childhood and education."),
    ("marcelin_albert", "leader", "moderatism", "male", "Марселен Альбер", "Marcelin Albert",
     "Умиротворитель, кандидат центристов.", "An appeaser, the centrists' candidate."),
    ("georges_bidault_jr", "leader", "centrism", "male", "Жорж Бидо-младший", "Georges Bidault Jr.",
     "Христианский демократ, связной с Лондоном.", "A Christian democrat, the link to London."),
])[0])

# ============================================================ BRITAIN (68)
G.NAME_OVERRIDES.update({
    "empire_state": ("Британская империя", "The British Empire"),
    "succession_year": ("Год преемственности", "The Succession Year"),
    "empire_in_arms": ("Империя в оружии", "Empire in Arms"),
    "empire_at_war": ("Империя в состоянии войны", "Empire at War"),
    "stability_government": ("Правительство стабильности", "Government of Stability"),
    "labour_government": ("Правительство лейбористов", "Labour Government"),
    "radar_chain": ("Цепь радаров", "The Radar Chain"),
})
eng_branches = [
    {"x": 2, "focuses": [
        ("empire_state", "politics", 10, PP(40)),
        ("succession_year", "politics", 10, [("idea", "OP_ENG_succession_calm")]),
        ("london_government", "politics", 10, [("stab", 0.03)]),
        ("sterling_system", "economy", 10, PP(40)),
        ("dominion_links", "diplomacy", 10, PP(40)),
        ("german_question", "diplomacy", 10, PP(40)),
        ("state_program", "politics", 10, [("stab", 0.03)]),
    ]},
    {"x": 0, "prereq": ["state_program"], "mutex": ["imperial_defense_program", "labour_unity"], "focuses": [
        ("national_government", "politics", 8, PP()),
        ("conservative_stability", "politics", 8, [("stab", 0.04)]),
        ("appeasement_diplomacy", "diplomacy", 8, PP(40)),
        ("colonial_offer_policy", "diplomacy", 8, PP()),
        ("naval_limitation_talks", "diplomacy", 8, PP(40)),
        ("dominion_consultation", "diplomacy", 7, [("stab", 0.02)]),
        ("treasury_caution", "economy", 8, PP()),
        ("stability_government_prep", "politics", 8, [("stab", 0.03)]),
        ("stability_government", "politics", 12, [("flag", "postern_eng_continuity_path"), ("stab", 0.04)]),
    ]},
    {"x": 1, "prereq": ["state_program"], "mutex": ["national_government", "labour_unity"], "focuses": [
        ("imperial_defense_program", "military", 10, [("idea", "OP_ENG_imperial_defense")]),
        ("naval_rearmament", "military", 10, PP()),
        ("army_expansion", "military", 10, PP()),
        ("air_expansion", "military", 10, [("war", 0.03)]),
        ("imperial_reserves", "military", 8, PP(40)),
        ("dominion_contributions", "diplomacy", 8, PP()),
        ("empire_defense_plan", "military", 10, [("war", 0.04)]),
        ("empire_in_arms", "unrest", 12, [("flag", "postern_eng_rearmament_path"), ("war", 0.06)]),
    ]},
    {"x": 3, "prereq": ["state_program"], "mutex": ["national_government", "imperial_defense_program"], "focuses": [
        ("labour_unity", "politics", 8, PP()),
        ("social_reform_program", "reform", 8, [("stab", 0.03)]),
        ("anti_fascist_front", "unrest", 8, PP(40)),
        ("public_ownership", "economy", 8, PP()),
        ("workers_welfare", "reform", 7, [("stab", 0.02)]),
        ("labour_government_prep", "politics", 8, PP()),
        ("democratic_renewal", "reform", 8, [("stab", 0.03)]),
        ("labour_government", "politics", 12, [("flag", "postern_eng_labour_path"), ("politics", "democratic", "yes")]),
    ]},
    {"x": 4, "prereq": ["state_program"], "focuses": [
        ("sterling_bloc", "economy", 8, PP()),
        ("imperial_trade", "economy", 8, PP()),
        ("shipbuilding_recovery", "economy", 10, PP()),
        ("coal_industry_reform", "economy", 8, [("stab", 0.02)]),
        ("motor_industry", "economy", 8, PP(40)),
        ("war_economy_plan", "economy", 12, [("war", 0.04)]),
        ("economic_mobilization", "economy", 12, [("war", 0.05)]),
    ]},
    {"x": 5, "prereq": ["state_program"], "focuses": [
        ("territorial_army", "military", 10, PP()),
        ("expeditionary_force", "military", 10, PP()),
        ("mechanization_program", "military", 10, [("war", 0.03)]),
        ("artillery_program", "military", 10, PP()),
        ("garrison_reinforcement", "military", 8, PP(40)),
        ("anti_air_defense", "military", 10, [("stab", 0.02)]),
        ("continental_commitment", "diplomacy", 10, [("war", 0.03), ("flag", "postern_eng_continental_path")]),
    ]},
    {"x": 6, "prereq": ["state_program"], "focuses": [
        ("radar_chain", "military", 10, [("war", 0.03)]),
        ("fighter_squadrons", "military", 10, PP()),
        ("bomber_command", "military", 10, [("war", 0.03)]),
        ("coastal_command", "military", 8, PP(40)),
        ("air_defense_of_britain", "military", 12, [("stab", 0.03), ("flag", "postern_eng_air_path")]),
    ]},
    {"x": 7, "prereq": ["state_program"], "focuses": [
        ("home_fleet", "military", 10, PP()),
        ("mediterranean_fleet", "military", 10, PP()),
        ("far_east_fleet", "military", 10, [("war", 0.03)]),
        ("convoy_system", "military", 10, PP()),
    ]},
    {"x": 8, "prereq": ["state_program"], "focuses": [
        ("imperial_diplomacy", "diplomacy", 8, PP()),
    ]},
    {"x": 8, "y0": 2, "prereq": ["imperial_diplomacy"], "focuses": [
        ("german_negotiation", "diplomacy", 10, PP(40)),
        ("colonial_offer", "diplomacy", 10, PP()),
        ("naval_agreement", "diplomacy", 12, [("stab", 0.03), ("flag", "postern_eng_naval_deal_path")]),
    ]},
    {"x": 9, "y0": 2, "prereq": ["imperial_diplomacy"], "focuses": [
        ("entente_talks", "diplomacy", 10, PP(40)),
        ("entente_commitment", "diplomacy", 12, [("stab", 0.03), ("flag", "postern_eng_entente_path"), ("tags_event", [("FRA", "postern_france.56")])]),
    ]},
    {"x": 10, "y0": 2, "prereq": ["imperial_diplomacy"], "focuses": [
        ("mediterranean_crisis", "diplomacy", 10, [("war", 0.03), ("event", "postern_britain.61")]),
        ("italian_negotiation", "diplomacy", 10, PP()),
    ]},
    {"x": 11, "y0": 2, "prereq": ["imperial_diplomacy"], "focuses": [
        ("dominion_conference", "diplomacy", 10, PP(40)),
        ("dominion_unity", "diplomacy", 12, [("stab", 0.03), ("flag", "postern_eng_dominion_path")]),
    ]},
    {"x": 12, "prereq": ["empire_in_arms"], "focuses": [
        ("imperial_war_plan", "military", 12, [("war", 0.05)]),
        ("continental_expedition", "military", 12, [("war", 0.05)]),
        ("empire_at_war", "unrest", 14, [("flag", "postern_eng_war_path"), ("war", 0.08)]),
    ]},
]
print("ENG focuses:", G.write_tree("ENG", eng_branches, target=68)[0])

eng_events = [
    intro(1, "Британия 1936 года: империя и преемственность", "Britain 1936: Empire and Succession",
          "Британская империя огромна, но обязательства растут. Год начался с тревоги о преемственности трона.",
          "The British Empire is vast, its commitments mounting. The year began with anxiety over the succession to the throne.",
          [("Следить за троном", "Watch the throne", [("stab", 0.02)]), ("Следить за империей", "Watch the empire", [("pp", 25)])], None),
]
eng_events += G.pulse_list("ENG", [
    ("доминионы и имперская оборона", "the dominions and imperial defence"),
    ("фунт стерлингов", "the pound sterling"), ("Мальта и Гибралтар", "Malta and Gibraltar"),
    ("ирландский вопрос", "the Irish question"), ("Палестина и мандаты", "Palestine and the mandates"),
    ("радар и истребители", "radar and fighters"), ("угольные шахты", "the coal mines"),
], start_n=2)
eng_events += [
    reaction(50, "Берлин завершает репарации", "Berlin Ends Reparations",
             "Германия объявила репарации завершёнными. Лондон взвешивает ответ: возмущение или расчёт.",
             "Germany has declared reparations finished. London weighs its reply: outrage or calculation.", "Отметить нарушение", "Note the breach"),
    reaction(51, "Версаль отменён", "Versailles Torn Up",
             "Берлин расторг Версальский договор в одностороннем порядке. Кабинет обсуждает последствия.",
             "Berlin has unilaterally torn up the Versailles Treaty. The cabinet discusses the consequences.", "Созвать кабинет", "Summon the cabinet"),
    reaction(52, "Торговый договор с Берлином", "Trade Treaty with Berlin",
             "Германия предлагает торговый договор. Бизнес за, Франция против — Лондон ищет баланс.",
             "Germany proposes a trade treaty. Business is for, France against — London seeks balance.", "Изучить условия", "Study the terms"),
    reaction(53, "Германские колониальные требования", "German Colonial Demands",
             "Берлин требует мандатов. Имперские интересы требуют ответа.",
             "Berlin demands mandates. Imperial interests demand a reply.", "Отклонить требования", "Reject the demands"),
    reaction(54, "Кризис в Средиземноморье: Рим бросает вызов", "Mediterranean Crisis: Rome Challenges",
             "Итальянский флот и заявления о Mare Nostrum тревожат Лондон: Мальта и Суэц в опасности.",
             "The Italian fleet and Mare Nostrum claims alarm London: Malta and Suez are at risk.", "Усилить Средиземноморский флот", "Reinforce the Mediterranean Fleet"),
    reaction(55, "Париж предлагает Антанту", "Paris Proposes an Entente",
             "Франция ищет твёрдых обязательств Британии. Лондон приветствует, но осторожен.",
             "France seeks firm British commitments. London welcomes them but is cautious.", "Начать переговоры", "Open talks"),
    {"n": 60, "title_ru": "Смерть короля", "title_en": "The Death of the King",
     "desc_ru": "Георг V умер. Страна в трауре, трон переходит к Эдварду VIII. Преемственность должна пройти спокойно — от этого зависит стабильность года.",
     "desc_en": "George V has died. The country mourns; the throne passes to Edward VIII. A smooth succession will steady the year.",
     "triggered_only": True,
     "options": [("Провозгласить Эдварда VIII", "Proclaim Edward VIII", [("stab", 0.04)]),
                 ("Конституционная тревога", "Constitutional anxiety", [("pp", 20), ("stab", -0.02)])]},
    {"n": 61, "title_ru": "Средиземноморский кризис", "title_en": "The Mediterranean Crisis",
     "desc_ru": "Итальянские приготовления в Средиземном море заставляют Лондон стягивать флот к Мальте и Александрии.",
     "desc_en": "Italian preparations in the Mediterranean force London to concentrate the fleet at Malta and Alexandria.",
     "triggered_only": True,
     "options": [("Стянуть флот", "Concentrate the fleet", [("war", 0.04)]),
                 ("Дипломатическая нота", "A diplomatic note", [("pp", 25)])]},
]
print("ENG events:", G.write_events("ENG", eng_events))

eng_decisions = [
    ("imperial_conference", "Имперская конференция", "Imperial Conference", 50, 0, "has_completed_focus = OP_ENG_dominion_conference", False),
    ("radar_budget", "Радарный бюджет", "Radar Budget", 60, 2, "has_completed_focus = OP_ENG_radar_chain", False),
    ("colonial_offer_response", "Ответ по колониям", "Colonial Offer Response", 50, 1, "has_completed_focus = OP_ENG_colonial_offer", True),
    ("irish_talks", "Ирландские переговоры", "Irish Talks", 40, 1, None, False),
    ("mandate_review", "Ревизия мандатов", "Mandate Review", 40, 3, "has_completed_focus = OP_ENG_empire_state", False),
    ("fleet_review", "Смотр флота", "Fleet Review", 40, 2, "has_completed_focus = OP_ENG_home_fleet", False),
    ("appeasement_visit", "Визит умиротворения", "Visit of Appeasement", 50, 0, "has_completed_focus = OP_ENG_appeasement_diplomacy", False),
    ("labour_congress", "Конгресс лейбористов", "Labour Congress", 40, 3, "has_completed_focus = OP_ENG_labour_unity", False),
    ("succession_address", "Тронная речь", "Throne Speech", 30, 1, "has_completed_focus = OP_ENG_succession_year", True),
]
print("ENG decisions:", G.write_decisions("ENG", eng_decisions))
print("ENG extra ideas:", G.write_extra_ideas("ENG", [
    ("imperial_defense", "military", "war_support_factor = 0.03", 300,
     "Имперская оборона", "Imperial Defence",
     "Флоты, гарнизоны и доминионы приводятся к готовности.", "Fleets, garrisons and dominions are brought to readiness."),
    ("succession_calm", "politics", "stability_factor = 0.03", 200,
     "Спокойная преемственность", "Calm Succession",
     "Смена монарха проходит без потрясений институтов.", "The change of monarch passes without institutional shock."),
]))
print("ENG extra characters:", G.write_extra_characters("ENG", [
    ("agnes_bridgman", "advisor", None, "female", "Агнес Бриджман", "Agnes Bridgman",
     "Специалист по имперским финансам.", "A specialist in imperial finance."),
    ("graham_pollitt", "leader", "liberalism", "male", "Грэм Поллитт", "Graham Pollitt",
     "Либеральный реформатор, голос свободной торговли.", "A liberal reformer, voice of free trade."),
    ("walter_monckton_jr", "leader", "centrism", "male", "Уолтер Монктон-мл.", "Walter Monckton Jr.",
     "Придворный юрист и посредник.", "A court lawyer and intermediary."),
])[0])

# ============================================================ ITALY (64)
G.NAME_OVERRIDES.update({
    "fascist_state": ("Фашистское государство", "The Fascist State"),
    "duce_government": ("Правительство дуче", "The Duce's Government"),
    "mare_nostrum": ("Маре Нострум", "Mare Nostrum"),
    "mare_nostrum_empire": ("Империя Маре Нострум", "Mare Nostrum Empire"),
    "adriatic_dominion": ("Адриатическое владычество", "Adriatic Dominion"),
    "king_and_duce": ("Король и дуче", "King and Duce"),
    "axis_agreement": ("Соглашение Оси", "The Axis Agreement"),
})
ita_branches = [
    {"x": 2, "focuses": [
        ("fascist_state", "politics", 10, PP(40)),
        ("duce_government", "politics", 10, [("stab", 0.03)]),
        ("blackshirts_integration", "military", 10, [("war", 0.03)]),
        ("imperial_ambition", "diplomacy", 10, PP(40)),
        ("corporative_state", "economy", 10, PP(40)),
        ("state_program", "politics", 10, [("stab", 0.03)]),
    ]},
    {"x": 0, "prereq": ["state_program"], "mutex": ["mediterranean_program", "crown_and_duce"], "focuses": [
        ("adriatic_program", "diplomacy", 10, [("idea", "OP_ITA_adriatic_program")]),
        ("dalmatian_claims", "diplomacy", 10, PP()),
        ("albania_control", "diplomacy", 10, PP()),
        ("yugoslav_pressure", "diplomacy", 10, [("war", 0.03)]),
        ("adriatic_fleet_prep", "military", 10, PP()),
        ("corfu_demand", "diplomacy", 8, PP(40)),
        ("adriatic_offensive_prep", "military", 10, [("war", 0.04)]),
        ("trieste_expansion", "economy", 8, PP(40)),
        ("adriatic_dominion", "unrest", 12, [("flag", "postern_ita_adriatic_path"), ("war", 0.06), ("tags_event", [("YUG", "postern_yugoslavia.50")])]),
    ]},
    {"x": 1, "prereq": ["state_program"], "mutex": ["adriatic_program", "crown_and_duce"], "focuses": [
        ("mediterranean_program", "diplomacy", 10, [("idea", "OP_ITA_mediterranean_fleet")]),
        ("libyan_buildup", "military", 10, PP()),
        ("ethiopian_question", "diplomacy", 10, PP()),
        ("egypt_pressure", "diplomacy", 10, [("war", 0.03)]),
        ("suez_threat", "military", 10, PP()),
        ("malta_targeting", "military", 10, [("war", 0.04)]),
        ("tunisian_claims", "diplomacy", 8, PP(40)),
        ("mare_nostrum", "unrest", 10, [("event", "postern_italy.50"), ("war", 0.04)]),
        ("med_fleet_mobilization", "military", 10, PP()),
        ("mare_nostrum_empire", "unrest", 12, [("flag", "postern_ita_med_path"), ("war", 0.06), ("tags_event", [("ENG", "postern_britain.54")])]),
    ]},
    {"x": 3, "prereq": ["state_program"], "mutex": ["adriatic_program", "mediterranean_program"], "focuses": [
        ("crown_and_duce", "politics", 8, PP()),
        ("royal_court", "politics", 8, [("stab", 0.03)]),
        ("duce_king_balance", "politics", 8, PP(40)),
        ("conservative_turn", "politics", 8, [("stab", 0.03)]),
        ("silent_revolution", "unrest", 8, PP(40)),
        ("anti_revolutionary_guard", "military", 8, [("war", 0.03)]),
        ("concordat_order", "reform", 8, [("stab", 0.02)]),
        ("king_and_duce", "unrest", 12, [("politics", "neutrality", "no"), ("flag", "postern_ita_monarchist_path"), ("stab", 0.03)]),
    ]},
    {"x": 4, "prereq": ["state_program"], "focuses": [
        ("autarky_program", "economy", 10, [("stab", 0.03)]),
        ("industrialization_drive", "economy", 10, PP()),
        ("synthetic_fuel_program", "economy", 10, PP()),
        ("shipbuilding_program", "economy", 10, PP()),
        ("war_economy_preparation", "economy", 10, [("war", 0.04)]),
        ("colonial_economy_program", "economy", 8, PP(40)),
        ("economic_mobilization", "economy", 12, [("war", 0.05)]),
    ]},
    {"x": 5, "prereq": ["state_program"], "focuses": [
        ("army_modernization", "military", 10, PP()),
        ("blackshirt_legions", "military", 10, [("war", 0.03)]),
        ("mountain_troops_program", "military", 8, PP(40)),
        ("motorization_program", "military", 10, PP()),
        ("colonial_divisions_program", "military", 10, PP()),
        ("balkan_front_prep", "military", 10, [("war", 0.04)]),
    ]},
    {"x": 6, "prereq": ["state_program"], "focuses": [
        ("battle_fleet_program", "military", 12, [("war", 0.04)]),
        ("submarine_fleet", "military", 10, PP()),
        ("convoy_raiders", "military", 10, PP()),
        ("mare_nostrum_fleet", "military", 12, [("war", 0.05), ("flag", "postern_ita_navy_path")]),
    ]},
    {"x": 7, "prereq": ["state_program"], "focuses": [
        ("air_force_expansion", "military", 10, PP()),
        ("bomber_force", "military", 10, [("war", 0.03)]),
        ("fighter_program", "military", 10, PP()),
        ("desert_air_command", "military", 10, PP()),
    ]},
    {"x": 8, "prereq": ["state_program"], "focuses": [
        ("roman_diplomacy", "diplomacy", 8, PP()),
    ]},
    {"x": 8, "y0": 2, "prereq": ["roman_diplomacy"], "focuses": [
        ("french_rivalry", "diplomacy", 10, PP(40)),
        ("alpine_front", "military", 10, [("war", 0.03), ("flag", "postern_ita_alpine_path")]),
    ]},
    {"x": 9, "y0": 2, "prereq": ["roman_diplomacy"], "focuses": [
        ("german_rapprochement", "diplomacy", 10, PP(40)),
        ("axis_agreement", "diplomacy", 12, [("stab", 0.03), ("flag", "postern_ita_axis_path")]),
    ]},
    {"x": 10, "y0": 2, "prereq": ["roman_diplomacy"], "focuses": [
        ("turkish_talks", "diplomacy", 10, PP(40)),
        ("aegean_agreement", "diplomacy", 12, [("stab", 0.02), ("flag", "postern_ita_turkish_path"), ("tags_event", [("TUR", "postern_turkey.51")])]),
    ]},
    {"x": 11, "prereq": ["mare_nostrum_empire"], "focuses": [
        ("imperial_war_plan", "military", 12, [("war", 0.05)]),
        ("balkan_invasion_prep", "military", 12, [("war", 0.05), ("event", "postern_italy.51")]),
        ("empire_war", "unrest", 14, [("flag", "postern_ita_final_path"), ("war", 0.08)]),
    ]},
]
print("ITA focuses:", G.write_tree("ITA", ita_branches, target=64)[0])

ita_events = [
    intro(1, "Италия 1936 года: империя или Адриатика", "Italy 1936: Empire or the Adriatic",
          "Фашистская Италия выбирает направление экспансии: Адриатика и Балканы или Средиземное море и колонии. Король и дуче наблюдают друг за другом.",
          "Fascist Italy chooses its direction of expansion: the Adriatic and the Balkans, or the Mediterranean and colonies. King and Duce watch each other.",
          [("Следить за Римом и Лондоном", "Watch Rome and London", [("pp", 25)]), ("Следить за Тираной и Белградом", "Watch Tirana and Belgrade", [("war", 0.03)])], None),
]
ita_events += G.pulse_list("ITA", [
    ("Албания", "Albania"), ("Ливия", "Libya"), ("Эфиопия", "Ethiopia"), ("Далмация", "Dalmatia"),
    ("Средиземное море", "the Mediterranean"), ("автаркия", "autarky"),
    ("чёрные рубашки", "the Blackshirts"), ("корпорации", "the corporations"),
    ("греческий вопрос", "the Greek question"), ("турецкий баланс", "the Turkish balance"),
], start_n=2)
ita_events += [
    {"n": 50, "title_ru": "Маре Нострум провозглашено", "title_en": "Mare Nostrum Proclaimed",
     "desc_ru": "Пропаганда провозглашает Средиземное море итальянским озером. Лондон и Париж отвечают нотами протеста.",
     "desc_en": "Propaganda proclaims the Mediterranean an Italian lake. London and Paris reply with protest notes.",
     "triggered_only": True,
     "options": [("Подтвердить притязания", "Assert the claims", [("war", 0.05)])]},
    {"n": 51, "title_ru": "Подготовка балканского вторжения", "title_en": "Preparing the Balkan Invasion",
     "desc_ru": "Генеральный штаб готовит балканский фронт: Албания, Далмация и греческая граница — зоны итальянских интересов.",
     "desc_en": "The general staff prepares the Balkan front: Albania, Dalmatia and the Greek border are zones of Italian interest.",
     "triggered_only": True,
     "options": [("Продолжить приготовления", "Continue preparations", [("war", 0.04)])]},
    reaction(53, "Вена ищет сближения", "Vienna Seeks Closer Ties",
             "Австрия предлагает Риму дунайское сотрудничество. Рим заинтересован, но осторожен.",
             "Austria proposes Danube cooperation to Rome. Rome is interested but cautious."),
    {"n": 52, "title_ru": "Адриатический инцидент", "title_en": "The Adriatic Incident",
     "desc_ru": "Инцидент у далматинского берега накаляет отношения с Белградом. Рим требует извинений и уступок.",
     "desc_en": "An incident off the Dalmatian coast heats relations with Belgrade. Rome demands apologies and concessions.",
     "triggered_only": True,
     "options": [("Требовать уступок", "Demand concessions", [("war", 0.04)]), ("Сгладить инцидент", "Smooth the incident over", [("pp", 25)])]},
]
print("ITA events:", G.write_events("ITA", ita_events))

ita_decisions = [
    ("duce_audience", "Аудиенция у дуче", "Audience with the Duce", 40, 0, "has_completed_focus = OP_ITA_duce_government", False),
    ("royal_court_visit", "Визит ко двору", "Visit to the Court", 40, 1, "has_completed_focus = OP_ITA_royal_court", False),
    ("albania_pressure", "Давление на Албанию", "Pressure on Albania", 50, 2, "has_completed_focus = OP_ITA_albania_control", False),
    ("libya_buildup_order", "Усиление Ливии", "Libya Build-up Order", 50, 2, "has_completed_focus = OP_ITA_libyan_buildup", False),
    ("grain_battle_order", "Приказ о «битве за зерно»", "Grain Battle Order", 40, 3, "has_completed_focus = OP_ITA_autarky_program", False),
    ("fleet_review_rome", "Смотр флота в Риме", "Fleet Review in Rome", 40, 1, None, False),
    ("axis_envoy", "Посланник к Оси", "Envoy to the Axis", 40, 0, "has_completed_focus = OP_ITA_german_rapprochement", False),
    ("turkish_envoy", "Посланник в Анкару", "Envoy to Ankara", 40, 0, "has_completed_focus = OP_ITA_turkish_talks", False),
    ("blackshirt_parade", "Парад чёрных рубашек", "Blackshirt Parade", 30, 2, "has_completed_focus = OP_ITA_blackshirt_legions", False),
]
print("ITA decisions:", G.write_decisions("ITA", ita_decisions))
print("ITA extra ideas:", G.write_extra_ideas("ITA", [
    ("adriatic_program", "diplomacy", "war_support_factor = 0.03", 300,
     "Адриатическая программа", "Adriatic Programme",
     "Далмация, Албания и балканские берега — в сфере Рима.", "Dalmatia, Albania and the Balkan shores lie in Rome's sphere."),
    ("mediterranean_fleet", "military", "war_support_factor = 0.03", 300,
     "Средиземноморский флот", "Mediterranean Fleet",
     "Флот готов оспорить британское владычество на море.", "The fleet is ready to contest British mastery at sea."),
]))
print("ITA extra characters:", G.write_extra_characters("ITA", [
    ("emilio_de_bono_jr", "advisor", None, "male", "Эмилио Де Боно-мл.", "Emilio De Bono Jr.",
     "Колониальный администратор, эксперт по Ливии.", "A colonial administrator, an expert on Libya."),
    ("margherita_sarrocchi", "advisor", None, "female", "Маргарита Саррокки", "Margherita Sarrocchi",
     "Корпоративист, специалист по труду.", "A corporativist, a labour specialist."),
    ("dino_grandi_jr", "leader", "conservatism", "male", "Дино Гранди-мл.", "Dino Grandi Jr.",
     "Консервативный фашист, друг двора.", "A conservative fascist, friend of the court."),
])[0])
