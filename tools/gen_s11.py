#!/usr/bin/env python3
"""S11: global (world) events + finalisation (icon sprites, intro on_actions,
recruiting extra characters into histories, quota counts)."""
import re
from pathlib import Path

import genlib as G

MOD = G.MOD
NS = G.NS

# ---------------- world events (postern_world)
def trig_pulse(tag_year=1938):
    return ("OR = {\n"
            "\thas_tag = GER\n"
            "\thas_tag = FRA\n"
            "\thas_tag = ENG\n"
            "\thas_tag = RUS\n"
            "\thas_tag = ITA\n"
            "\thas_tag = POL\n"
            "}\n"
            f"date > {tag_year}.1.1.1")


events = []
subjects = [
    ("Олимпийские игры и политика", "the Olympics and politics"),
    ("Лига Наций и коллективная безопасность", "the League of Nations and collective security"),
    ("гонка вооружений", "the arms race"),
    ("мировая торговля", "world trade"),
    ("беженцы и границы", "refugees and borders"),
    ("радиопропаганда", "radio propaganda"),
    ("колониальные вопросы", "colonial questions"),
    ("военные учения в Европе", "military exercises in Europe"),
    ("дипломатические саммиты", "diplomatic summits"),
    ("нефть и стратегия", "oil and strategy"),
    ("авиация и население", "aviation and civilians"),
    ("морские проливы", "sea straits"),
    ("балканский узел", "the Balkan knot"),
    ("дальневосточный рубеж", "the Far Eastern frontier"),
    ("европейские крепости", "European fortresses"),
    ("мобилизационные планы", "mobilisation plans"),
    ("генеральные штабы", "general staffs"),
    ("общественное мнение", "public opinion"),
    ("экономические санкции", "economic sanctions"),
    ("международное право", "international law"),
    ("тайная дипломатия", "secret diplomacy"),
    ("военная техника", "military technology"),
    ("граничные инциденты", "border incidents"),
    ("мир или война?", "peace or war?"),
]
for i, (s_ru, s_en) in enumerate(subjects):
    events.append({
        "n": 2 + i, "pulse": True, "kind_idx": i,
        "subj_ru": s_ru, "subj_en": s_en,
        "trigger": trig_pulse(1938 if i < 16 else 1940),
        "mtth": 14 + (i * 4) % 26,
    })


def special(n, tru, ten, dru, den, opts):
    return {"n": n, "title_ru": tru, "title_en": ten, "desc_ru": dru, "desc_en": den,
            "triggered_only": True, "options": opts}


events += [
    special(100, "Европа узнаёт о плане Постерн", "Europe Learns of the Postern Plan",
            "Секретный германский план обхода Мажино становится известен Европе. Шок сменяется расчётами.",
            "The secret German plan to bypass the Maginot Line becomes known in Europe. Shock gives way to calculation.",
            [("Оценить последствия", "Assess the consequences", [("pp", 25)])]),
    special(101, "Постерн: Франция отвечает", "Postern: France Responds",
            "Германские войска в Бельгии и Швейцарии грозят тылу линии Мажино. Париж решает: война или мобилизация.",
            "German troops in Belgium and Switzerland threaten the Maginot rear. Paris decides: war or mobilisation.",
            [("Объявить войну Германии", "Declare war on Germany", [("flag", "postern_world_fra_war"), ("war", 0.08)]),
             ("Мобилизовать Мажино", "Mobilise the Maginot Line", [("stab", 0.04), ("war", 0.04)])]),
    special(102, "Постерн: Бельгия под ударом", "Postern: Belgium Struck",
            "Бельгийская граница нарушена. Брюссель выбирает между сопротивлением и горьким нейтралитетом.",
            "The Belgian frontier is violated. Brussels chooses between resistance and bitter neutrality.",
            [("Сопротивляться вторжению", "Resist the invasion", [("war", 0.06)]),
             ("Пропустить войска", "Let the troops pass", [("stab", -0.02)])]),
    special(103, "Постерн: Швейцария и перевалы", "Postern: Switzerland and the Passes",
            "Германские части у швейцарских перевалов. Берн поднимает ополчение.",
            "German units at the Swiss passes. Bern raises the militia.",
            [("Мобилизовать ополчение", "Mobilise the militia", [("war", 0.04), ("stab", 0.03)])]),
    special(104, "Постерн: Лондон решает", "Postern: London Decides",
            "Нарушение бельгийского нейтралитета ставит Британию перед выбором 1914 года.",
            "The violation of Belgian neutrality puts Britain before the choice of 1914.",
            [("Поддержать Францию", "Support France", [("war", 0.06), ("pp", 25)]),
             ("Наблюдать и готовиться", "Watch and prepare", [("pp", 40)])]),
    special(105, "Французский удар: Европа потрясена", "The French Strike: Europe Shocked",
            "Франция ударила через Рейн первой. Европа пересматривает все планы.",
            "France struck across the Rhine first. Europe revises all its plans.",
            [("Пересмотреть планы", "Revise the plans", [("pp", 25), ("war", 0.04)])]),
    special(110, "Русский поход: взгляд на восток", "Russia's March: Eyes to the East",
            "Русские армии на марше на западе. Берлин и Париж переглядываются: кто следующий?",
            "Russian armies march in the west. Berlin and Paris exchange glances: who is next?",
            [("Делать выводы", "Draw conclusions", [("pp", 25)])]),
    special(111, "Война за Проливы", "The War for the Straits",
            "Битва за Проливы становится европейской войной: Чёрное море, Эгеида и судьбы империй.",
            "The battle for the Straits becomes a European war: the Black Sea, the Aegean and the fates of empires.",
            [("Войти в войну за Проливы", "Enter the Straits war", [("war", 0.06)])]),
]
print("WORLD events:", G.write_events("WORLD", events, filename_tag="world"))

# ---------------- focus icon sprites
G.write_focus_icon_sprites()
print("focus icon sprites written")

# ---------------- intro on_actions (startup intro events)
lines = [
    "# Operation Postern intro events on startup (S11, generated by tools/gen_s11.py).",
    "on_actions = {",
    "\ton_startup = {",
    "\t\teffect = {",
]
for tag in ["GER", "RUS", "FRA", "ENG", "ITA", "POL", "CZE", "AUS", "HUN", "ROM", "YUG", "BUL",
            "GRE", "TUR", "SPA", "FIN", "LIT", "LAT", "EST", "SWE", "NOR", "DEN", "HOL", "BEL",
            "SWI", "POR", "IRE", "ALB", "DAN"]:
    lines.append(f"\t\t\t{tag} = {{ country_event = {{ id = {NS[tag]}.1 days = 1 }} }}")
lines.append("\t\t\tENG = { country_event = { id = postern_britain.60 days = 19 } }")
lines += ["\t\t}", "\t}", "}"]
(MOD / "common" / "on_actions" / "postern_intro_on_actions.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("intro on_actions written")

# ---------------- recruit extra characters into histories
hist_dir = MOD / "history" / "countries"
added = 0
for tag in NS:
    extra = MOD / "common" / "characters" / f"postern_{tag.lower()}_extra.txt"
    if not extra.is_file():
        continue
    ids = re.findall(r"^\t([A-Z]{3}_[A-Za-z0-9_]+) =", extra.read_text(encoding="utf-8"), re.M)
    hist = None
    for p in sorted(hist_dir.glob(f"{tag} - *.txt")):
        hist = p
        break
    if hist is None:
        print("WARN no history for", tag)
        continue
    text = hist.read_text(encoding="utf-8")
    new_ids = [c for c in ids if f"recruit_character = {c}" not in text]
    if not new_ids:
        continue
    m = list(re.finditer(r"^recruit_character = .+$", text, re.M))
    if not m:
        continue
    pos = m[-1].end()
    ins = "".join(f"\nrecruit_character = {c}" for c in new_ids)
    hist.write_text(text[:pos] + ins + text[pos:], encoding="utf-8")
    added += len(new_ids)
print(f"extra characters recruited into histories: {added}")

# ---------------- quota counts
QUOTA_FOCUS = {"GER": 108, "RUS": 92, "FRA": 74, "ENG": 68, "ITA": 64, "POL": 58, "CZE": 52,
               "AUS": 44, "HUN": 48, "ROM": 50, "YUG": 52, "BUL": 44, "GRE": 46, "TUR": 54,
               "SPA": 56, "FIN": 48, "LIT": 42, "LAT": 42, "EST": 42, "SWE": 32, "NOR": 28,
               "DEN": 28, "HOL": 32, "BEL": 32, "SWI": 30, "POR": 28, "IRE": 26, "ALB": 26, "DAN": 24}
print("--- focus counts vs quota ---")
bad = []
for tag, q in QUOTA_FOCUS.items():
    p = MOD / "common" / "national_focus" / f"postern_{tag.lower()}.txt"
    c = len(re.findall(rf"^\t\tid = OP_{tag}_", p.read_text(encoding="utf-8"), re.M)) if p.is_file() else 0
    flag = "OK" if c == q else "MISMATCH"
    if c != q:
        bad.append((tag, c, q))
    print(f"{tag}: {c}/{q} {flag}")
ev_txt = MOD / "events"
ev_count = 0
for p in ev_txt.rglob("*.txt"):
    ev_count += len(re.findall(r"^\s*id\s*=\s*postern_[a-z0-9_]+\.\d+", p.read_text(encoding="utf-8"), re.M))
dec_count = 0
for p in (MOD / "common" / "decisions").rglob("*.txt"):
    if "categories" in p.as_posix():
        continue
    dec_count += len(re.findall(r"^OP_[A-Z]+_dec_", p.read_text(encoding="utf-8"), re.M))
idea_count = 0
for p in (MOD / "common" / "ideas").glob("postern_*.txt"):
    idea_count += len(G.defined_idea_ids(p.stem.split("_")[1].upper())) if False else 0
# simpler: count OP_ keys in ideas files directly
idea_ids = set()
for p in (MOD / "common" / "ideas").glob("postern_*.txt"):
    idea_ids.update(re.findall(r"^\t\t(OP_[A-Za-z0-9_]+) =", p.read_text(encoding="utf-8"), re.M))
char_ids = set()
for p in (MOD / "common" / "characters").glob("postern_*.txt"):
    char_ids.update(re.findall(r"^\t([A-Z]{3}_[A-Za-z0-9_]+) =", p.read_text(encoding="utf-8"), re.M))
print(f"events defined: {ev_count} (target >=250, goal 288)")
print(f"decisions defined: {dec_count} (target >=150, goal 174)")
print(f"ideas defined: {len(idea_ids)} (goal 138)")
print(f"characters defined: {len(char_ids)} (goal 168)")
print("focus mismatches:", bad if bad else "none")
