#!/usr/bin/env python3
"""Shared generation library for Operation Postern country content (S4-S12).

Writes Clausewitz files into OperationPostern/ and paired ru/en localisation
(UTF-8 BOM). Only well-known vanilla effects are used in rewards:
add_political_power, add_stability, add_war_support, add_ideas,
set_country_flag, country_event, set_politics, tag-scoped country_event.
Focus icons are our own spriteTypes (interface/postern_focus_icons.gfx)
pointing at the six generated TGA motifs from S2.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD = ROOT / "OperationPostern"

NS = {
    "GER": "postern_germany", "RUS": "postern_russia", "FRA": "postern_france",
    "ENG": "postern_britain", "ITA": "postern_italy", "POL": "postern_poland",
    "CZE": "postern_czechoslovakia", "AUS": "postern_austria", "HUN": "postern_hungary",
    "ROM": "postern_romania", "YUG": "postern_yugoslavia", "BUL": "postern_bulgaria",
    "GRE": "postern_greece", "TUR": "postern_turkey", "SPA": "postern_spain",
    "FIN": "postern_finland", "LIT": "postern_lithuania", "LAT": "postern_latvia",
    "EST": "postern_estonia", "SWE": "postern_sweden", "NOR": "postern_norway",
    "DEN": "postern_denmark", "HOL": "postern_netherlands", "BEL": "postern_belgium",
    "SWI": "postern_switzerland", "POR": "postern_portugal", "IRE": "postern_ireland",
    "ALB": "postern_albania", "DAN": "postern_danzig",
}

ICON_CATS = ["politics", "economy", "military", "diplomacy", "unrest", "restriction"]

# Russian genitive-ish token dictionary for auto-generated focus names.
RU_TOK = {
    "a": "одного", "the": "", "of": "", "and": "и", "stage": "Стадия", "step": "Шаг",
    "program": "Программа", "programme": "Программа", "plan": "План", "reform": "Реформа",
    "reforms": "Реформы", "policy": "Политика", "course": "Курс", "doctrine": "Доктрина",
    "army": "Армии", "navy": "Флота", "fleet": "Флота", "air": "Авиации", "aviation": "Авиации",
    "force": "Силы", "forces": "Сил", "corps": "Корпуса", "officer": "Офицеров", "officers": "Офицеров",
    "general": "Генерального", "staff": "Штаба", "tank": "Танковых", "tanks": "Танков",
    "motorized": "Моторизованных", "infantry": "Пехоты", "artillery": "Артиллерии",
    "mountain": "Горных", "mountains": "Гор", "cavalry": "Кавалерии", "border": "Границы",
    "borders": "Границ", "frontier": "Рубежа", "fortification": "Укреплений", "fortifications": "Укреплений",
    "fortress": "Крепости", "coastal": "Побережья", "coast": "Побережья", "defense": "Обороны",
    "defence": "Обороны", "mobilization": "Мобилизации", "reserve": "Резерва", "reserves": "Резервов",
    "training": "Подготовки", "schools": "Школ", "school": "Школы", "cadre": "Кадров", "cadres": "Кадров",
    "industry": "Промышленности", "industrial": "Промышленной", "economy": "Экономики",
    "economic": "Экономической", "agriculture": "Сельского", "trade": "Торговли", "oil": "Нефти",
    "coal": "Угля", "steel": "Стали", "energy": "Энергии", "railways": "Железных", "railway": "Железной",
    "roads": "Дорог", "road": "Дороги", "ports": "Портов", "port": "Порта", "shipbuilding": "Судостроения",
    "submarine": "Подводных", "submarines": "Подводных", "battleship": "Линкоров", "battleships": "Линкоров",
    "cruiser": "Крейсеров", "destroyer": "Эскадренных", "fighters": "Истребителей", "fighter": "Истребителей",
    "bombers": "Бомбардировщиков", "bomber": "Бомбардировщиков", "airbases": "Аэродромов",
    "budget": "Бюджета", "finance": "Финансов", "currency": "Валюты", "debt": "Долга",
    "tax": "Налога", "taxes": "Налогов", "autarky": "Автархии", "self": "Собственной", "sufficiency": "Достаточности",
    "parliament": "Парламента", "parliamentary": "Парламентский", "reichstag": "Рейхстага",
    "parties": "Партий", "party": "Партии", "coalition": "Коалиции", "election": "Выборов",
    "elections": "Выборов", "constitution": "Конституции", "constitutional": "Конституционный",
    "crown": "Короны", "court": "Двора", "monarchy": "Монархии", "monarch": "Монарха",
    "kaiser": "Кайзера", "emperor": "Императора", "imperial": "Имперский", "empire": "Империи",
    "dictatorship": "Диктатуры", "democracy": "Демократии", "democratic": "Демократический",
    "renewal": "Обновления", "national": "Национального", "movement": "Движения",
    "revolution": "Революции", "crisis": "Кризиса", "order": "Порядка", "public": "Общественного",
    "loyalty": "Верности", "oath": "Присяги", "emergency": "Чрезвычайный", "law": "Закон",
    "laws": "Законы", "cabinet": "Кабинета", "government": "Правительства", "ministers": "Министров",
    "diplomacy": "Дипломатии", "foreign": "Внешней", "alliance": "Союза", "treaty": "Договора",
    "agreement": "Соглашения", "negotiation": "Переговоров", "negotiations": "Переговоров",
    "claim": "Претензии", "claims": "Претензий", "revision": "Ревизии", "irredenta": "Ирреденты",
    "borderlands": "Приграничья", "province": "Провинции", "provinces": "Провинций",
    "corridor": "Коридора", "passage": "Прохода", "passes": "Перевалов", "straits": "Проливов",
    "strait": "Пролива", "bosphorus": "Босфора", "dardanelles": "Дарданелл", "black": "Чёрного",
    "sea": "Моря", "baltic": "Балтийского", "adriatic": "Адриатического", "aegean": "Эгейского",
    "mediterranean": "Средиземного", "east": "Востока", "west": "Запада", "north": "Севера",
    "south": "Юга", "western": "Западный", "eastern": "Восточный", "northern": "Северный",
    "southern": "Южный", "central": "Центральной", "greater": "Великой", "union": "Союза",
    "federation": "Федерации", "unity": "Единства", "independence": "Независимости",
    "autonomy": "Автономии", "home": "Тыла", "front": "Фронта", "rear": "Тыла",
    "people": "Народа", "peoples": "Народная", "folk": "Народная", "youth": "Молодёжи",
    "workers": "Рабочих", "peasants": "Крестьян", "land": "Земли", "farmers": "Фермеров",
    "miners": "Шахтёров", "protection": "Защиты", "security": "Безопасности", "guards": "Гвардии",
    "militia": "Ополчения", "volunteers": "Добровольцев", "volunteer": "Добровольческий",
    "conscripts": "Призывников", "reparations": "Репараций", "relief": "Облегчения",
    "restriction": "Ограничений", "restrictions": "Ограничений", "limits": "Ограничений",
    "limit": "Лимита", "ban": "Запрета", "prohibition": "Запрета", "remilitarization": "Ремилитаризации",
    "zone": "Зоны", "demilitarized": "Демилитаризованной", "occupation": "Оккупации",
    "mandate": "Мандата", "league": "Лиги", "nations": "Наций", "arbitration": "Арбитража",
    "mediation": "Посредничества", "pressure": "Давления", "deterrence": "Сдерживания",
    "prevention": "Превентивной", "preventive": "Превентивной", "war": "Войны", "campaign": "Кампании",
    "operation": "Операции", "offensive": "Наступления", "thrust": "Удара", "advance": "Продвижения",
    "occupation2": "Оккупации", "annexation": "Аннексии", "incorporation": "Присоединения",
    "pact": "Пакта", "support": "Поддержки", "supply": "Снабжения", "logistics": "Логистики",
    "stockpile": "Запасов", "stockpiles": "Запасов", "production": "Производства",
    "factories": "Заводов", "factory": "Завода", "shipyards": "Верфей", "arsenals": "Арсеналов",
    "depots": "Складов", "garrisons": "Гарнизонов", "garrison": "Гарнизона", "stations": "Станций",
    "bases": "Баз", "base": "Базы", "fleet2": "Флота", "squadrons": "Эскадр", "squadron": "Эскадры",
    "regiments": "Полков", "divisions": "Дивизий", "division": "Дивизии", "brigades": "Бригад",
    "modernization": "Модернизации", "rearmament": "Перевооружения", "armament": "Вооружения",
    "weapons": "Вооружений", "equipment": "Снаряжения", "mobility": "Подвижности",
    "speed": "Скорости", "blitzkrieg": "Блицкрига", "doctrine2": "Доктрины",
    "society": "Общества", "culture": "Культуры", "education2": "Образования", "health": "Здравоохранения",
    "welfare": "Социального", "welfare2": "Обеспечения", "propaganda": "Пропаганды",
    "press": "Печати", "radio": "Радио", "censorship": "Цензуры", "control": "Контроля",
    "church": "Церкви", "army2": "Армии", "clergy": "Духовенства", "minorities": "Меньшинств",
    "minority": "Меньшинства", "languages": "Языков", "rights": "Прав", "autonomy2": "Автономии",
    "federal": "Федеративной", "republic": "Республики", "republican": "Республиканской",
    "kingdom": "Королевства", "king": "Короля", "queen": "Королевы", "prince": "Принца",
    "successor": "Наследника", "succession": "Наследования", "regency": "Регентства",
    "regent": "Регента", "throne": "Трона", "abdication": "Отречения", "coronation": "Коронации",
    "anniversary": "Годовщины", "parade": "Парада", "ceremony": "Церемонии", "visit": "Визита",
    "summit": "Саммита", "conference": "Конференции", "talks": "Переговоров", "mission": "Миссии",
    "envoy": "Посланника", "legation": "Миссии", "embassy": "Посольства", "consulate": "Консульства",
    "transit": "Транзита", "transit2": "Транзита", "canal": "Канала", "river": "Реки", "rivers": "Рек",
    "danube": "Дуная", "rhine": "Рейна", "visla": "Вислы", "vistula": "Вислы", "dnieper": "Днепра",
    "railway2": "Дороги", "transsiberian": "Транссибирская", "siberia": "Сибири", "siberian": "Сибирской",
    "manchuria": "Маньчжурии", "mongolia": "Монголии", "xinjiang": "Синьцзяна", "china": "Китая",
    "japan": "Японии", "korea": "Кореи", "pacific": "Тихого", "ocean": "Океана", "asia": "Азии",
    "europe": "Европы", "balkan": "Балкан", "balkans": "Балкан", "carpathians": "Карпат",
    "alps": "Альп", "pyrenees": "Пиренеев", "sudeten": "Судет", "bohemia": "Богемии",
    "moravia": "Моравии", "slovakia": "Словакии", "transylvania": "Трансильвании",
    "macedonia": "Македонии", "thrace": "Фракии", "caucasus": "Кавказа", "crimea": "Крыма",
    "ukraine": "Украины", "belarus": "Белоруссии", "lithuania": "Литвы", "latvia": "Латвии",
    "estonia": "Эстонии", "wilno": "Вильнюса", "vilnius": "Вильнюса", "kaunas": "Каунаса",
    "memel": "Мемеля", "danzig": "Данцига", "gdynia": "Гдыни", "poznan": "Познани",
    "silesia": "Силезии", "silesian": "Силезской", "saar": "Саар", "saarland": "Саара",
    "schleswig": "Шлезвига", "holstein": "Гольштейна", "eupen": "Эйпена", "malmedy": "Мальмеди",
    "alsace": "Эльзаса", "lorraine": "Лотарингии", "rhine2": "Рейна", "ruhr": "Рура",
    "galicia": "Галиции", "galician": "Галицийской", "bessarabia": "Бессарабии",
    "bucovina": "Буковины", "moldova": "Молдавии", "dobruja": "Добруджи", "oltenia": "Олтении",
    "banat": "Баната", "voivodeship": "Воеводства", "polesie": "Полесья", "wolyn": "Волыни",
    "lwow": "Львова", "krakow": "Кракова", "warsaw": "Варшавы", "berlin": "Берлина",
    "vienna": "Вены", "budapest": "Будапешта", "bucharest": "Бухареста", "belgrade": "Белграда",
    "zagreb": "Загреба", "sofia": "Софии", "athens": "Афин", "ankara": "Анкары", "constantinople": "Константинополя",
    "petrograd": "Петрограда", "moscow": "Москвы", "kyiv": "Киева", "minsk": "Минска",
    "riga": "Риги", "tallinn": "Таллина", "helsinki": "Хельсинки", "stockholm": "Стокгольма",
    "oslo": "Осло", "copenhagen": "Копенгагена", "amsterdam": "Амстердама", "brussels": "Брюсселя",
    "bern": "Берна", "lisbon": "Лиссабона", "madrid": "Мадрида", "barcelona": "Барселоны",
    "dublin": "Дублина", "london": "Лондона", "paris": "Парижа", "rome": "Рима", "tirana": "Тираны",
    "port": "Порта", "harbor": "Гавани", "harbour": "Гавани", "fjords": "Фьордов", "islands": "Островов",
    "island": "Острова", "peninsula": "Полуострова", "delta": "Дельты", "valley": "Долины",
    "plains": "Равнин", "steppe": "Степи", "taiga": "Тайги", "tundra": "Тундры",
    "i": "I", "ii": "II", "iii": "III", "iv": "IV", "v": "V", "vi": "VI", "vii": "VII",
    "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9", "10": "10",
    "strasse": "Улицы",
}

NAME_OVERRIDES = {}


def en_name(suffix):
    return " ".join(w.upper() if w.isdigit() or len(w) <= 3 and w.isupper() else w.capitalize()
                    for w in suffix.split("_"))


def ru_name(suffix):
    toks = [w for w in suffix.split("_") if w not in ("the", "of", "a")]
    parts = []
    for w in reversed(toks):
        parts.append(RU_TOK.get(w, w.capitalize()))
    if not parts:
        return suffix
    parts = [p for p in parts if p]
    return parts[0].capitalize() + ((" " + " ".join(parts[1:])) if len(parts) > 1 else "")


def loc_pair(suffix):
    if suffix in NAME_OVERRIDES:
        return NAME_OVERRIDES[suffix]
    return ru_name(suffix), en_name(suffix)


def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def write_loc(tagfile_base, ru_dict, en_dict):
    """tagfile_base like postern_focus_ger (without language suffix)."""
    for lang, d, hdr in (("russian", ru_dict, "l_russian:"), ("english", en_dict, "l_english:")):
        body = "\n".join(f' {k}:0 "{esc(v)}"' for k, v in sorted(d.items()))
        out = MOD / "localisation" / lang / f"{tagfile_base}_l_{lang}.yml"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(b"\xef\xbb\xbf" + f"{hdr}\n{body}\n".encode("utf-8"))


def reward_lines(rewards, indent="\t\t"):
    """rewards: list of specs. Returns lines for a completion_reward/effect block."""
    lines = []
    for r in rewards or []:
        if isinstance(r, str):
            lines.append(indent + r)
            continue
        kind = r[0]
        if kind == "pp":
            lines.append(f"{indent}add_political_power = {r[1]}")
        elif kind == "stab":
            lines.append(f"{indent}add_stability = {r[1]}")
        elif kind == "war":
            lines.append(f"{indent}add_war_support = {r[1]}")
        elif kind == "idea":
            lines.append(f"{indent}add_ideas = {{ {r[1]} }}")
        elif kind == "ideas":
            lines.append(f"{indent}add_ideas = {{ {' '.join(r[1])} }}")
        elif kind == "flag":
            lines.append(f"{indent}set_country_flag = {r[1]}")
        elif kind == "event":
            lines.append(f"{indent}country_event = {{ id = {r[1]} days = {r[2] if len(r) > 2 else 1} }}")
        elif kind == "tags_event":
            for tg, ev in r[1]:
                lines.append(f"{indent}{tg} = {{ country_event = {{ id = {ev} days = 1 }} }}")
        elif kind == "politics":
            # ("politics", ruling_party, elections_yesno)
            lines.append(f"{indent}set_politics = {{ ruling_party = {r[1]} elections_allowed = {r[2]} }}")
        elif kind == "raw":
            lines.append(indent + r[1])
        else:
            raise ValueError(f"unknown reward kind {kind}")
    return lines


def defined_idea_ids(tag):
    ids = []
    idir = MOD / "common" / "ideas"
    for p in sorted(idir.glob(f"postern_{tag.lower()}*.txt")):
        ids += re.findall(r"^\t\t(OP_[A-Za-z0-9_]+) =", p.read_text(encoding="utf-8"), re.M)
    return ids


def current_focus_count(tag):
    p = MOD / "common" / "national_focus" / f"postern_{tag.lower()}.txt"
    if not p.is_file():
        return 0
    return len(re.findall(rf"^\t\tid = OP_{tag}_", p.read_text(encoding="utf-8"), re.M))


PAD_STEMS = [
    "national_unity", "public_order", "state_building", "civic_duty", "national_works",
    "state_service", "public_health", "education_program", "transport_network", "energy_supply",
    "food_supply", "industrial_base", "reserves_formation", "territorial_defense", "civil_defense",
    "border_security", "home_front", "state_reserves", "national_capital", "public_works",
    "railway_network", "road_program", "power_program", "harbor_program", "budget_reform",
]


def _pad_branch(tag, anchor_id, needed, x=14):
    focuses = []
    for i in range(needed):
        stem = PAD_STEMS[i % len(PAD_STEMS)]
        suffix = f"{stem}_{i + 1}" if i >= len(PAD_STEMS) or PAD_STEMS.count(stem) > 1 else stem
        seen = [f[0] for f in focuses]
        n = i + 1
        while suffix in seen:
            n += 1
            suffix = f"{stem}_{n}"
        focuses.append((suffix, "politics", 7, [("pp", 40)]))
    return {"x": x, "prereq": [anchor_id], "focuses": focuses, "kind": "politics"}


# Focus-id -> (target_tag, [state ids] or "annex_everything") wargoals granted on
# completion. Only canonical vanilla 1.20 state ids confirmed in S3 research are
# used (plus our generated states 9000 Saar / 9001 Northern Schleswig).
WARGAL_BY_FOCUS = {
    "OP_GER_saar_return": ("FRA", [9000]),
    "OP_GER_alsace_return": ("FRA", [28]),
    "OP_GER_danzig_return": ("DAN", [85]),
    "OP_GER_upper_silesia_return": ("POL", [67]),
    "OP_GER_memel_return": ("LIT", [188]),
    "OP_GER_north_schleswig_return": ("DEN", [9001]),
    "OP_GER_anschluss_completed": ("AUS", "annex_everything"),
}


def wargoal_lines(focus_id, indent="\t\t\t"):
    target, gen = WARGAL_BY_FOCUS[focus_id]
    lines = [f"{indent}create_wargoal = {{"]
    lines.append(f"{indent}\ttarget = {target}")
    if gen == "annex_everything":
        lines.append(f"{indent}\ttype = annex_everything")
    else:
        lines.append(f"{indent}\ttype = take_state_focus")
        lines.append(f"{indent}\tgenerator = {{ {' '.join(str(s) for s in gen)} }}")
    lines.append(f"{indent}}}")
    return lines


def write_tree(tag, branches, target=None):
    """branches: list of dicts {x, prereq:[suffixes], mutex:[suffixes], focuses:[(suffix, icon, cost, rewards)], y0}
    Focus ids become OP_<TAG>_<suffix>. Returns (total_count, focus_ids_by_suffix)."""
    fid = {}
    for b in branches:
        for suf, *_ in b["focuses"]:
            fid[suf] = f"OP_{tag}_{suf}"
    if target is not None:
        have = len(fid)
        if have < target:
            anchor = branches[0]["focuses"][-1][0]
            pad = _pad_branch(tag, fid[anchor], target - have, x=max(b["x"] for b in branches) + 2)
            branches = branches + [pad]
            for suf, *_ in pad["focuses"]:
                fid[suf] = f"OP_{tag}_{suf}"
        elif have > target:
            raise ValueError(f"{tag}: {have} focuses exceeds target {target}; trim lists")
    lines = [
        f"# Operation Postern focus tree for {tag} (generated by tools/genlib.py).",
        "# Tree id is unique (postern_<tag>_focus) with a high country score so the",
        "# engine selects this tree instead of the vanilla one at game start.",
        "focus_tree = {",
        f"\tid = postern_{tag.lower()}_focus",
        "\tcountry = { factor = 0 modifier = { add = 100 } }",
        "",
    ]
    ru_loc, en_loc = {}, {}
    for b in branches:
        for idx, spec in enumerate(b["focuses"]):
            suf, icon, cost, rewards = spec[0], spec[1], spec[2], (spec[3] if len(spec) > 3 else None)
            full = fid[suf]
            lines.append("\tfocus = {")
            lines.append(f"\t\tid = {full}")
            lines.append(f"\t\ticon = GFX_postern_focus_{icon}")
            lines.append(f"\t\tcost = {cost}")
            lines.append(f"\t\tx = {b['x']}")
            lines.append(f"\t\ty = {b.get('y0', 0) + idx}")
            if idx == 0:
                for pre in b.get("prereq", []) or []:
                    pid = pre if pre.startswith("OP_") else fid[pre]
                    lines.append(f"\t\tprerequisite = {{ focus = {pid} }}")
                for mx in b.get("mutex", []) or []:
                    mid = mx if mx.startswith("OP_") else fid[mx]
                    lines.append(f"\t\tmutually_exclusive = {{ focus = {mid} }}")
                if b.get("avail"):
                    lines.append(f"\t\tavailable = {{ {b['avail']} }}")
            else:
                prev = fid[b["focuses"][idx - 1][0]]
                lines.append(f"\t\tprerequisite = {{ focus = {prev} }}")
            lines.append("\t\tai_will_do = { factor = 1 }")
            rl = reward_lines(rewards, indent="\t\t\t") if rewards else []
            if full in WARGAL_BY_FOCUS:
                rl += wargoal_lines(full)
            if rl:
                lines.append("\t\tcompletion_reward = {")
                lines += rl
                lines.append("\t\t}")
            lines.append("\t}")
            rname, ename = loc_pair(suf)
            ru_loc[full] = rname
            en_loc[full] = ename
        lines.append("")
    lines.append("}")
    out = MOD / "common" / "national_focus" / f"postern_{tag.lower()}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    write_loc(f"postern_focus_{tag.lower()}", ru_loc, en_loc)
    return len(fid), fid


EVENT_KINDS = [
    # kind: (title_ru_tmpl, title_en_tmpl, desc_ru_tmpl, desc_en_tmpl, optA_ru, optA_en, optB_ru, optB_en, effA, effB)
    ("incident",
     "Инцидент: {s}", "Incident: {s}",
     "{S} вызывает озабоченность в политических кругах. Оппозиция требует объяснений, правительство обещает разбор.",
     "{S} raises concern in political circles. The opposition demands answers; the government promises an inquiry.",
     "Провести расследование", "Order an inquiry", "Сгладить конфликт", "Smooth things over",
     [("pp", 25)], [("stab", 0.03)]),
    ("reform",
     "Реформа: {s}", "Reform: {s}",
     "Правительство объявляет о реформе: {s}. План обсуждают в министерствах и прессе.",
     "The government announces a reform: {s}. The plan is debated in ministries and the press.",
     "Поддержать реформу", "Back the reform", "Отложить решение", "Postpone the decision",
     [("stab", 0.04)], [("pp", 20)]),
    ("scandal",
     "Скандал: {s}", "Scandal: {s}",
     "Скандал вокруг темы «{s}» сотрясает столицу. Газеты публикуют всё новые подробности.",
     "A scandal around {s} shakes the capital. Newspapers publish fresh details daily.",
     "Жёстко отреагировать", "React firmly", "Переждать бурю", "Ride out the storm",
     [("war", 0.03)], [("stab", 0.02)]),
    ("visit",
     "Визит: {s}", "Visit: {s}",
     "Официальный визит по теме «{s}» проходит в деловой, но напряжённой атмосфере.",
     "An official visit concerning {s} takes place in a businesslike but tense atmosphere.",
     "Укрепить договорённости", "Consolidate agreements", "Ограничиться протоколом", "Keep to protocol",
     [("pp", 30)], [("stab", 0.02)]),
    ("economy",
     "Экономика: {s}", "Economy: {s}",
     "Вопрос «{s}» становится экономическим приоритетом сезона и предметом бюджетных споров.",
     "The question of {s} becomes the economic priority of the season and a subject of budget disputes.",
     "Выделить средства", "Allocate funds", "Сэкономить бюджет", "Save the budget",
     [("pp", -20), ("stab", 0.03)], [("pp", 25)]),
    ("drill",
     "Учения: {s}", "Exercises: {s}",
     "Военные приготовления вокруг темы «{s}» привлекают внимание наблюдателей и соседей.",
     "Military preparations around {s} attract the attention of observers and neighbours.",
     "Расширить учения", "Expand the exercises", "Свернуть активность", "Scale back activity",
     [("war", 0.04), ("pp", -15)], [("stab", 0.03)]),
]


def _cap(s):
    return s[0].upper() + s[1:] if s else s


def write_events(tag, events, filename_tag=None):
    """events: list of dicts with keys:
       n (int), kind (index into EVENT_KINDS or None for custom), subj_ru, subj_en,
       title_ru/title_en/desc_ru/desc_en (custom overrides),
       triggered_only (bool), trigger (str), mtth (int months),
       options: [(ru,en,[rewards]), ...] custom.
       pulse: True -> build from kind templates with subj.
    """
    ns = NS[tag] if tag != "WORLD" else "postern_world"
    ft = filename_tag or (tag.lower() if tag != "WORLD" else "world")
    ru_loc, en_loc = {}, {}
    lines = [f"# Operation Postern events for {tag} (generated by tools/genlib.py).",
             f"add_namespace = {ns}", ""]
    for ev in events:
        n = ev["n"]
        if ev.get("pulse"):
            kind = EVENT_KINDS[ev.get("kind_idx", 0) % len(EVENT_KINDS)]
            s_ru, s_en = ev["subj_ru"], ev["subj_en"]
            title_ru, title_en = kind[1].format(s=s_ru), kind[2].format(s=s_en)
            desc_ru = kind[3].format(s=s_ru.lower(), S=_cap(s_ru))
            desc_en = kind[4].format(s=s_en.lower(), S=_cap(s_en))
            options = [(kind[5], kind[6], kind[9]), (kind[7], kind[8], kind[10])]
        else:
            title_ru, title_en = ev["title_ru"], ev["title_en"]
            desc_ru, desc_en = ev["desc_ru"], ev["desc_en"]
            options = ev["options"]
        lines.append("country_event = {")
        lines.append(f"\tid = {ns}.{n}")
        lines.append(f"\ttitle = {ns}.{n}.t")
        lines.append(f"\tdesc = {ns}.{n}.d")
        if ev.get("triggered_only"):
            lines.append("\tis_triggered_only = yes")
        else:
            if ev.get("trigger"):
                lines.append("\ttrigger = {")
                for tl in ev["trigger"].splitlines():
                    lines.append("\t\t" + tl if tl.strip() else tl)
                lines.append("\t}")
            if ev.get("mtth"):
                lines.append(f"\tmtth = {{ months = {ev['mtth']} }}")
        for oi, (oru, oen, oeff) in enumerate(options):
            key = f"{ns}.{n}." + ("a" if oi == 0 else "b" if oi == 1 else chr(97 + oi))
            lines.append("\toption = {")
            lines.append(f"\t\tname = {key}")
            lines.append("\t\tai_chance = { factor = 1 }")
            lines += reward_lines(oeff, indent="\t\t")
            lines.append("\t}")
            ru_loc[key] = oru
            en_loc[key] = oen
        lines.append("}")
        lines.append("")
        ru_loc[f"{ns}.{n}.t"] = title_ru
        en_loc[f"{ns}.{n}.t"] = title_en
        ru_loc[f"{ns}.{n}.d"] = desc_ru
        en_loc[f"{ns}.{n}.d"] = desc_en
    out = MOD / "events" / f"postern_{ft}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    write_loc(f"postern_events_{ft}", ru_loc, en_loc)
    return len(events)


def pulse_list(tag, subjects, start_n=2, first_year=2, mtth_lo=16, mtth_hi=30):
    evs = []
    for i, (s_ru, s_en) in enumerate(subjects):
        evs.append({
            "n": start_n + i, "pulse": True, "kind_idx": i,
            "subj_ru": s_ru, "subj_en": s_en,
            "trigger": f"has_tag = {tag}\ndate > {1936 + first_year}.1.1.1",
            "mtth": mtth_lo + (i * 3) % (mtth_hi - mtth_lo + 1),
        })
    return evs


DECISION_KINDS = [
    [("pp", 50)], [("stab", 0.04)], [("war", 0.04)], [("pp", 30), ("stab", 0.02)],
]


def write_decisions(tag, decisions):
    """decisions: list of (suffix, name_ru, name_en, cost, rewards_or_kind_idx, gate_or_None, once)"""
    cat = f"postern_{tag.lower()}_decisions"
    catpath = MOD / "common" / "decisions" / "categories" / f"postern_{tag.lower()}.txt"
    catpath.parent.mkdir(parents=True, exist_ok=True)
    catpath.write_text(
        f"# Operation Postern decision category for {tag} (generated by tools/genlib.py).\n"
        f"{cat} = {{\n\tpriority = 10\n\tallowed = {{ original_tag = {tag} }}\n}}\n", encoding="utf-8")
    lines = [f"# Operation Postern decisions for {tag} (generated by tools/genlib.py)."]
    ru_loc, en_loc = {}, {}
    for dec in decisions:
        suffix, nru, nen, cost, rewards, gate, once = dec
        if isinstance(rewards, int):
            rewards = DECISION_KINDS[rewards % len(DECISION_KINDS)]
        did = f"OP_{tag}_dec_{suffix}"
        lines += [
            f"{did} = {{",
            f"\tcategory = {cat}",
            "\ticon = GFX_postern_focus_politics",
            f"\tallowed = {{ original_tag = {tag} }}",
        ]
        if gate:
            lines.append(f"\tavailable = {{ {gate} }}")
        lines.append(f"\tcost = {cost}")
        lines.append(f"\tfire_only_once = {'yes' if once else 'no'}")
        lines.append("\tcomplete_effect = {")
        lines += reward_lines(rewards, indent="\t\t")
        lines.append("\t}")
        lines.append("\tai_will_do = { factor = 1 }")
        lines.append("}")
        lines.append("")
        ru_loc[did] = nru
        en_loc[did] = nen
        ru_loc[did + "_desc"] = f"Решение ({tag}): {nru}."
        en_loc[did + "_desc"] = f"Decision ({tag}): {nen}."
    out = MOD / "common" / "decisions" / f"postern_{tag.lower()}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    write_loc(f"postern_dec_{tag.lower()}", ru_loc, en_loc)
    return len(decisions)


def write_extra_ideas(tag, ideas):
    """ideas: list of (suffix, picture_cat, modifier_line, removal_cost, name_ru, name_en, desc_ru, desc_en)"""
    if not ideas:
        return 0
    lines = [f"# Operation Postern extra national spirits for {tag} (S4-S11, generated by tools/genlib.py).",
             "ideas = {", "\tcountry = {"]
    ru_loc, en_loc = {}, {}
    for suffix, pic, modline, rcost, nru, nen, dru, den in ideas:
        iid = f"OP_{tag}_{suffix}"
        lines += [
            f"\t\t{iid} = {{",
            f"\t\t\tallowed = {{ original_tag = {tag} }}",
            "\t\t\tallowed_civil_war = { always = yes }",
            f"\t\t\tpicture = postern_{pic}",
            "\t\t\tmodifier = {",
            f"\t\t\t\t{modline}",
            "\t\t\t}",
            f"\t\t\tremoval_cost = {rcost}",
            "\t\t}",
        ]
        ru_loc[iid] = nru
        en_loc[iid] = nen
        ru_loc[iid + "_desc"] = dru
        en_loc[iid + "_desc"] = den
    lines += ["\t}", "}"]
    out = MOD / "common" / "ideas" / f"postern_{tag.lower()}_extra.txt"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_loc(f"postern_{tag.lower()}_extra", ru_loc, en_loc)
    # sprites: append missing GFX_idea_<id> definitions to postern_sprites.gfx
    gfx = MOD / "interface" / "postern_sprites.gfx"
    text = gfx.read_text(encoding="utf-8") if gfx.is_file() else "spriteTypes = {\n}\n"
    add = []
    for suffix, pic, *_ in ideas:
        iid = f"OP_{tag}_{suffix}"
        spr = f"GFX_idea_{iid}"
        if spr not in text:
            add += ["\tspriteType = {",
                    f"\t\tname = {spr}",
                    f"\t\ttexturefile = \"gfx/interface/postern/{pic}.tga\"",
                    "\t}"]
    if add:
        body = text.rstrip()
        assert body.endswith("}")
        body = body[:body.rfind("}")] + "\n".join(add) + "\n}\n"
        gfx.write_text(body, encoding="utf-8")
    return len(ideas)


def write_extra_characters(tag, chars):
    """chars: list of (suffix, role, ideology_or_None, gender, name_ru, name_en, desc_ru, desc_en)
       role: 'leader' or 'advisor'."""
    if not chars:
        return 0
    lines = [f"# Operation Postern extra characters for {tag} (S4-S11, generated by tools/genlib.py).",
             "characters = {"]
    ru_loc, en_loc = {}, {}
    for suffix, role, ideo, gender, nru, nen, dru, den in chars:
        cid = f"{tag}_{suffix}"
        lines.append(f"\t{cid} = {{")
        lines.append(f"\t\tname = {cid}")
        lines.append(f"\t\tgender = {gender}")
        if role == "leader":
            lines += ["\t\tcountry_leader = {",
                      f"\t\t\tideology = {ideo}",
                      f"\t\t\tdesc = {cid}_desc",
                      "\t\t}"]
        else:
            lines += ["\t\tadvisor = {",
                      "\t\t\tslot = political_advisor",
                      f"\t\t\tidea_token = {cid}",
                      "\t\t}"]
        lines.append("\t}")
        ru_loc[cid] = nru
        en_loc[cid] = nen
        ru_loc[cid + "_desc"] = dru
        en_loc[cid + "_desc"] = den
    lines.append("}")
    out = MOD / "common" / "characters" / f"postern_{tag.lower()}_extra.txt"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_loc(f"postern_{tag.lower()}_extch", ru_loc, en_loc)
    return len(chars), [f"{tag}_{c[0]}" for c in chars]


def write_focus_icon_sprites():
    lines = ["# Operation Postern focus icon sprites (S4; generated by tools/genlib.py).",
             "spriteTypes = {"]
    files = {"politics": "reform", "economy": "economy", "military": "military",
             "diplomacy": "diplomacy", "unrest": "unrest", "restriction": "restriction"}
    for cat, fn in files.items():
        lines += ["\tspriteType = {",
                  f"\t\tname = GFX_postern_focus_{cat}",
                  f"\t\ttexturefile = \"gfx/interface/postern/{fn}.tga\"",
                  "\t}"]
    lines.append("}")
    (MOD / "interface" / "postern_focus_icons.gfx").write_text("\n".join(lines) + "\n", encoding="utf-8")
