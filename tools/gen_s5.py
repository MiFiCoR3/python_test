#!/usr/bin/env python3
"""S5: Russia content (focus tree 92, events, decisions, +3 ideas, +4 characters)."""
import genlib as G

TAG = "RUS"
G.NAME_OVERRIDES.update({
    "constitutional_manifest": ("Конституционный манифест", "Constitutional Manifesto"),
    "alexei_court": ("Двор Алексея II", "Alexei II's Court"),
    "three_cliques_balance": ("Баланс трёх клик", "Balance of Three Cliques"),
    "imperial_army": ("Императорская армия", "Imperial Army"),
    "galician_question": ("Галицийский вопрос", "The Galician Question"),
    "state_program": ("Государственная программа", "State Programme"),
    "sergei_camarilla": ("Камарилья Волкова", "Volkov's Camarilla"),
    "camarilla_regime": ("Режим камарильи", "Camarilla Regime"),
    "reform_circle": ("Реформаторский кружок", "Reform Circle"),
    "constitutional_empire": ("Конституционная империя", "Constitutional Empire"),
    "holy_synod": ("Святейший синод", "Holy Synod"),
    "throne_and_altar": ("Трон и алтарь", "Throne and Altar"),
    "march_on_warsaw": ("Поход на Варшаву", "March on Warsaw"),
    "seizure_of_straits": ("Захват Проливов", "Seizure of the Straits"),
    "chinese_eastern_railway": ("Китайско-Восточная железная дорога", "Chinese Eastern Railway"),
    "empire_of_three_seas": ("Империя трёх морей", "Empire of the Three Seas"),
    "imperial_consolidation": ("Имперская консолидация", "Imperial Consolidation"),
})

PP = lambda n=50: [("pp", n)]
branches = [
    {"x": 2, "focuses": [
        ("constitutional_manifest", "reform", 10, PP(40)),
        ("alexei_court", "politics", 10, [("stab", 0.03)]),
        ("three_cliques_balance", "politics", 10, PP(40)),
        ("imperial_army", "military", 10, [("war", 0.03)]),
        ("galician_question", "diplomacy", 10, PP(40)),
        ("state_program", "politics", 10, [("stab", 0.03)]),
    ]},
    {"x": 0, "prereq": ["state_program"], "mutex": ["reform_circle", "holy_synod"], "focuses": [
        ("sergei_camarilla", "politics", 8, PP()),
        ("court_intrigue", "unrest", 8, PP(40)),
        ("imperial_guard_loyalty", "military", 8, [("war", 0.03)]),
        ("camarilla_dominance", "politics", 8, [("stab", 0.03)]),
        ("court_press", "unrest", 7, PP(40)),
        ("palace_economy", "economy", 8, PP()),
        ("guard_officers_pact", "military", 8, [("stab", 0.03)]),
        ("camarilla_regime", "unrest", 12, [("politics", "neutrality", "no"), ("flag", "postern_rus_camarilla_path"), ("event", "postern_russia.52")]),
    ]},
    {"x": 1, "prereq": ["state_program"], "mutex": ["sergei_camarilla", "holy_synod"], "focuses": [
        ("reform_circle", "reform", 8, PP()),
        ("zemstvo_expansion", "reform", 8, [("stab", 0.03)]),
        ("judicial_reform", "reform", 8, PP(40)),
        ("press_freedoms", "reform", 7, [("stab", 0.02)]),
        ("university_autonomy", "reform", 8, PP(40)),
        ("duma_strengthening", "politics", 8, [("stab", 0.03)]),
        ("constitutional_deepening", "reform", 10, PP()),
        ("constitutional_empire", "reform", 12, [("politics", "democratic", "yes"), ("flag", "postern_rus_reform_path"), ("event", "postern_russia.53")]),
    ]},
    {"x": 3, "prereq": ["state_program"], "mutex": ["sergei_camarilla", "reform_circle"], "focuses": [
        ("holy_synod", "politics", 8, PP()),
        ("orthodox_patriarchate", "unrest", 8, [("stab", 0.03)]),
        ("church_and_throne", "politics", 8, PP(40)),
        ("old_traditions", "unrest", 7, [("stab", 0.03)]),
        ("monastic_lands", "economy", 8, PP(40)),
        ("pilgrims_movement", "unrest", 8, [("war", 0.03)]),
        ("synodal_discipline", "restriction", 8, [("stab", 0.02)]),
        ("throne_and_altar", "unrest", 12, [("politics", "neutrality", "no"), ("flag", "postern_rus_theocratic_path"), ("event", "postern_russia.54")]),
    ]},
    {"x": 4, "prereq": ["state_program"], "focuses": [
        ("polish_question", "diplomacy", 10, PP(40)),
        ("polish_border_pressure", "diplomacy", 10, PP()),
        ("wilno_ultimatum", "diplomacy", 10, [("war", 0.03)]),
        ("baltic_orientation", "diplomacy", 8, PP(40)),
        ("baltic_ultimatum", "diplomacy", 10, [("war", 0.03)]),
        ("baltic_annexation_prep", "military", 10, PP()),
        ("polish_campaign_prep", "military", 10, [("event", "postern_russia.56")]),
        ("western_offensive_plan", "military", 10, [("war", 0.04)]),
        ("polish_capitulation_target", "military", 10, [("war", 0.04)]),
        ("march_on_warsaw", "military", 12, [("flag", "postern_rus_west_path"), ("war", 0.08), ("tags_event", [("POL", "postern_poland.60")])]),
    ]},
    {"x": 5, "prereq": ["state_program"], "focuses": [
        ("straits_question", "diplomacy", 10, PP(40)),
        ("turkish_pressure", "diplomacy", 10, PP()),
        ("bosphorus_demands", "diplomacy", 10, [("war", 0.03)]),
        ("dardanelles_demands", "diplomacy", 10, PP()),
        ("straits_crisis", "diplomacy", 10, [("event", "postern_russia.50")]),
        ("black_sea_fleet_expansion", "military", 10, [("idea", "OP_RUS_black_sea_fleet")]),
        ("straits_ultimatum", "diplomacy", 10, [("war", 0.04)]),
        ("straits_conflict_prep", "military", 10, PP()),
        ("seizure_of_straits", "military", 12, [("flag", "postern_rus_straits_path"), ("war", 0.06), ("tags_event", [("TUR", "postern_turkey.50")])]),
        ("guard_of_straits", "military", 10, [("stab", 0.03)]),
    ]},
    {"x": 6, "prereq": ["state_program"], "focuses": [
        ("far_eastern_army", "military", 10, PP(40)),
        ("trans_siberian_expansion", "economy", 10, [("idea", "OP_RUS_trans_siberian_expansion")]),
        ("chinese_eastern_railway", "diplomacy", 10, PP()),
        ("mongolia_question", "diplomacy", 10, PP(40)),
        ("mongolian_ultimatum", "diplomacy", 10, [("war", 0.03)]),
        ("manchuria_claim", "diplomacy", 10, PP()),
        ("manchurian_crisis", "diplomacy", 10, [("event", "postern_russia.51")]),
        ("xinjiang_pressure", "diplomacy", 10, PP()),
        ("sinkiang_annexation_prep", "military", 10, [("war", 0.03)]),
        ("eastern_offensive_plan", "military", 10, [("war", 0.04)]),
        ("pacific_orientation", "navy" if False else "military", 10, PP()),
        ("eastern_path", "military", 12, [("flag", "postern_rus_east_path"), ("war", 0.06)]),
    ]},
    {"x": 7, "prereq": ["state_program"], "focuses": [
        ("grain_exports", "economy", 8, PP(40)),
        ("industrial_program", "economy", 10, PP()),
        ("transsiberian_freight", "economy", 8, [("stab", 0.02)]),
        ("oil_baku", "economy", 10, PP()),
        ("ukrainian_steel", "economy", 10, [("war", 0.03)]),
        ("siberian_resources", "economy", 10, PP()),
        ("land_reform", "economy", 8, [("stab", 0.03)]),
        ("cooperative_farming", "economy", 8, PP(40)),
        ("economic_mobilization", "economy", 12, [("war", 0.05)]),
    ]},
    {"x": 8, "prereq": ["state_program"], "focuses": [
        ("imperial_general_staff", "military", 10, [("idea", "OP_RUS_imperial_general_staff")]),
        ("western_districts", "military", 10, PP()),
        ("eastern_districts", "military", 10, PP()),
        ("artillery_program", "military", 10, [("war", 0.03)]),
        ("motorization", "military", 10, PP()),
        ("mountain_corps", "military", 8, PP(40)),
        ("finland_border", "military", 8, [("stab", 0.02)]),
        ("polish_front_prep", "military", 10, [("war", 0.04)]),
        ("baltic_front_prep", "military", 10, [("war", 0.04)]),
        ("straits_landing_prep", "military", 10, PP()),
        ("imperial_offensive", "military", 12, [("war", 0.05)]),
    ]},
    {"x": 9, "prereq": ["state_program"], "focuses": [
        ("baltic_fleet", "military", 8, PP(40)),
        ("black_sea_squadrons", "military", 10, PP()),
        ("icebreaker_fleet", "economy", 8, [("stab", 0.02)]),
        ("kronshtadt_fortress", "military", 10, [("stab", 0.03)]),
        ("pacific_squadron", "military", 10, PP()),
        ("blue_water_ambition", "military", 12, [("war", 0.05), ("flag", "postern_rus_navy_path")]),
    ]},
    {"x": 10, "prereq": ["march_on_warsaw"], "focuses": [
        ("imperial_consolidation", "politics", 12, [("stab", 0.04), ("event", "postern_russia.55")]),
        ("occupation_administration", "politics", 10, PP()),
        ("european_hegemony", "diplomacy", 12, [("war", 0.05)]),
        ("empire_of_three_seas", "unrest", 14, [("flag", "postern_rus_final_path"), ("war", 0.08), ("stab", 0.03)]),
    ]},
]

total, _ = G.write_tree(TAG, branches, target=92)
print("RUS focuses:", total)


def ev(n, tru, ten, dru, den, opts):
    return {"n": n, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "options": opts, "triggered_only": True}


events = [
    ev(1, "Российская империя 1936 года", "The Russian Empire in 1936",
       "Алексей II правит конституционной империей, где три придворные клики — камарилья Волкова, реформаторы и синод — тянут страну в разные стороны. Галиция и Буковина недавно присоединены, взгляд обращён на Польшу, Балтию, Проливы и восток.",
       "Alexei II rules a constitutional empire where three court cliques — Volkov's camarilla, the reformers and the Synod — pull the country in different directions. Galicia and Bukovina were recently annexed; eyes turn to Poland, the Baltics, the Straits and the East.",
       [("Следить за двором", "Watch the court", [("pp", 25)]), ("Следить за армией", "Watch the army", [("war", 0.03)])]),
]
events += G.pulse_list(TAG, [
    ("галицийский вопрос", "the Galician question"),
    ("польская граница", "the Polish border"),
    ("прибалтийский транзит", "Baltic transit"),
    ("зерновой экспорт", "grain exports"),
    ("сибирские ресурсы", "Siberian resources"),
    ("КВЖД и Харбин", "the CER and Harbin"),
    ("черноморский флот", "the Black Sea fleet"),
    ("финляндская автономия", "Finnish autonomy"),
    ("дворцовые интриги", "court intrigues"),
    ("казачьи полки", "Cossack regiments"),
], start_n=2)
events += [
    ev(50, "Кризис Проливов", "The Straits Crisis",
       "Анкара отказывает в проходе, слухи о минировании Босфора растут. Черноморский флот требует решения.",
       "Ankara refuses passage; rumours of mined Bosphorus grow. The Black Sea Fleet demands a decision.",
       [("Ультиматум Анкаре", "An ultimatum to Ankara", [("war", 0.05)]), ("Дипломатический ход", "A diplomatic move", [("pp", 30)])]),
    ev(51, "Маньчжурский кризис", "The Manchurian Crisis",
       "Стычки на КВЖД перерастают в кризис: Харбин требует защиты, Токио наблюдает.",
       "Clashes on the CER grow into a crisis: Harbin demands protection, Tokyo watches.",
       [("Ввести гарнизоны", "Deploy garrisons", [("war", 0.04)]), ("Переговоры", "Negotiate", [("pp", 25)])]),
    ev(52, "Камарилья у власти", "The Camarilla in Power",
       "Сергей Волков и его люди получают контроль над двором и министерствами. Реформы откладываются.",
       "Sergei Volkov and his people gain control of the court and ministries. Reforms are postponed.",
       [("Принять новый порядок при дворе", "Accept the new court order", [("stab", 0.04)])]),
    ev(53, "Триумф реформаторов", "Triumph of the Reformers",
       "Конституционалисты расширяют Думу и свободы. Двор принимает курс на парламентскую империю.",
       "The constitutionalists expand the Duma and freedoms. The court adopts a course toward a parliamentary empire.",
       [("Углубить реформы", "Deepen the reforms", [("stab", 0.04), ("pp", 25)])]),
    ev(54, "Трон и алтарь", "Throne and Altar",
       "Синод и патриархия получают решающий голос при дворе. Старые традиции объявлены опорой империи.",
       "The Synod and Patriarchate gain the decisive voice at court. Old traditions are declared the empire's pillar.",
       [("Служить трону и алтарю", "Serve throne and altar", [("stab", 0.04)])]),
    ev(55, "Имперская консолидация", "Imperial Consolidation",
       "После успехов на западе империя консолидируется: администрации, гарнизоны и железные дороги связывают новые земли.",
       "After western successes the empire consolidates: administrations, garrisons and railways bind the new lands.",
       [("Укрепить империю", "Strengthen the empire", [("stab", 0.05)])]),
    ev(56, "Ноты Варшаве", "Notes to Warsaw",
       "Петроград предъявляет Варшаве ноты по пограничным и балтийским вопросам. Европа затаила дыхание.",
       "Petrograd presents Warsaw with notes on border and Baltic questions. Europe holds its breath.",
       [("Требовать ответа", "Demand an answer", [("war", 0.04)])]),
]
print("RUS events:", G.write_events(TAG, events))

decisions = [
    ("court_audience", "Аудиенция при дворе", "Court Audience", 40, 0, "has_completed_focus = OP_RUS_sergei_camarilla", False),
    ("zemstvo_petition", "Петиция земств", "Zemstvo Petition", 40, 1, "has_completed_focus = OP_RUS_reform_circle", False),
    ("synod_prayer", "Молебен синода", "Synod Prayer", 40, 1, "has_completed_focus = OP_RUS_holy_synod", False),
    ("grain_requisitions", "Хлебные заготовки", "Grain Requisitions", 50, 2, "has_completed_focus = OP_RUS_grain_exports", False),
    ("polish_demands", "Требования к Варшаве", "Demands to Warsaw", 60, 2, "has_completed_focus = OP_RUS_polish_border_pressure", True),
    ("baltic_note", "Балтийская нота", "Baltic Note", 50, 0, "has_completed_focus = OP_RUS_baltic_orientation", False),
    ("straits_note", "Нота по Проливам", "Note on the Straits", 50, 0, "has_completed_focus = OP_RUS_turkish_pressure", False),
    ("cer_patrols", "Патрули КВЖД", "CER Patrols", 40, 2, "has_completed_focus = OP_RUS_chinese_eastern_railway", False),
    ("siberian_survey", "Сибирская экспедиция", "Siberian Survey", 40, 3, "has_completed_focus = OP_RUS_siberian_resources", False),
    ("cossack_muster", "Сбор казаков", "Cossack Muster", 40, 2, "has_completed_focus = OP_RUS_imperial_general_staff", False),
    ("imperial_manifesto", "Имперский манифест", "Imperial Manifesto", 60, 1, "has_completed_focus = OP_RUS_state_program", True),
    ("heir_education", "Воспитание наследника", "The Heir's Education", 40, 3, None, False),
]
print("RUS decisions:", G.write_decisions(TAG, decisions))

ideas = [
    ("imperial_general_staff", "military", "stability_factor = 0.03", 300,
     "Императорский генеральный штаб", "Imperial General Staff",
     "Генеральный штаб координирует армии всех фронтов империи.", "The General Staff coordinates the armies of all imperial fronts."),
    ("trans_siberian_expansion", "economy", "political_power_gain = 0.05", 300,
     "Расширение Транссиба", "Trans-Siberian Expansion",
     "Новая магистраль связывает Урал, Сибирь и Тихий океан.", "A new trunk line binds the Urals, Siberia and the Pacific."),
    ("black_sea_fleet", "military", "war_support_factor = 0.03", 300,
     "Черноморский флот", "Black Sea Fleet",
     "Флот требует Проливов и готов их взять.", "The fleet demands the Straits and is ready to take them."),
]
print("RUS extra ideas:", G.write_extra_ideas(TAG, ideas))

chars = [
    ("boris_glinka", "advisor", None, "male", "Борис Глинка", "Boris Glinka",
     "Финансист камарильи, счетовод двора.", "A camarilla financier, the court's accountant."),
    ("sofia_rurikova", "advisor", None, "female", "София Рюрикова", "Sofia Rurikova",
     "Историк и публицист реформаторского кружка.", "A historian and publicist of the reform circle."),
    ("vladimir_bibikov", "leader", "oligarchism", "male", "Владимир Бибиков", "Vladimir Bibikov",
     "Помещик-консерватор, лидер придворной олигархии.", "A landed conservative, leader of the court oligarchy."),
    ("dmitry_nebolsin", "leader", "centrism", "male", "Дмитрий Небольсин", "Dmitry Nebolsin",
     "Умеренный государственник, противник всех клик.", "A moderate statesman opposed to all cliques."),
]
n, ids = G.write_extra_characters(TAG, chars)
print("RUS extra characters:", n, ids)
