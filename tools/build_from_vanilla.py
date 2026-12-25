#!/usr/bin/env python3
"""Generate Operation Postern state-history files from an installed vanilla HOI4 1.20 game.

The mod must NOT guess province lists: every changed history/states file is
copied from the installed game (same filename, same state id) and patched
according to tools/state_overrides.json.  Split states receive a fresh
pinned free ids (9000/9001) and the name STATE_<id>; their province list, manpower,
victory points, resources and province-bound buildings are partitioned
from the parent state.  Strategic regions are never edited (provinces do
not move), they are only read and reported.

Usage:
    python tools/build_from_vanilla.py --game "<path to Hearts of Iron IV>"
    python tools/build_from_vanilla.py --game "<path>" --dry-run --report docs/build_report.md

Exit code 0 = all overrides resolved.  Exit code 2 = the game was read but
some overrides were unresolved (see the printed report / --report file for
the candidate vanilla states and provinces to fix in the JSON).
"""

import argparse
import copy
import json
import os
import re
import sys
from pathlib import Path

# --------------------------------------------------------------------------
# Minimal Clausewitz parser/serializer (ordered nodes, duplicate keys kept)
# Node = list of (key, value); key is str or None (bare list item);
# value is str (scalar) or list[Node] (block).
# --------------------------------------------------------------------------

TOKEN_RE = re.compile(r'\s*(?:#.*?$|"(?:[^"\\]|\\.)*"|[{}=]|[^\s{}="#]+)', re.M | re.S)


def tokenize(text):
    tokens = []
    for m in TOKEN_RE.finditer(text):
        tok = m.group(0).strip()
        if not tok or tok.startswith("#"):
            continue
        if tok in ("{", "}", "="):
            tokens.append(tok)
        elif tok.startswith('"'):
            tokens.append(("str", tok[1:-1].replace('\\"', '"').replace("\\\\", "\\")))
        else:
            tokens.append(("bare", tok))
    return tokens


def parse_nodes(tokens, pos=0):
    nodes = []
    while pos < len(tokens):
        tok = tokens[pos]
        if tok == "}":
            break
        if isinstance(tok, tuple):
            key = tok[1]
            if pos + 1 < len(tokens) and tokens[pos + 1] == "=":
                pos += 2
                if pos < len(tokens) and tokens[pos] == "{":
                    sub, pos = parse_nodes(tokens, pos + 1)
                    if pos < len(tokens) and tokens[pos] == "}":
                        pos += 1
                    nodes.append((key, sub))
                elif pos < len(tokens) and isinstance(tokens[pos], tuple):
                    nodes.append((key, tokens[pos][1]))
                    pos += 1
                else:
                    nodes.append((key, ""))
            else:
                nodes.append((None, key))
                pos += 1
        else:  # stray brace/equals: skip defensively
            pos += 1
    return nodes, pos


def parse_text(text):
    nodes, _ = parse_nodes(tokenize(text))
    return nodes


def parse_file(path):
    return parse_text(path.read_text(encoding="utf-8-sig", errors="replace"))


def fmt_scalar(v):
    v = str(v)
    if v and re.fullmatch(r'[^\s{}="]+', v):
        return v
    return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'


def serialize(nodes, depth=0):
    pad = "\t" * depth
    out = []
    for key, val in nodes:
        if isinstance(val, list):
            out.append(f"{pad}{key} = {{\n")
            out.append(serialize(val, depth + 1))
            out.append(f"{pad}}}\n")
        elif key is None:
            out.append(f"{pad}{fmt_scalar(val)}\n")
        else:
            out.append(f"{pad}{key} = {fmt_scalar(val)}\n")
    return "".join(out)


# --------------------------------------------------------------------------
# Node helpers
# --------------------------------------------------------------------------

def get_blocks(nodes, key):
    return [v for k, v in nodes if k == key and isinstance(v, list)]


def get_scalars(nodes, key):
    return [v for k, v in nodes if k == key and not isinstance(v, list)]


def get_first(nodes, key, default=None):
    for k, v in nodes:
        if k == key:
            return v
    return default


def remove_key(nodes, key):
    return [(k, v) for k, v in nodes if k != key]


def set_entry(nodes, key, value):
    """Replace the first entry with key (or append), mutating the list."""
    for i, (k, v) in enumerate(nodes):
        if k == key:
            nodes[i] = (key, value)
            return nodes
    nodes.append((key, value))
    return nodes


def bare_ints(block):
    vals = []
    for k, v in block or []:
        if k is None and not isinstance(v, list):
            try:
                vals.append(int(v))
            except ValueError:
                pass
    return vals


def set_cores(history, cores):
    kept = [(k, v) for k, v in history if k != "add_core_of"]
    history[:] = kept + [("add_core_of", c) for c in cores]


def partition_pair_block(entries, selected):
    """Split a province-pair block. Handles both '123 1 456 2' (bare pairs)
    and '123 = 1' (key pairs). Returns (old_entries, new_entries) or None."""
    if entries and all(k is None and not isinstance(v, list) for k, v in entries):
        vals = [v for _, v in entries]
        if len(vals) % 2 == 0:
            old, new = [], []
            ok = True
            for i in range(0, len(vals), 2):
                try:
                    pid = int(vals[i])
                except ValueError:
                    ok = False
                    break
                (new if pid in selected else old).extend([(None, vals[i]), (None, vals[i + 1])])
            return (old, new) if ok else None
        return None
    if entries and all(k is not None and str(k).isdigit() for k, _ in entries):
        old = [(k, v) for k, v in entries if int(k) not in selected]
        new = [(k, v) for k, v in entries if int(k) in selected]
        return old, new
    return None


# --------------------------------------------------------------------------
# Vanilla loading
# --------------------------------------------------------------------------

def find_game(explicit):
    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    env = os.environ.get("HOI4_DIR")
    if env:
        candidates.append(Path(env))
    home = Path.home()
    candidates += [
        home / ".steam/steam/steamapps/common/Hearts of Iron IV",
        home / "Library/Application Support/Steam/steamapps/common/Hearts of Iron IV",
        Path("C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV"),
        Path.cwd() / "Hearts of Iron IV",
    ]
    for c in candidates:
        if (c / "history" / "states").is_dir():
            return c
    return None


def load_country_tags(game):
    path = game / "common" / "country_tags" / "00_countries.txt"
    tags = set()
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            m = re.match(r"\s*([A-Za-z0-9]{3})\s*=", line)
            if m:
                tags.add(m.group(1).upper())
    return tags


def load_localisation_names(game):
    """STATE_<id> -> name and province id -> name, from english localisation."""
    state_names, prov_names = {}, {}
    loc_dir = game / "localisation" / "english"
    if not loc_dir.is_dir():
        return state_names, prov_names
    line_re = re.compile(r'^\s*([A-Za-z0-9_.-]+):\d*\s+"(.*)"\s*$')
    for path in sorted(loc_dir.glob("*.yml")):
        try:
            text = path.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            continue
        for line in text.splitlines():
            m = line_re.match(line)
            if not m:
                continue
            key, val = m.group(1), m.group(2)
            sm = re.fullmatch(r"STATE_(\d+)", key)
            if sm:
                state_names.setdefault(int(sm.group(1)), val)
                continue
            pm = re.fullmatch(r"(?:PROV_?)?(\d+)", key)
            if pm:
                prov_names.setdefault(int(pm.group(1)), val)
    return state_names, prov_names


def load_strategic_regions(game):
    prov_region = {}
    sdir = game / "map" / "strategicregions"
    if sdir.is_dir():
        for path in sorted(sdir.glob("*.txt")):
            try:
                nodes = parse_file(path)
            except OSError:
                continue
            rid = get_first(nodes, "id")
            for block in get_blocks(nodes, "provinces"):
                for pid in bare_ints(block):
                    prov_region[pid] = rid
    return prov_region


class StateRecord:
    def __init__(self, filename, nodes, state_names):
        self.filename = filename
        # Real vanilla files wrap everything in a single `state = { ... }` block;
        # synthetic fixtures may omit the wrapper. Normalise to unwrapped nodes
        # and remember to re-wrap on write.
        self.wrapped = (
            len(nodes) == 1 and nodes[0][0] == "state" and isinstance(nodes[0][1], list)
        )
        self.nodes = nodes[0][1] if self.wrapped else nodes
        self.id = int(get_first(self.nodes, "id", 0) or 0)
        self.name_en = state_names.get(self.id, "")
        _provs = get_first(self.nodes, "provinces", [])
        self.provinces = bare_ints(_provs if isinstance(_provs, list) else [])

    def history(self):
        blocks = get_blocks(self.nodes, "history")
        return blocks[0] if blocks else None

    def owner_cores(self):
        hist = self.history()
        if hist is None:
            return None, []
        owner = get_first(hist, "owner")
        cores = get_scalars(hist, "add_core_of")
        return owner, cores


def load_states(game, state_names):
    records = []
    sdir = game / "history" / "states"
    for path in sorted(sdir.glob("*.txt")):
        try:
            nodes = parse_file(path)
        except OSError:
            continue
        rec = StateRecord(path.name, nodes, state_names)
        if rec.id:
            records.append(rec)
    return records


# --------------------------------------------------------------------------
# Matching
# --------------------------------------------------------------------------

def resolve_match(match, states):
    cands = list(states)
    if not match:
        return cands
    sid = match.get("id")
    if sid is not None:
        cands = [r for r in cands if r.id == int(sid)]
    fname = match.get("filename")
    if fname:
        cands = [r for r in cands if r.filename == fname]
    sname = match.get("state_name")
    if sname:
        cands = [r for r in cands if r.name_en.casefold() == str(sname).casefold()]
    any_names = match.get("state_names_any")
    if any_names:
        wanted = {str(n).casefold() for n in any_names}
        cands = [r for r in cands if r.name_en.casefold() in wanted]
    contains = match.get("state_name_contains")
    if contains:
        needle = str(contains).casefold()
        cands = [r for r in cands if needle in r.name_en.casefold() or needle in r.filename.casefold()]
    return cands


def resolve_provinces(entry, record, prov_names):
    """Return (set_of_province_ids, error_message_or_None)."""
    ids = [int(x) for x in entry.get("province_ids", []) or []]
    aliases = [str(a).casefold() for a in entry.get("province_names_contains", []) or []]
    if aliases:
        if not prov_names:
            return set(), ("no province localisation names were found in the vanilla "
                           "localisation; fill province_ids for this entry from the "
                           "candidate list in the build report")
        for pid, name in prov_names.items():
            if any(a in name.casefold() for a in aliases):
                ids.append(pid)
    selected = {pid for pid in ids if pid in record.provinces}
    if not selected:
        return set(), "province selection resolved to no provinces of the matched state"
    if len(selected) == len(record.provinces):
        return set(), "province selection covers the whole state; use a transfer instead of a split"
    return selected, None


def sanitize_filename(name):
    return re.sub(r'[\\/:*?"<>|]', "", name).strip() or "State"


# --------------------------------------------------------------------------
# Operations
# --------------------------------------------------------------------------

class Context:
    def __init__(self, mod_dir, dry_run, max_state_id, existing_filenames):
        self.mod_states_dir = mod_dir / "history" / "states"
        self.dry_run = dry_run
        self.next_new_id = max(900, max_state_id + 1)
        self.existing_filenames = set(existing_filenames)
        self.changed_files = []
        self.provinces_moved = 0
        self.errors = []
        self.warnings = []
        self.report_rows = []
        self.new_state_loc = {}  # new state id -> (en_name, ru_name) for localisation files

    def write_state(self, filename, nodes, wrapped=False):
        if self.dry_run:
            return
        self.mod_states_dir.mkdir(parents=True, exist_ok=True)
        if wrapped:
            nodes = [("state", nodes)]
        (self.mod_states_dir / filename).write_text(serialize(nodes), encoding="utf-8")
        self.changed_files.append(filename)


def scale_numeric(value, fraction):
    try:
        return str(int(round(float(value) * fraction)))
    except (TypeError, ValueError):
        return value


def do_transfer(ctx, entry, record, owner, cores, remove_cores):
    hist = record.history()
    if hist is None:
        ctx.errors.append({"notes": entry.get("notes", ""), "error": f"state {record.filename} has no history block"})
        return False
    before_owner, before_cores = record.owner_cores()
    if owner:
        set_entry(hist, "owner", owner)
    final_cores = list(cores) if cores is not None else [c for c in before_cores if c not in (remove_cores or [])]
    if cores is None and entry.get("add_cores"):
        for c in entry["add_cores"]:
            if c not in final_cores:
                final_cores.append(c)
    set_cores(hist, final_cores)
    ctx.write_state(record.filename, record.nodes, record.wrapped)
    ctx.report_rows.append({
        "action": "transfer", "state": f"{record.id} ({record.name_en})",
        "provinces": f"whole state ({len(record.provinces)} provinces, unchanged)",
        "new_state": "-", "owner": f"{before_owner} -> {owner or before_owner}",
        "cores": ", ".join(final_cores) or "(none)",
        "notes": entry.get("notes", ""),
    })
    return True


def do_split(ctx, entry, record, selected, new_owner, new_cores, old_owner, old_cores):
    total = len(record.provinces)
    fraction = len(selected) / total if total else 0.0
    remaining = [p for p in record.provinces if p not in selected]
    new_id = int(entry.get("new_id") or ctx.next_new_id)
    ctx.next_new_id = max(ctx.next_new_id, new_id + 1)
    ctx.new_state_loc[new_id] = (
        str(entry.get("new_state_name_en") or record.name_en or f"State {new_id}"),
        str(entry.get("new_state_name_ru") or entry.get("new_state_name_en") or record.name_en or f"State {new_id}"),
    )

    new_nodes = copy.deepcopy(record.nodes)
    # --- new state identity / geography ---
    set_entry(new_nodes, "id", str(new_id))
    set_entry(new_nodes, "name", f"STATE_{new_id}")
    set_entry(new_nodes, "provinces", [(None, str(p)) for p in sorted(selected)])
    manpower = get_first(new_nodes, "manpower")
    if manpower is not None:
        set_entry(new_nodes, "manpower", scale_numeric(manpower, fraction))
    for block in get_blocks(new_nodes, "resources"):
        for i, (k, v) in enumerate(block):
            if k is not None and not isinstance(v, list):
                override = (entry.get("resources_new") or {}).get(k)
                block[i] = (k, str(override) if override is not None else scale_numeric(v, fraction))
    # --- old state keeps the remaining provinces ---
    set_entry(record.nodes, "provinces", [(None, str(p)) for p in remaining])
    old_manpower = get_first(record.nodes, "manpower")
    if old_manpower is not None:
        set_entry(record.nodes, "manpower", str(int(old_manpower) - int(scale_numeric(old_manpower, fraction))))
    # --- history: owners, cores, victory points, province buildings ---
    old_hist = record.history()
    new_hist = get_blocks(new_nodes, "history")[0]
    if old_owner:
        set_entry(old_hist, "owner", old_owner)
    if new_owner:
        set_entry(new_hist, "owner", new_owner)
    if old_cores is not None:
        set_cores(old_hist, list(old_cores))
    elif entry.get("remove_old_cores"):
        _, cur = record.owner_cores()
        set_cores(old_hist, [c for c in cur if c not in entry["remove_old_cores"]])
    if new_cores is not None:
        set_cores(new_hist, list(new_cores))
    for old_block, new_block in (
        (get_blocks(old_hist, "victory_points"), get_blocks(new_hist, "victory_points")),
        (get_blocks(old_hist, "buildings"), get_blocks(new_hist, "buildings")),
    ):
        for ob, nb in zip(old_block, new_block):
            part = partition_pair_block(ob, selected)
            if part is not None:
                ob[:] = part[0]
                nb[:] = part[1]
    # --- filenames (old keeps the vanilla filename; new gets <id> - <Name>.txt) ---
    base_name = sanitize_filename(record.name_en or f"STATE_{new_id}")
    new_filename = f"{new_id} - {base_name}.txt"
    suffix = 2
    while new_filename in ctx.existing_filenames:
        new_filename = f"{new_id} - {base_name} ({suffix}).txt"
        suffix += 1
    ctx.existing_filenames.add(new_filename)
    ctx.write_state(record.filename, record.nodes, record.wrapped)
    ctx.write_state(new_filename, new_nodes, record.wrapped)
    ctx.provinces_moved += len(selected)
    new_record = StateRecord(new_filename, new_nodes, {})
    new_record.name_en = record.name_en
    new_record.wrapped = record.wrapped
    ctx.report_rows.append({
        "action": "split", "state": f"{record.id} ({record.name_en})",
        "provinces": f"{total} -> {len(remaining)} kept / {len(selected)} moved: {sorted(selected)}",
        "new_state": f"{new_id} ({new_filename})",
        "owner": f"{old_owner or '(kept)'} / new: {new_owner or '(kept)'}",
        "cores": f"old: {', '.join(get_scalars(old_hist, 'add_core_of')) or '(none)'}; new: {', '.join(get_scalars(new_hist, 'add_core_of')) or '(none)'}",
        "notes": entry.get("notes", ""),
    })
    return new_record


def candidate_summary(records, limit=12):
    parts = [f"{r.id} '{r.name_en}' ({r.filename}, {len(r.provinces)} provinces)" for r in records[:limit]]
    return "; ".join(parts) if parts else "(no candidates)"


def process_entry(ctx, idx, entry, states, prov_names):
    action = entry.get("action", "transfer")
    notes = entry.get("notes", "")
    try:
        if action == "transfer":
            matches = resolve_match(entry.get("match", {}), states)
            if not matches and entry.get("optional"):
                ctx.report_rows.append({"action": action + " (skipped, optional)", "state": "-", "provinces": "-", "new_state": "-", "owner": "-", "cores": "-", "notes": notes})
                return None
            if len(matches) != 1:
                ctx.errors.append({"notes": notes, "error": f"entry {idx}: transfer match resolved to {len(matches)} states: {candidate_summary(matches)}"})
                return None
            rec = matches[0]
            if do_transfer(ctx, entry, rec, entry.get("owner"), entry.get("cores"), entry.get("remove_cores")):
                return rec
            return None

        if action == "split":
            matches = resolve_match(entry.get("match", {}), states)
            if not matches and entry.get("optional"):
                ctx.report_rows.append({"action": action + " (skipped, optional)", "state": "-", "provinces": "-", "new_state": "-", "owner": "-", "cores": "-", "notes": notes})
                return None
            if len(matches) != 1:
                ctx.errors.append({"notes": notes, "error": f"entry {idx}: split match resolved to {len(matches)} states: {candidate_summary(matches)}"})
                return None
            rec = matches[0]
            selected, err = resolve_provinces(entry, rec, prov_names)
            if err:
                prov_list = ", ".join(f"{p} ({prov_names.get(p, '?')})" for p in rec.provinces)
                ctx.errors.append({"notes": notes, "error": f"entry {idx}: {err}. Candidate provinces of state {rec.id}: {prov_list}"})
                return None
            new_rec = do_split(ctx, entry, rec, selected, entry.get("new_owner"), entry.get("new_cores"),
                               entry.get("old_owner"), entry.get("old_cores"))
            if new_rec is not None:
                states.append(new_rec)
            return new_rec

        if action == "transfer_or_split":
            exact = resolve_match({"state_names_any": entry.get("match_names_any", [])}, states)
            if len(exact) == 1:
                rec = exact[0]
                if do_transfer(ctx, entry, rec, entry.get("owner"), entry.get("cores"), entry.get("remove_cores")):
                    return rec
                return None
            if len(exact) > 1:
                ctx.errors.append({"notes": notes, "error": f"entry {idx}: transfer_or_split exact-name match is ambiguous: {candidate_summary(exact)}"})
                return None
            combined = resolve_match({"state_name_contains": entry.get("combined_contains", "__none__")}, states)
            if len(combined) != 1:
                ctx.errors.append({"notes": notes, "error": f"entry {idx}: no exact state and combined match resolved to {len(combined)} states: {candidate_summary(combined)}"})
                return None
            rec = combined[0]
            selected, err = resolve_provinces(entry, rec, prov_names)
            if err:
                prov_list = ", ".join(f"{p} ({prov_names.get(p, '?')})" for p in rec.provinces)
                ctx.errors.append({"notes": notes, "error": f"entry {idx}: split fallback failed: {err}. Candidate provinces of state {rec.id}: {prov_list}"})
                return None
            new_rec = do_split(ctx, entry, rec, selected, entry.get("owner"), entry.get("cores"),
                               entry.get("old_owner"), entry.get("old_cores"))
            if new_rec is not None:
                states.append(new_rec)
            return new_rec

        if action == "bulk_transfer":
            from_owner = str(entry.get("from_owner", "")).upper()
            to_owner = str(entry.get("to_owner", "")).upper()
            core_map = {str(k).upper(): str(v).upper() for k, v in (entry.get("core_map") or {}).items()}
            count = 0
            moved_provinces = 0
            for rec in list(states):
                hist = rec.history()
                if hist is None:
                    continue
                owner, cores = rec.owner_cores()
                if str(owner or "").upper() != from_owner:
                    continue
                set_entry(hist, "owner", to_owner)
                new_cores = []
                for core in cores:
                    mapped = core_map.get(str(core).upper(), core)
                    if mapped not in new_cores:
                        new_cores.append(mapped)
                set_cores(hist, new_cores)
                # map claims the same way when present
                claims = get_scalars(hist, "add_claim_of")
                if claims:
                    kept = [(k, v) for k, v in hist if k != "add_claim_of"]
                    hist[:] = kept + [("add_claim_of", core_map.get(str(c).upper(), c)) for c in claims]
                ctx.write_state(rec.filename, rec.nodes, rec.wrapped)
                count += 1
                moved_provinces += len(rec.provinces)
            ctx.report_rows.append({
                "action": "bulk_transfer", "state": f"all states owned by {from_owner}",
                "provinces": f"{count} states, {moved_provinces} provinces (unchanged lists)",
                "new_state": "-", "owner": f"{from_owner} -> {to_owner}",
                "cores": "mapped by core_map: " + ", ".join(f"{k}->{v}" for k, v in core_map.items()),
                "notes": notes,
            })
            return None

        ctx.errors.append({"notes": notes, "error": f"entry {idx}: unknown action '{action}'"})
        return None
    except Exception as exc:  # keep going so the report shows every problem at once
        ctx.errors.append({"notes": notes, "error": f"entry {idx}: exception {exc!r}"})
        return None


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description="Build Operation Postern state files from vanilla HOI4 1.20")
    ap.add_argument("--game", help="Path to the Hearts of Iron IV installation (or set HOI4_DIR)")
    ap.add_argument("--mod", default="OperationPostern", help="Mod folder to write into (default: OperationPostern)")
    ap.add_argument("--overrides", help="state_overrides.json path (default: next to this script)")
    ap.add_argument("--dry-run", action="store_true", help="Resolve and report only; write nothing")
    ap.add_argument("--report", help="Write a Markdown build report to this path")
    args = ap.parse_args(argv)

    game = find_game(args.game)
    if game is None:
        print("ERROR: Hearts of Iron IV installation not found. Pass --game \"<path>\" or set HOI4_DIR.", file=sys.stderr)
        return 2
    for required in ("history/states", "common/country_tags/00_countries.txt", "map/strategicregions"):
        if not (game / required).exists():
            print(f"ERROR: '{game}' does not look like a HOI4 installation (missing {required}).", file=sys.stderr)
            return 2

    overrides_path = Path(args.overrides) if args.overrides else Path(__file__).resolve().parent / "state_overrides.json"
    if not overrides_path.is_file():
        print(f"ERROR: overrides file not found: {overrides_path}", file=sys.stderr)
        return 2
    overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
    mod_tags = {t.upper() for t in overrides.get("mod_tags", [])}

    tags = load_country_tags(game)
    state_names, prov_names = load_localisation_names(game)
    prov_region = load_strategic_regions(game)
    states = load_states(game, state_names)
    if not states:
        print(f"ERROR: no vanilla states found under {game}/history/states", file=sys.stderr)
        return 2
    max_id = max(r.id for r in states)
    print(f"Game: {game}")
    print(f"Vanilla states loaded: {len(states)} (max id {max_id}); province names: {len(prov_names)}; strategic-region provinces: {len(prov_region)}")

    initial_state_count = len(states)
    mod_dir = Path(args.mod)
    # History filename sanity: the engine keys history files by the first three
    # letters (the tag); warn when a mod history tag is unknown to vanilla or
    # when several mod files compete for the same tag.
    game_hist_dir = game / "history" / "countries"
    game_hist_tags = {}
    if game_hist_dir.is_dir():
        for p in sorted(game_hist_dir.glob("*.txt")):
            game_hist_tags.setdefault(p.name[:3].upper(), []).append(p.name)
    mod_hist_dir = mod_dir / "history" / "countries"
    if mod_hist_dir.is_dir():
        mod_hist_tags = {}
        for p in sorted(mod_hist_dir.glob("*.txt")):
            mod_hist_tags.setdefault(p.name[:3].upper(), []).append(p.name)
        for tag, files in sorted(mod_hist_tags.items()):
            if tag not in game_hist_tags:
                print(f"WARNING: mod history tag {tag} {files} has no vanilla history file (new tag expected only for DAN)")
            elif len(files) > 1:
                print(f"WARNING: multiple mod history files for tag {tag}: {files} (vanilla: {game_hist_tags[tag]})")
            elif files[0] != game_hist_tags[tag][0]:
                print(f"WARNING: history filename for {tag} is '{files[0]}', vanilla uses '{game_hist_tags[tag][0]}' (tag prefix still loads, but overwrite is cleaner)")
    ctx = Context(mod_dir, args.dry_run, max_id, [r.filename for r in states])
    for idx, entry in enumerate(overrides.get("states", [])):
        process_entry(ctx, idx, entry, states, prov_names)

    # Localisation for new split states (STATE_<id> keys), appended to mod loc files.
    if ctx.new_state_loc and not args.dry_run:
        def _esc(s):
            return s.replace("\\", "\\\\").replace('"', '\\"')
        for lang, hdr, idx_ in (("english", "l_english:", 0), ("russian", "l_russian:", 1)):
            loc_path = mod_dir / "localisation" / lang / f"postern_states_l_{lang}.yml"
            loc_path.parent.mkdir(parents=True, exist_ok=True)
            existing = ""
            have = set()
            if loc_path.is_file():
                existing = loc_path.read_text(encoding="utf-8-sig")
                have = set(re.findall(r"^\s*(STATE_\d+)\s*:", existing, re.M))
            fresh = [(sid, names[idx_]) for sid, names in sorted(ctx.new_state_loc.items()) if f"STATE_{sid}" not in have]
            if fresh:
                block = "".join(f' STATE_{sid}:0 "{_esc(name)}"\n' for sid, name in fresh)
                if not existing.strip():
                    loc_path.write_bytes(b"\xef\xbb\xbf" + f"{hdr}\n{block}".encode("utf-8"))
                else:
                    if not existing.endswith("\n"):
                        existing += "\n"
                    loc_path.write_text(existing + block, encoding="utf-8-sig")
                print(f"Localisation for {len(fresh)} new state(s) written: {loc_path}")

    unknown_owners = set()
    for row in ctx.report_rows:
        for owner in re.findall(r"\b([A-Z]{3})\b", row["owner"]):
            if owner not in tags and owner not in mod_tags:
                unknown_owners.add(owner)
    for owner in sorted(unknown_owners):
        ctx.warnings.append(f"owner/core tag '{owner}' is not in vanilla country_tags and not declared in mod_tags (expected from a later stage?)")

    print(f"\nChanged files {'(dry-run, not written)' if args.dry_run else 'written'}: {len(ctx.changed_files)}")
    for fn in ctx.changed_files:
        print(f"  {fn}")
    print(f"Provinces moved into new states: {ctx.provinces_moved}")
    print(f"Strategic regions: untouched (provinces unchanged); {len(prov_region)} provinces mapped before/after identically.")
    for w in ctx.warnings:
        print(f"WARNING: {w}")
    if ctx.errors:
        print(f"\nUnresolved entries: {len(ctx.errors)}")
        for e in ctx.errors:
            print(f"  ERROR: {e['error']}")
            if e.get("notes"):
                print(f"         note: {e['notes']}")

    if args.report:
        lines = [
            "# Operation Postern — build_from_vanilla report",
            "",
            f"- Game: `{game}`",
            f"- Vanilla states loaded: {initial_state_count} (max id {max_id})",
            f"- Changed files: {len(ctx.changed_files)}",
            f"- Provinces moved into new states: {ctx.provinces_moved}",
            f"- Unresolved entries: {len(ctx.errors)}",
            "",
        ]
        if ctx.warnings:
            lines += ["## Warnings", ""] + [f"- {w}" for w in ctx.warnings] + [""]
        if ctx.errors:
            lines += ["## Unresolved entries", ""] + [f"- `{e['error']}`" for e in ctx.errors] + [""]
        lines += [
            "## Applied changes", "",
            "| Action | Vanilla state | Provinces | New state | Owner | Cores | Notes |",
            "|---|---|---|---|---|---|---|",
        ]
        for r in ctx.report_rows:
            cells = [r["action"], r["state"], r["provinces"], r["new_state"], r["owner"], r["cores"], r["notes"]]
            lines.append("| " + " | ".join(str(c).replace("|", "\\|") for c in cells) + " |")
        lines.append("")
        report_path = Path(args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text("\n".join(lines), encoding="utf-8")
        print(f"Report written: {report_path}")

    return 2 if ctx.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
