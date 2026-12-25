#!/usr/bin/env python3
"""S13: starting air & naval orders of battle (wiki-verified 1.20 formats).

Air: history files gain the vanilla if/else pattern
    if = { limit = { has_dlc = "By Blood Alone" } set_air_oob = "<TAG>_1936_air_bba" }
    if = { limit = { NOT = { has_dlc = "By Blood Alone" } } set_air_oob = "<TAG>_1936_air_legacy" }
Legacy file uses fighter_equipment_0-style types; BBA file uses
*_plane_airframe_0 types. Wings spawn in the capital state (needs an air base
there in the generated vanilla state files).

Naval (post-1.17 integrated MTG format): set_naval_oob = "<TAG>_1936_naval"
with units/fleet/task_force/ship blocks and ship_hull_*_1 equipment. Only
countries whose capital province is a plausible port city get a fleet;
GER gets neither air nor naval forces (canon: no military aviation idea,
treaty-limited army/navy). Idempotent: re-running does not duplicate lines.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD = ROOT / "OperationPostern"
UNITS = MOD / "history" / "units"
HIST = MOD / "history" / "countries"

# tag -> (capital_state, capital_province, (fighters, cas, tac, naval_bombers), fleet or None)
# fleet: list of (definition, hull_equipment, count, display_name)
DATA = {
    "GER": (64, 6521, (0, 0, 0, 0), None),  # canon: no air force, treaty navy
    "RUS": (219, 6380, (200, 100, 100, 0), None),
    "FRA": (16, 11506, (200, 100, 100, 0), None),
    "ENG": (126, 6103, (200, 0, 100, 50), [
        ("battleship", "ship_hull_heavy_1", 2, "Battleship"),
        ("carrier", "ship_hull_carrier_1", 1, "Carrier"),
        ("heavy_cruiser", "ship_hull_cruiser_1", 4, "Heavy Cruiser"),
        ("light_cruiser", "ship_hull_light_1", 6, "Light Cruiser"),
        ("destroyer", "ship_hull_destroyer_1", 12, "Destroyer"),
        ("submarine", "ship_hull_submarine_1", 4, "Submarine"),
    ]),
    "ITA": (2, 9904, (150, 100, 50, 0), None),
    "POL": (10, 3544, (100, 50, 0, 0), None),
    "CZE": (9, 11542, (100, 50, 0, 0), None),
    "AUS": (4, 11666, (50, 0, 0, 0), None),
    "HUN": (43, 9660, (50, 0, 0, 0), None),
    "ROM": (46, 9617, (100, 50, 0, 0), None),
    "YUG": (107, 11586, (50, 25, 0, 0), None),
    "BUL": (48, 949, (25, 0, 0, 0), None),
    "GRE": (47, 4109, (25, 0, 0, 0), [
        ("light_cruiser", "ship_hull_light_1", 1, "Light Cruiser"),
        ("destroyer", "ship_hull_destroyer_1", 3, "Destroyer"),
        ("submarine", "ship_hull_submarine_1", 1, "Submarine"),
    ]),
    "TUR": (49, 11747, (100, 50, 0, 0), None),
    "SPA": (41, 3938, (100, 50, 0, 0), None),
    "FIN": (111, 11105, (50, 0, 0, 0), [
        ("destroyer", "ship_hull_destroyer_1", 2, "Destroyer"),
        ("submarine", "ship_hull_submarine_1", 1, "Submarine"),
    ]),
    "LIT": (11, 6296, (25, 0, 0, 0), None),
    "LAT": (808, 9340, (25, 0, 0, 0), [
        ("destroyer", "ship_hull_destroyer_1", 1, "Destroyer"),
    ]),
    "EST": (812, 3152, (25, 0, 0, 0), [
        ("destroyer", "ship_hull_destroyer_1", 1, "Destroyer"),
    ]),
    "SWE": (141, 6050, (100, 0, 0, 0), [
        ("heavy_cruiser", "ship_hull_cruiser_1", 1, "Heavy Cruiser"),
        ("destroyer", "ship_hull_destroyer_1", 4, "Destroyer"),
        ("submarine", "ship_hull_submarine_1", 2, "Submarine"),
    ]),
    "NOR": (110, 6115, (25, 0, 0, 0), [
        ("light_cruiser", "ship_hull_light_1", 1, "Light Cruiser"),
        ("destroyer", "ship_hull_destroyer_1", 2, "Destroyer"),
    ]),
    "DEN": (37, 6287, (25, 0, 0, 0), [
        ("light_cruiser", "ship_hull_light_1", 1, "Light Cruiser"),
        ("destroyer", "ship_hull_destroyer_1", 3, "Destroyer"),
        ("submarine", "ship_hull_submarine_1", 2, "Submarine"),
    ]),
    "HOL": (7, 391, (50, 0, 0, 0), [
        ("light_cruiser", "ship_hull_light_1", 1, "Light Cruiser"),
        ("destroyer", "ship_hull_destroyer_1", 2, "Destroyer"),
        ("submarine", "ship_hull_submarine_1", 1, "Submarine"),
    ]),
    "BEL": (6, 516, (25, 0, 0, 0), None),
    "SWI": (3, 9620, (25, 0, 0, 0), None),
    "POR": (112, 11805, (25, 0, 0, 0), [
        ("destroyer", "ship_hull_destroyer_1", 2, "Destroyer"),
        ("submarine", "ship_hull_submarine_1", 1, "Submarine"),
    ]),
    "IRE": (113, 11293, (25, 0, 0, 0), [
        ("destroyer", "ship_hull_destroyer_1", 1, "Destroyer"),
    ]),
    "ALB": (44, 9914, (0, 0, 0, 0), None),
    "DAN": (85, None, (0, 0, 0, 0), None),
}


def air_file(tag, state, counts, kind):
    legacy = ["fighter_equipment_0", "cas_equipment_0", "tac_bomber_equipment_0", "naval_bomber_equipment_0"]
    bba = ["small_plane_airframe_0", "small_plane_airframe_0", "medium_plane_airframe_0", "medium_plane_airframe_0"]
    types = legacy if kind == "legacy" else bba
    lines = [f"# Operation Postern (S13) starting air wings for {tag} ({kind} variant).",
             "air_wings = {", f"\t{state} = {{"]
    for etype, amount in zip(types, counts):
        if amount:
            lines.append(f'\t\t{etype} = {{ owner = "{tag}" amount = {amount} }}')
            lines.append("\t\tstart_experience_factor = 0.3")
    lines.append("\t}")
    lines.append("}")
    return "\n".join(lines) + "\n"


def naval_file(tag, province, fleet):
    lines = [f"# Operation Postern (S13) starting fleet for {tag}.",
             "units = {", "\tfleet = {",
             f'\t\tname = "{tag} Fleet"',
             f"\t\tnaval_base = {province}",
             "\t\ttask_force = {",
             f'\t\t\tname = "{tag} Fleet"',
             f"\t\t\tlocation = {province}"]
    for definition, hull, count, label in fleet:
        for i in range(count):
            lines.append("\t\t\tship = {")
            lines.append(f'\t\t\t\tname = "{tag} {label} {i + 1}"')
            lines.append(f"\t\t\t\tdefinition = {definition}")
            lines.append("\t\t\t\tequipment = {")
            lines.append(f"\t\t\t\t\t{hull} = {{")
            lines.append("\t\t\t\t\t\tamount = 1")
            lines.append(f"\t\t\t\t\t\towner = {tag}")
            lines.append("\t\t\t\t\t}")
            lines.append("\t\t\t\t}")
            lines.append("\t\t\t}")
    lines.append("\t\t}")
    lines.append("\t}")
    lines.append("}")
    return "\n".join(lines) + "\n"


def history_path(tag):
    matches = sorted(HIST.glob(f"{tag} - *.txt"))
    assert len(matches) == 1, (tag, matches)
    return matches[0]


def main():
    n_air = n_nav = n_hist = 0
    for tag, (state, province, counts, fleet) in sorted(DATA.items()):
        block = []
        if any(counts):
            for kind in ("legacy", "bba"):
                name = f"{tag}_1936_air_{kind}.txt"
                (UNITS / name).write_text(air_file(tag, state, counts, kind), encoding="utf-8")
                n_air += 1
            block += ["if = {",
                      '\tlimit = { has_dlc = "By Blood Alone" }',
                      f'\tset_air_oob = "{tag}_1936_air_bba"',
                      "}",
                      "if = {",
                      '\tlimit = { NOT = { has_dlc = "By Blood Alone" } }',
                      f'\tset_air_oob = "{tag}_1936_air_legacy"',
                      "}"]
        if fleet:
            name = f"{tag}_1936_naval.txt"
            (UNITS / name).write_text(naval_file(tag, province, fleet), encoding="utf-8")
            n_nav += 1
            block.append(f'set_naval_oob = "{tag}_1936_naval"')
        if not block:
            continue
        path = history_path(tag)
        text = path.read_text(encoding="utf-8")
        if "set_air_oob" in text or "set_naval_oob" in text:
            print(f"{tag}: history already patched, skipped")
            continue
        header = "\n# --- Operation Postern S13: air/naval OOB ---\n"
        path.write_text(text.rstrip("\n") + "\n" + header + "\n".join(block) + "\n", encoding="utf-8")
        n_hist += 1
    print(f"S13: {n_air} air OOB files, {n_nav} naval OOB files, {n_hist} histories patched")


if __name__ == "__main__":
    main()
