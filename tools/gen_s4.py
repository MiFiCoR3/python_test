#!/usr/bin/env python3
"""S4: Germany content (focus tree 108, events, decisions, +5 ideas, +4 characters)."""
import genlib as G

TAG = "GER"
G.NAME_OVERRIDES.update({
    "constitutional_order": ("Конституционный порядок", "Constitutional Order"),
    "reichstag_balance": ("Баланс рейхстага", "Reichstag Balance"),
    "crown_and_parliament": ("Корона и парламент", "Crown and Parliament"),
    "versailles_wounds": ("Раны Версаля", "Wounds of Versailles"),
    "officer_corps": ("Офицерский корпус", "Officer Corps"),
    "state_program": ("Государственная программа", "State Programme"),
    "crown_council": ("Совет короны", "Crown Council"),
    "kaiser_dictatorship": ("Диктатура кайзера", "Kaiser's Dictatorship"),
    "parliamentary_coalition": ("Парламентская коалиция", "Parliamentary Coalition"),
    "parliamentary_monarchy": ("Парламентская монархия", "Parliamentary Monarchy"),
    "national_renewal_movement": ("Движение Национального обновления", "National Renewal Movement"),
    "street_mobilization": ("Уличная мобилизация", "Street Mobilisation"),
    "march_on_berlin": ("Марш на Берлин", "March on Berlin"),
    "national_renewal_regime": ("Режим Национального обновления", "National Renewal Regime"),
    "reparations_negotiation": ("Переговоры о репарациях", "Reparations Negotiations"),
    "reparations_end": ("Конец репараций", "End of Reparations"),
    "rhineland_remilitarization": ("Ремилитаризация Рейнской зоны", "Rhineland Remilitarisation"),
    "versailles_overturned": ("Свержение Версаля", "Overthrow of Versailles"),
    "autarky_plan": ("План автаркии", "Autarky Plan"),
    "four_year_plan": ("Четырёхлетний план", "Four-Year Plan"),
    "secret_officer_schools": ("Тайные офицерские школы", "Secret Officer Schools"),
    "blitzkrieg_doctrine": ("Доктрина блицкрига", "Blitzkrieg Doctrine"),
    "peoples_war_doctrine": ("Доктрина народной войны", "People's War Doctrine"),
    "pocket_battleships": ("Карманные линкоры", "Pocket Battleships"),
    "british_trade_treaty": ("Торговый договор с Британией", "Trade Treaty with Britain"),
    "revision_diplomacy": ("Ревизионистская дипломатия", "Revisionist Diplomacy"),
    "anschluss_completed": ("Завершить аншлюс", "Complete the Anschluss"),
    "operation_postern": ("Операция Постерн", "Operation Postern"),
    "postern_plan_drafting": ("Разработка плана Постерн", "Drafting the Postern Plan"),
    "belgian_corridor": ("Бельгийский коридор", "The Belgian Corridor"),
    "swiss_passes": ("Швейцарские перевалы", "The Swiss Passes"),
})

PP = lambda n=50: [("pp", n)]
branches = [
    {"x": 2, "focuses": [
        ("constitutional_order", "reform", 10, PP(40)),
        ("reichstag_balance", "politics", 10, [("stab", 0.03)]),
        ("crown_and_parliament", "politics", 10, PP(40)),
        ("versailles_wounds", "unrest", 10, [("war", 0.03)]),
        ("officer_corps", "military", 10, PP(40)),
        ("state_program", "politics", 10, [("stab", 0.03)]),
    ]},
    {"x": 0, "prereq": ["state_program"], "mutex": ["parliamentary_coalition", "national_renewal_movement"], "focuses": [
        ("crown_council", "politics", 8, PP()),
        ("emergency_laws", "restriction", 8, [("stab", 0.03)]),
        ("army_oath", "military", 8, [("war", 0.03)]),
        ("loyalist_cabinet", "politics", 8, PP()),
        ("press_discipline", "unrest", 7, [("stab", 0.02)]),
        ("corporative_chamber", "politics", 8, PP()),
        ("imperial_guard", "military", 8, [("war", 0.03)]),
        ("emergency_government", "politics", 8, [("stab", 0.03)]),
        ("dictatorship_preparations", "restriction", 10, PP()),
        ("kaiser_dictatorship", "unrest", 12, [("politics", "neutrality", "no"), ("flag", "postern_ger_kaiser_path"), ("idea", "OP_GER_kaiser_crown_council")]),
    ]},
    {"x": 1, "prereq": ["state_program"], "mutex": ["crown_council", "national_renewal_movement"], "focuses": [
        ("parliamentary_coalition", "politics", 8, PP()),
        ("electoral_agreement", "reform", 8, [("stab", 0.03)]),
        ("party_discipline", "politics", 7, PP(40)),
        ("trade_union_pact", "economy", 8, [("stab", 0.03)]),
        ("agrarian_bloc", "economy", 7, PP(40)),
        ("civil_service_reform", "reform", 8, [("stab", 0.03)]),
        ("coalition_stability", "politics", 8, PP()),
        ("democratic_legitimacy", "reform", 10, [("war", 0.03)]),
        ("parliamentary_monarchy", "reform", 12, [("politics", "democratic", "yes"), ("flag", "postern_ger_parliament_path")]),
    ]},
    {"x": 3, "prereq": ["state_program"], "mutex": ["crown_council", "parliamentary_coalition"], "focuses": [
        ("national_renewal_movement", "unrest", 8, PP() + [("event", "postern_germany.50")]),
        ("street_mobilization", "unrest", 8, [("war", 0.03), ("event", "postern_germany.51")]),
        ("crisis_speeches", "unrest", 8, PP() + [("event", "postern_germany.52")]),
        ("march_on_berlin", "military", 10, [("event", "postern_germany.53")]),
        ("plebiscite_campaign", "politics", 10, [("event", "postern_germany.54")]),
        ("consolidation", "restriction", 10, [("event", "postern_germany.55")]),
        ("national_renewal_regime", "unrest", 12, [("politics", "fascism", "no"), ("flag", "postern_ger_renewal_path"), ("idea", "OP_GER_national_renewal_regime"), ("event", "postern_germany.56")]),
    ]},
    {"x": 4, "prereq": ["state_program"], "focuses": [
        ("reparations_negotiation", "economy", 10, PP() + [("tags_event", [("FRA", "postern_france.50")])]),
        ("reparations_relief", "economy", 10, [("stab", 0.03)]),
        ("reparations_end", "economy", 12, [("war", 0.05), ("flag", "postern_ger_reparations_ended"), ("tags_event", [("ENG", "postern_britain.50")])]),
        ("rhineland_remilitarization", "military", 12, [("war", 0.05), ("tags_event", [("FRA", "postern_france.51")])]),
        ("army_limit_raised", "military", 10, [("war", 0.03)]),
        ("conscription_restored", "military", 10, [("war", 0.05)]),
        ("tank_ban_lifted", "military", 10, PP()),
        ("air_ban_lifted", "military", 10, PP() + [("idea", "OP_GER_luftwaffe_cadre")]),
        ("general_staff_restored", "military", 10, [("stab", 0.02)]),
        ("versailles_overturned", "diplomacy", 12, [("war", 0.05), ("flag", "postern_ger_versailles_ended"), ("tags_event", [("FRA", "postern_france.52"), ("ENG", "postern_britain.51"), ("POL", "postern_poland.50")])]),
    ]},
    {"x": 5, "prereq": ["state_program"], "focuses": [
        ("currency_stabilization", "economy", 10, [("stab", 0.04)]),
        ("reparations_economy", "economy", 7, PP(40)),
        ("public_works", "economy", 8, [("stab", 0.03)]),
        ("railways_modernization", "economy", 8, PP()),
        ("coal_syndicate", "economy", 8, PP()),
        ("steel_program", "economy", 10, [("war", 0.03)]),
        ("chemical_industry", "economy", 10, PP()),
        ("autarky_plan", "economy", 10, [("idea", "OP_GER_autarky_plan")]),
        ("synthetic_fuel", "economy", 10, PP()),
        ("four_year_plan", "economy", 12, [("stab", 0.04), ("flag", "postern_ger_four_year_plan")]),
        ("war_economy_preparation", "economy", 10, [("war", 0.05)]),
        ("economic_mobilization", "economy", 12, [("war", 0.05)]),
    ]},
    {"x": 6, "prereq": ["state_program"], "focuses": [
        ("army_reform_commission", "military", 10, PP()),
        ("secret_officer_schools", "military", 10, [("idea", "OP_GER_officer_schools")]),
        ("expanded_army", "military", 10, [("war", 0.03)]),
        ("motorization_program", "military", 10, PP()),
        ("artillery_expansion", "military", 10, [("war", 0.03)]),
        ("fortifications_west", "military", 10, [("stab", 0.03)]),
        ("mountain_troops", "military", 8, PP(40)),
        ("panzer_cadre", "military", 12, [("war", 0.05)]),
        ("air_cadre_schools", "military", 10, PP()),
        ("doctrine_debate", "military", 8, PP(40)),
    ]},
    {"x": 7, "prereq": ["doctrine_debate"], "mutex": ["peoples_war_doctrine"], "focuses": [
        ("blitzkrieg_doctrine", "military", 10, [("war", 0.03)]),
        ("armored_thrust", "military", 10, [("war", 0.05)]),
        ("air_ground_cooperation", "military", 10, PP()),
        ("blitzkrieg_offensive", "military", 12, [("war", 0.05), ("flag", "postern_ger_blitzkrieg_path")]),
    ]},
    {"x": 8, "prereq": ["doctrine_debate"], "mutex": ["blitzkrieg_doctrine"], "focuses": [
        ("peoples_war_doctrine", "military", 10, [("war", 0.03)]),
        ("militia_system", "military", 10, [("stab", 0.03)]),
        ("defensive_depth", "military", 10, [("stab", 0.03)]),
        ("peoples_war", "military", 12, [("war", 0.05), ("flag", "postern_ger_peoples_war_path")]),
    ]},
    {"x": 9, "prereq": ["state_program"], "focuses": [
        ("coastal_flotilla", "military", 8, PP(40)),
        ("mine_warfare", "military", 8, [("war", 0.03)]),
        ("cruiser_program", "military", 10, PP()),
        ("pocket_battleships", "military", 12, [("war", 0.05)]),
        ("submarine_cadre", "military", 10, PP()),
        ("british_trade_treaty", "diplomacy", 10, [("stab", 0.03), ("tags_event", [("ENG", "postern_britain.52")])]),
        ("high_seas_fleet", "military", 12, [("war", 0.05), ("flag", "postern_ger_navy_path")]),
    ]},
    {"x": 10, "prereq": ["state_program"], "focuses": [
        ("revision_diplomacy", "diplomacy", 8, PP()),
    ]},
    {"x": 10, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("saar_claim", "diplomacy", 10, PP(40)),
        ("saar_plebiscite_push", "diplomacy", 10, PP()),
        ("saar_return", "diplomacy", 12, [("war", 0.04), ("flag", "postern_ger_saar_claimed"), ("tags_event", [("FRA", "postern_france.53")])]),
    ]},
    {"x": 11, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("danzig_claim", "diplomacy", 10, PP(40)),
        ("corridor_demand", "diplomacy", 10, PP()),
        ("polish_corridor_crisis", "diplomacy", 10, [("event", "postern_germany.57")]),
        ("danzig_return", "diplomacy", 12, [("war", 0.05), ("flag", "postern_ger_danzig_claimed"), ("tags_event", [("POL", "postern_poland.51"), ("DAN", "postern_danzig.50")])]),
    ]},
    {"x": 12, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("silesia_claim", "diplomacy", 10, PP(40)),
        ("silesian_uprising_support", "diplomacy", 10, [("war", 0.03)]),
        ("upper_silesia_return", "diplomacy", 12, [("war", 0.04), ("flag", "postern_ger_silesia_claimed"), ("tags_event", [("POL", "postern_poland.52")])]),
    ]},
    {"x": 13, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("memel_claim", "diplomacy", 10, PP(40)),
        ("memel_return", "diplomacy", 12, [("war", 0.03), ("flag", "postern_ger_memel_claimed"), ("tags_event", [("LIT", "postern_lithuania.50")])]),
    ]},
    {"x": 14, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("schleswig_claim", "diplomacy", 10, PP(40)),
        ("north_schleswig_return", "diplomacy", 12, [("war", 0.03), ("flag", "postern_ger_schleswig_claimed"), ("tags_event", [("DEN", "postern_denmark.50")])]),
    ]},
    {"x": 15, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("eupen_claim", "diplomacy", 10, PP(40)),
        ("eupen_return", "diplomacy", 12, [("war", 0.03), ("flag", "postern_ger_eupen_claimed"), ("tags_event", [("BEL", "postern_belgium.50")])]),
    ]},
    {"x": 16, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("alsace_claim", "diplomacy", 10, PP(40)),
        ("alsace_return", "diplomacy", 12, [("war", 0.04), ("flag", "postern_ger_alsace_claimed"), ("tags_event", [("FRA", "postern_france.54")])]),
    ]},
    {"x": 17, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("austrian_question", "diplomacy", 10, PP(40)),
        ("anschluss_negotiation", "diplomacy", 10, PP()),
        ("anschluss_completed", "diplomacy", 12, [("war", 0.04), ("flag", "postern_ger_anschluss_claimed"), ("tags_event", [("AUS", "postern_austria.50")])]),
    ]},
    {"x": 18, "y0": 2, "prereq": ["revision_diplomacy"], "focuses": [
        ("colonial_claims", "diplomacy", 10, PP(40)),
        ("colonial_negotiation", "diplomacy", 10, PP()),
        ("colonial_mandates", "diplomacy", 12, [("stab", 0.03), ("flag", "postern_ger_colonial_claimed"), ("tags_event", [("ENG", "postern_britain.53"), ("FRA", "postern_france.55")])]),
    ]},
    {"x": 20, "prereq": ["versailles_overturned"], "focuses": [
        ("postern_plan_drafting", "military", 12, [("idea", "OP_GER_operation_postern")]),
        ("belgian_corridor", "military", 12, [("event", "postern_germany.58")]),
        ("swiss_passes", "military", 12, [("event", "postern_germany.59")]),
        ("operation_postern", "unrest", 14, [("flag", "postern_path_a"), ("war", 0.10), ("event", "postern_germany.60"), ("tags_event", [("FRA", "postern_world.101"), ("BEL", "postern_world.102"), ("SWI", "postern_world.103"), ("ENG", "postern_world.104")])]),
    ]},
]

total, _ = G.write_tree(TAG, branches, target=108)
print("GER focuses:", total)

# --- events ---
def ev(n, tru, ten, dru, den, opts, triggered=True, trigger=None, mtth=None):
    d = {"n": n, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
         "options": opts, "triggered_only": triggered}
    if trigger: d["trigger"] = trigger
    if mtth: d["mtth"] = mtth
    return d

events = [
    ev(1, "Германия 1936 года: три пути", "Germany 1936: Three Paths",
       "Кайзер Вильгельм III, рейхстаг и движение Национального обновления Ансельма Рауха спорят о судьбе страны. Версальские оковы всё ещё на месте, но терпение Германии на исходе.",
       "Kaiser Wilhelm III, the Reichstag and Anselm Rauch's National Renewal movement contest the country's future. The Versailles shackles remain, but Germany's patience is ending.",
       [("Следить за рейхстагом", "Watch the Reichstag", [("pp", 25)]),
        ("Следить за движением Рауха", "Watch Rauch's movement", [("stab", 0.02)])]),
]
events += G.pulse_list(TAG, [
    ("репарации и бюджет", "reparations and the budget"),
    ("безработица в Руре", "unemployment in the Ruhr"),
    ("рейхстаг и партии", "the Reichstag and the parties"),
    ("ветераны и фельдмаршалы", "veterans and field marshals"),
    ("студенческие волнения", "student unrest"),
    ("колониальные общества", "colonial societies"),
    ("радио и пресса", "radio and the press"),
    ("тайные военные школы", "secret military schools"),
    ("данцигский вопрос", "the Danzig question"),
    ("саарский мандат", "the Saar mandate"),
    ("рейхсвер и добровольцы", "the Reichswehr and volunteers"),
], start_n=2)
events += [
    ev(50, "Национальное обновление выходит на улицу", "National Renewal Takes to the Streets",
       "Движение Ансельма Рауха впервые собирает массовые собрания по всей Германии. Полиция докладывает о росте тревожности.",
       "Anselm Rauch's movement holds its first mass rallies across Germany. Police report rising anxiety.",
       [("Изучить движение", "Study the movement", [("pp", 20)]), ("Запретить шествия", "Ban the marches", [("stab", 0.03)])]),
    ev(51, "Уличные столкновения", "Street Clashes",
       "Сторонники Рауха и республиканские отряды сходятся в уличных боях. Стабильность в крупных городах трещит по швам.",
       "Rauch's supporters and republican squads clash in street battles. Stability in the big cities is cracking.",
       [("Усилить полицию", "Reinforce the police", [("stab", 0.04)]), ("Поддержать порядок Рауха", "Support Rauch's order", [("war", 0.03)])]),
    ev(52, "Кризисные речи Рауха", "Rauch's Crisis Speeches",
       "Раух произносит речи, которые слушает вся страна: Версаль — позор, рейхстаг — болото, армия — надежда.",
       "Rauch delivers speeches the whole country listens to: Versailles is shame, the Reichstag a swamp, the army the hope.",
       [("Слушать и оценивать", "Listen and assess", [("pp", 20)]), ("Заглушить пропаганду", "Silence the propaganda", [("stab", 0.02)])]),
    ev(53, "Марш на Берлин", "March on Berlin",
       "Колонны движения Рауха движутся к столице. Правительство должно решить: пропустить, остановить или уступить.",
       "Rauch's columns march on the capital. The government must decide: let them pass, stop them, or yield.",
       [("Пропустить марш", "Let the march pass", [("flag", "postern_ger_march_ok"), ("war", 0.04)]),
        ("Остановить марш", "Stop the march", [("flag", "postern_ger_march_banned"), ("stab", 0.04)])]),
    ev(54, "Кампания плебисцита", "The Plebiscite Campaign",
       "Раух требует плебисцита о судьбе Версальского договора. Агитационные поезда колесят по стране.",
       "Rauch demands a plebiscite on the fate of the Versailles Treaty. Agitation trains crisscross the country.",
       [("Поддержать плебисцит", "Back the plebiscite", [("war", 0.04)]), ("Отклонить плебисцит", "Reject the plebiscite", [("stab", 0.03)])]),
    ev(55, "Консолидация движения", "Consolidation of the Movement",
       "Структуры движения Рауха переходят к жёсткой дисциплине: ячейки, казна, собственная пресса.",
       "Rauch's movement structures move to strict discipline: cells, treasury, its own press.",
       [("Признать реальность", "Face reality", [("pp", 25)]), ("Готовить запрет", "Prepare a ban", [("stab", 0.02)])]),
    ev(56, "Триумф Национального обновления", "Triumph of National Renewal",
       "Национальное обновление приходит к власти: Версаль будет пересмотрен, рейхстаг — переустроен, армия — восстановлена.",
       "National Renewal comes to power: Versailles will be revised, the Reichstag remade, the army restored.",
       [("Присягнуть новому порядку", "Swear loyalty to the new order", [("war", 0.08)])]),
    ev(57, "Данцигский кризис", "The Danzig Crisis",
       "Варшава и Данциг обмениваются нотами из-за коридора. Берлин требует вернуть вольный город под германский контроль.",
       "Warsaw and Danzig exchange notes over the Corridor. Berlin demands the Free City's return to German control.",
       [("Давление на Варшаву", "Pressure Warsaw", [("war", 0.04)]), ("Дипломатический ход", "A diplomatic move", [("pp", 30)])]),
    ev(58, "План обхода: Бельгия", "The Bypass Plan: Belgium",
       "Генеральный штаб завершает план обхода линии Мажино через Бельгию. Существование плана строго засекречено — пока.",
       "The general staff finalises the plan to bypass the Maginot Line through Belgium. The plan's existence is top secret — for now.",
       [("Хранить тайну", "Keep the secret", [("pp", 30)])]),
    ev(59, "План обхода: Швейцария", "The Bypass Plan: Switzerland",
       "Вторая часть плана предусматривает захват швейцарских перевалов, чтобы замкнуть кольцо вокруг французских укреплений.",
       "The second part of the plan provides for seizing the Swiss passes to close the ring around the French fortifications.",
       [("Хранить тайну", "Keep the secret", [("pp", 30)])]),
    ev(60, "Операция Постерн начинается", "Operation Postern Begins",
       "Германские войска пересекают бельгийскую границу. План, годами лежавший в сейфах, теперь исполняется: через Бельгию и Швейцарию — в тыл линии Мажино.",
       "German troops cross the Belgian frontier. The plan locked in safes for years now executes: through Belgium and Switzerland, into the rear of the Maginot Line.",
       [("Постерн в действии", "Postern is underway", [("war", 0.10)])]),
    ev(61, "Французская угроза", "The French Threat",
       "Париж обсуждает превентивный удар по Германии. Разведка докладывает о движении французских дивизий к Рейну.",
       "Paris debates a preventive strike on Germany. Intelligence reports French divisions moving toward the Rhine.",
       [("Готовиться к обороне", "Prepare defences", [("stab", 0.03), ("war", 0.03)]), ("Дипломатический демарш", "A diplomatic démarche", [("pp", 30)])]),
]
print("GER events:", G.write_events(TAG, events))

# --- decisions ---
decisions = [
    ("appeal_to_crown", "Обращение к короне", "Appeal to the Crown", 50, 0, "has_completed_focus = OP_GER_crown_council", True),
    ("reichstag_debate", "Дебаты в рейхстаге", "Reichstag Debate", 50, 1, "has_completed_focus = OP_GER_parliamentary_coalition", False),
    ("support_renewal", "Поддержать обновление", "Support Renewal", 75, 2, "has_completed_focus = OP_GER_national_renewal_movement", True),
    ("reparations_appeal", "Апелляция по репарациям", "Reparations Appeal", 50, 0, "has_completed_focus = OP_GER_reparations_negotiation", False),
    ("industrial_lobby", "Промышленное лобби", "Industrial Lobby", 50, 1, "has_completed_focus = OP_GER_steel_program", False),
    ("officer_petition", "Петиция офицеров", "Officers' Petition", 50, 2, "has_completed_focus = OP_GER_army_reform_commission", False),
    ("veterans_support", "Поддержка ветеранов", "Support the Veterans", 40, 3, None, False),
    ("students_support", "Поддержка студентов", "Support the Students", 40, 0, "has_completed_focus = OP_GER_crisis_speeches", False),
    ("trade_union_negotiation", "Переговоры с профсоюзами", "Trade Union Talks", 40, 1, "has_completed_focus = OP_GER_trade_union_pact", False),
    ("colonial_society", "Колониальное общество", "Colonial Society", 40, 2, "has_completed_focus = OP_GER_colonial_claims", False),
    ("secret_fund", "Тайный фонд", "Secret Fund", 60, 3, "has_completed_focus = OP_GER_secret_officer_schools", True),
    ("postern_whispers", "Шёпот о Постерне", "Whispers of Postern", 60, 0, "has_completed_focus = OP_GER_postern_plan_drafting", True),
]
print("GER decisions:", G.write_decisions(TAG, decisions))

# --- extra ideas (+5) ---
ideas = [
    ("kaiser_crown_council", "unrest", "stability_factor = 0.05", 300,
     "Совет короны", "Crown Council",
     "Императорский двор и генералитет дают режиму опору и дисциплину.", "The imperial court and generals give the regime support and discipline."),
    ("national_renewal_regime", "unrest", "war_support_factor = 0.05", 500,
     "Режим Национального обновления", "National Renewal Regime",
     "Движение Рауха у власти: Версаль будет пересмотрен силой или угрозой силы.", "Rauch's movement in power: Versailles will be revised by force or the threat of it."),
    ("autarky_plan", "economy", "political_power_gain = 0.05", 300,
     "План автаркии", "Autarky Plan",
     "Германия учится жить без импорта: синтетика, заменители, свои ресурсы.", "Germany learns to live without imports: synthetics, substitutes, home resources."),
    ("luftwaffe_cadre", "military", "political_power_gain = 0.03", 300,
     "Авиакадры", "Air Cadres",
     "Тайные лётные школы готовят костяк будущих военно-воздушных сил.", "Secret flying schools prepare the backbone of a future air force."),
    ("officer_schools", "military", "political_power_gain = 0.03", 300,
     "Офицерские школы", "Officer Schools",
     "Тайные школы готовят командиров для будущей большой армии.", "Secret schools prepare commanders for a future large army."),
    ("operation_postern", "military", "war_support_factor = 0.05", 500,
     "Операция Постерн", "Operation Postern",
     "Секретный план обхода Мажино через Бельгию и Швейцарию готов к исполнению.", "The secret plan to bypass the Maginot Line through Belgium and Switzerland is ready."),
]
print("GER extra ideas:", G.write_extra_ideas(TAG, ideas))

# --- extra characters (+4) ---
chars = [
    ("gerhard_lenz", "advisor", None, "male", "Герхард Ленц", "Gerhard Lenz",
     "Берлинский юрист, специалист по избирательному праву.", "A Berlin lawyer specialising in electoral law."),
    ("clara_weber", "advisor", None, "female", "Клара Вебер", "Clara Weber",
     "Депутат рейхстага от социал-демократов, оратор.", "A Social Democratic Reichstag deputy and orator."),
    ("klaus_dornberg", "leader", "centrism", "male", "Клаус Дорнберг", "Klaus Dornberg",
     "Хозяйственник, кандидат технократов на пост канцлера.", "An administrator, the technocrats' candidate for chancellor."),
    ("burkhard_von_moltke", "leader", "moderatism", "male", "Буркхард фон Мольтке", "Burkhard von Moltke",
     "Придворный консерватор, друг императорской семьи.", "A court conservative, friend of the imperial family."),
]
n, ids = G.write_extra_characters(TAG, chars)
print("GER extra characters:", n, ids)
