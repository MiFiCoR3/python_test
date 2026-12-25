#!/usr/bin/env python3
"""Validate the Operation Postern mod folder.

Usage:
    python tools/verify.py --mod OperationPostern
    python tools/verify.py --mod OperationPostern --game "<path to Hearts of Iron IV>"
    python tools/verify.py --mod OperationPostern --game "<path>" --map

Checks (errors fail the run; warnings do not):
  * descriptor.mod exists, supported_version="1.20.*", no replace_path anywhere in the mod;
  * Clausewitz brace balance in every .txt of the mod;
  * duplicate focus ids; prerequisite / mutually_exclusive references resolve;
  * duplicated event ids and namespaces declared exactly once per file (warning-level for namespaces);
  * add_idea / has_idea / OP_* idea references resolve to defined ideas or focuses;
  * history/states: duplicate state ids, province in more than one mod state,
    empty states, victory_points provinces inside the state, owner/cores in country_tags;
  * localisation: UTF-8 BOM, header, duplicate keys, RU/EN key sets identical per file pair;
  * flags: for every tag with a history/countries file, the three TGA flag paths exist
    (only checked for tags that already have history files).

With --map only the map/state checks run (missing generated states is an error there,
so the mode is meaningful after build_from_vanilla.py has been run).

Exit code 0 prints OK (warnings allowed); exit code 1 lists errors with file and line.
"""

import argparse
import re
import sys
from pathlib import Path

# Reuse the Clausewitz parser/serializer contract from build_from_vanilla.py.
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from build_from_vanilla import parse_text, get_blocks, get_first, get_scalars, bare_ints
except Exception:  # pragma: no cover - verify must still run standalone-ish
    parse_text = None


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def strip_comments_and_strings(text):
    """Return text with comments removed and string contents blanked (for brace counting)."""
    out = []
    i = 0
    in_str = False
    while i < len(text):
        ch = text[i]
        if in_str:
            if ch == "\\":
                i += 2
                continue
            if ch == '"':
                in_str = False
            out.append(" ")
            i += 1
            continue
        if ch == '"':
            in_str = True
            out.append(" ")
        elif ch == "#":
            while i < len(text) and text[i] != "\n":
                i += 1
            continue
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def check_braces(path, rep):
    try:
        text = path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError as exc:
        rep.err(f"{path}: cannot read ({exc})")
        return
    cleaned = strip_comments_and_strings(text)
    depth = 0
    for lineno, line in enumerate(cleaned.splitlines(), 1):
        depth += line.count("{") - line.count("}")
        if depth < 0:
            rep.err(f"{path}:{lineno}: closing brace without a matching opening brace")
            return
    if depth != 0:
        rep.err(f"{path}: unbalanced braces (final depth {depth})")


def read_clean(path):
    try:
        return strip_comments_and_strings(path.read_text(encoding="utf-8-sig", errors="replace"))
    except OSError:
        return ""


def line_of(text, index):
    return text.count("\n", 0, index) + 1


# --------------------------------------------------------------------------
# Focuses / ideas / events
# --------------------------------------------------------------------------

ID_RE = re.compile(r"(?<![A-Za-z0-9_.-])id\s*=\s*([A-Za-z0-9_.-]+)")
REF_BLOCK_RE = re.compile(r"(prerequisite|mutually_exclusive)\s*=\s*\{([^}]*)\}", re.S)
FOCUS_REF_RE = re.compile(r"focus\s*=\s*([A-Za-z0-9_.-]+)")
EVENT_ID_RE = re.compile(r"^\s*id\s*=\s*(postern_[a-z0-9_]+\.\d+)\s*$", re.M)
NAMESPACE_RE = re.compile(r"add_namespace\s*=\s*([A-Za-z0-9_.-]+)")


def collect_focus_ids(mod, rep):
    ids = {}
    fdir = mod / "common" / "national_focus"
    files = sorted(fdir.rglob("*.txt")) if fdir.is_dir() else []
    for path in files:
        text = read_clean(path)
        for m in ID_RE.finditer(text):
            fid = m.group(1)
            loc = f"{path}:{line_of(text, m.start())}"
            if fid in ids:
                rep.err(f"duplicate focus id '{fid}' defined at {ids[fid]} and {loc}")
            else:
                ids[fid] = loc
    return ids, files


def check_focus_refs(files, focus_ids, rep):
    for path in files:
        text = read_clean(path)
        for m in REF_BLOCK_RE.finditer(text):
            kind, body = m.group(1), m.group(2)
            refs = FOCUS_REF_RE.findall(body)
            if not refs:
                refs = [t for t in re.split(r"\s+", body.strip()) if t and t != "="]
            for ref in refs:
                if ref not in focus_ids:
                    rep.err(f"{path}:{line_of(text, m.start())}: {kind} references unknown focus '{ref}'")


def collect_idea_ids(mod):
    ids = {}
    idir = mod / "common" / "ideas"
    files = sorted(idir.rglob("*.txt")) if idir.is_dir() else []
    if parse_text is None:
        return ids, files
    for path in files:
        try:
            nodes = parse_text(path.read_text(encoding="utf-8-sig", errors="replace"))
        except Exception:
            continue
        # Ideas are block keys inside ideas = { country = { ... } }.
        # Collect every OP_* block key at any depth (our national spirits),
        # plus depth-0/1 keys for compatibility with other idea files.
        def walk(node_list, depth):
            for k, v in node_list:
                if isinstance(v, list) and k and re.fullmatch(r"[A-Za-z0-9_.-]+", str(k)):
                    if str(k).startswith("OP_") or depth <= 1:
                        ids.setdefault(str(k), str(path))
                    walk(v, depth + 1)
        walk(nodes, 0)
    return ids, files


IDEA_REF_RE = re.compile(r"(?:add_idea|remove_idea|has_idea|idea)\s*=\s*([A-Za-z0-9_.-]+)")
ADD_IDEAS_BLOCK_RE = re.compile(r"add_ideas\s*=\s*\{([^}]*)\}", re.S)


def check_idea_refs(mod, idea_ids, focus_ids, rep):
    known = set(idea_ids) | set(focus_ids)
    txt_files = sorted(mod.rglob("*.txt"))
    for path in txt_files:
        if "common/ideas" in path.as_posix():
            continue
        text = read_clean(path)
        refs = [(m.group(1), m.start()) for m in IDEA_REF_RE.finditer(text)]
        for m in ADD_IDEAS_BLOCK_RE.finditer(text):
            for tok in re.split(r"\s+", m.group(1).strip()):
                if tok:
                    refs.append((tok, m.start()))
        for ref, pos in refs:
            if ref.startswith("OP_") and ref not in known:
                rep.err(f"{path}:{line_of(text, pos)}: reference to unknown idea '{ref}'")


def check_events(mod, rep):
    ids = {}
    ns_seen = {}
    edir = mod / "events"
    files = sorted(edir.rglob("*.txt")) if edir.is_dir() else []
    for path in files:
        text = read_clean(path)
        for m in NAMESPACE_RE.finditer(text):
            ns = m.group(1)
            if ns in ns_seen and ns_seen[ns] != path:
                rep.warn(f"namespace '{ns}' declared in both {ns_seen[ns]} and {path}")
            ns_seen[ns] = path
        for m in EVENT_ID_RE.finditer(text):
            eid = m.group(1)
            loc = f"{path}:{line_of(text, m.start())}"
            if eid in ids:
                rep.err(f"duplicate event id '{eid}' at {ids[eid]} and {loc}")
            else:
                ids[eid] = loc
                ns = eid.split(".")[0]
                if ns not in ns_seen:
                    rep.warn(f"{path}: event '{eid}' used but namespace '{ns}' is never declared with add_namespace")
    return ids


def gather_loc_keys(mod, lang):
    keys = {}
    ldir = mod / "localisation" / lang
    if ldir.is_dir():
        for path in sorted(ldir.glob("*.yml")):
            _bom, _header, file_keys, _dups = load_loc_file(path)
            for key in file_keys:
                keys.setdefault(key, path)
    return keys


def collect_op_keys(path):
    """All OP_* block keys anywhere in a Clausewitz file (our ideas)."""
    found = set()
    if parse_text is None:
        return found
    try:
        nodes = parse_text(path.read_text(encoding="utf-8-sig", errors="replace"))
    except Exception:
        return found

    def walk(node_list):
        for k, v in node_list:
            if isinstance(v, list):
                if k and str(k).startswith("OP_"):
                    found.add(str(k))
                walk(v)
    walk(nodes)
    return found


def check_characters_and_country_tags(mod, rep):
    # country_tags targets must exist inside the mod (e.g. DAN -> countries/Danzig.txt)
    tdir = mod / "common" / "country_tags"
    if tdir.is_dir():
        for path in sorted(tdir.glob("*.txt")):
            text = read_clean(path)
            for m in re.finditer(r"\b([A-Z0-9]{3})\s*=\s*\"([^\"]+)\"", text):
                target = mod / "common" / m.group(2)
                if not target.is_file():
                    rep.err(f"{path}: country tag {m.group(1)} points to missing file {target}")
    # characters: ids defined in common/characters, duplicates are errors
    char_ids = {}
    cdir = mod / "common" / "characters"
    char_files = sorted(cdir.rglob("*.txt")) if cdir.is_dir() else []
    postern_char_ids = set()
    if parse_text is not None:
        for path in char_files:
            try:
                nodes = parse_text(path.read_text(encoding="utf-8-sig", errors="replace"))
            except Exception as exc:
                rep.err(f"{path}: parse failed ({exc!r})")
                continue
            for block in get_blocks(nodes, "characters"):
                for k, v in block:
                    if isinstance(v, list) and k:
                        if str(k) in char_ids:
                            rep.err(f"duplicate character id '{k}' in {char_ids[str(k)]} and {path}")
                        char_ids[str(k)] = path
                        if path.name.startswith("postern_"):
                            postern_char_ids.add(str(k))
    # recruit_character references (history files arrive in S3) must resolve
    hdir = mod / "history" / "countries"
    if hdir.is_dir():
        for path in sorted(hdir.glob("*.txt")):
            text = read_clean(path)
            for m in re.finditer(r"recruit_character\s*=\s*([A-Za-z0-9_.-]+)", text):
                if m.group(1) not in char_ids:
                    rep.err(f"{path}:{line_of(text, m.start())}: recruit_character references unknown character '{m.group(1)}'")
    # our postern characters/ideas must have name + _desc localisation in RU and EN
    ru_keys = gather_loc_keys(mod, "russian")
    en_keys = gather_loc_keys(mod, "english")
    required = set(postern_char_ids)
    for cid in postern_char_ids:
        required.add(f"{cid}_desc")
    idir = mod / "common" / "ideas"
    if idir.is_dir():
        for path in sorted(idir.glob("postern_*.txt")):
            for oid in collect_op_keys(path):
                required.add(oid)
                required.add(f"{oid}_desc")
    for key in sorted(required):
        if key not in ru_keys:
            rep.err(f"localisation: key '{key}' (postern character/idea) missing in russian")
        if key not in en_keys:
            rep.err(f"localisation: key '{key}' (postern character/idea) missing in english")
    return char_ids


# --------------------------------------------------------------------------
# States / map
# --------------------------------------------------------------------------

def load_tags(mod, game):
    tags = set()
    tag_files = []
    if game:
        tag_files.append(pathlib_game_tags(game))
    mdir = mod / "common" / "country_tags"
    if mdir.is_dir():
        tag_files += sorted(mdir.glob("*.txt"))
    for path in tag_files:
        if path and Path(path).is_file():
            for line in Path(path).read_text(encoding="utf-8-sig", errors="replace").splitlines():
                m = re.match(r"\s*([A-Za-z0-9]{3})\s*=", line)
                if m:
                    tags.add(m.group(1).upper())
    hdir = mod / "history" / "countries"
    if hdir.is_dir():
        for p in hdir.glob("*.txt"):
            tag = p.name.split(" - ")[0].strip().upper()
            if re.fullmatch(r"[A-Z0-9]{3}", tag):
                tags.add(tag)
    return tags


def pathlib_game_tags(game):
    return Path(game) / "common" / "country_tags" / "00_countries.txt"


def check_states(mod, game, rep, map_only=False):
    tags = load_tags(mod, game)
    sdir = mod / "history" / "states"
    files = sorted(sdir.glob("*.txt")) if sdir.is_dir() else []
    if not files:
        if map_only:
            rep.err(f"{sdir}: no state files found — run tools/build_from_vanilla.py with --game <path> first")
        else:
            rep.warn(f"{sdir}: no generated state files yet (run tools/build_from_vanilla.py before release)")
        return
    if parse_text is None:
        rep.err("internal: Clausewitz parser unavailable (build_from_vanilla must sit next to verify.py)")
        return
    seen_ids = {}
    prov_owner = {}
    for path in files:
        try:
            nodes = parse_text(path.read_text(encoding="utf-8-sig", errors="replace"))
        except Exception as exc:
            rep.err(f"{path}: parse failed ({exc!r})")
            continue
        sid_raw = get_first(nodes, "id")
        try:
            sid = int(sid_raw)
        except (TypeError, ValueError):
            rep.err(f"{path}: missing/invalid state id")
            continue
        if sid in seen_ids:
            rep.err(f"duplicate state id {sid}: {seen_ids[sid]} and {path} (state files must keep vanilla filenames)")
        seen_ids[sid] = path
        prov_block = get_first(nodes, "provinces", [])
        provinces = bare_ints(prov_block) if isinstance(prov_block, list) else []
        if not provinces:
            rep.err(f"{path}: state {sid} has an empty provinces list")
        for pid in provinces:
            if pid in prov_owner:
                rep.err(f"province {pid} appears in two mod states: {prov_owner[pid]} and {path}")
            prov_owner[pid] = path
        hist_blocks = get_blocks(nodes, "history")
        if not hist_blocks:
            rep.err(f"{path}: state {sid} has no history block (owner must live inside history)")
            continue
        hist = hist_blocks[0]
        owner = get_first(hist, "owner")
        if not owner:
            rep.err(f"{path}: state {sid} has no owner in history")
        elif tags and str(owner).upper() not in tags:
            rep.err(f"{path}: state {sid} owner '{owner}' is not a known country tag")
        for core in get_scalars(hist, "add_core_of"):
            if tags and str(core).upper() not in tags:
                rep.err(f"{path}: state {sid} core '{core}' is not a known country tag")
        for vp_block in get_blocks(hist, "victory_points"):
            vals = [v for k, v in vp_block if k is None]
            if vals:
                # bare pairs: province, points, province, points ...
                for i in range(0, len(vals) - 1, 2):
                    try:
                        vpid = int(vals[i])
                    except ValueError:
                        continue
                    if vpid not in provinces:
                        rep.err(f"{path}: victory_points province {vpid} is not inside state {sid}")
            else:
                for k, _v in vp_block:
                    if k is not None and str(k).isdigit() and int(k) not in provinces:
                        rep.err(f"{path}: victory_points province {k} is not inside state {sid}")


# --------------------------------------------------------------------------
# Localisation / flags / descriptor
# --------------------------------------------------------------------------

LOC_LINE_RE = re.compile(r'^\s*([^\s:#]+):\d*\s+"(.*)"\s*(?:#.*)?$')


def load_loc_file(path):
    raw = path.read_bytes()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig", errors="replace")
    keys = {}
    dups = []
    header = None
    for i, line in enumerate(text.splitlines()):
        if header is None and line.strip():
            header = line.strip()
        m = LOC_LINE_RE.match(line)
        if m:
            key = m.group(1)
            if key in keys:
                dups.append((key, i + 1))
            keys[key] = i + 1
    return has_bom, header, keys, dups


def check_localisation(mod, rep):
    pairs = {}
    for lang, suffix in (("russian", "_l_russian.yml"), ("english", "_l_english.yml")):
        ldir = mod / "localisation" / lang
        if not ldir.is_dir():
            continue
        for path in sorted(ldir.glob("*.yml")):
            base = path.name[: -len(suffix)] if path.name.endswith(suffix) else path.stem
            pairs.setdefault(base, {})[lang] = path
    if not pairs:
        rep.warn("no localisation files found yet (expected in localisation/russian and localisation/english)")
        return
    for base, langs in sorted(pairs.items()):
        if "russian" not in langs or "english" not in langs:
            rep.err(f"localisation '{base}': missing {'russian' if 'russian' not in langs else 'english'} twin file")
            continue
        loaded = {}
        for lang, path in langs.items():
            has_bom, header, keys, dups = load_loc_file(path)
            loaded[lang] = keys
            if not has_bom:
                rep.err(f"{path}: missing UTF-8 BOM (HOI4 localisation requires BOM)")
            expected_header = f"l_{lang}:"
            if header != expected_header:
                rep.err(f"{path}: first line must be '{expected_header}', found '{header}'")
            for key, lineno in dups:
                rep.err(f"{path}:{lineno}: duplicate localisation key '{key}'")
        ru, en = set(loaded.get("russian", {})), set(loaded.get("english", {}))
        for key in sorted(ru - en):
            rep.err(f"localisation '{base}': key '{key}' present in russian but missing in english")
        for key in sorted(en - ru):
            rep.err(f"localisation '{base}': key '{key}' present in english but missing in russian")


def check_flags(mod, rep):
    hdir = mod / "history" / "countries"
    if not hdir.is_dir():
        return
    tags = []
    for p in hdir.glob("*.txt"):
        tag = p.name.split(" - ")[0].strip().upper()
        if re.fullmatch(r"[A-Z0-9]{3}", tag):
            tags.append(tag)
    for tag in sorted(set(tags)):
        for rel in (f"gfx/flags/{tag}.tga", f"gfx/flags/medium/{tag}.tga", f"gfx/flags/small/{tag}.tga"):
            if not (mod / rel).is_file():
                rep.err(f"missing flag file: {mod / rel} (TGA, vanilla flag sizes)")


def check_descriptor_and_replace_path(mod, rep):
    desc = mod / "descriptor.mod"
    if not desc.is_file():
        rep.err(f"{desc}: descriptor.mod is missing")
    else:
        text = desc.read_text(encoding="utf-8-sig", errors="replace")
        if 'supported_version="1.20.*"' not in text.replace(" ", ""):
            rep.err(f'{desc}: supported_version="1.20.*" not found')
        if "replace_path" in text:
            rep.err(f"{desc}: replace_path is forbidden in this mod")
    for path in sorted(mod.rglob("*")):
        if path.is_file() and path.suffix.lower() in (".txt", ".mod"):
            try:
                content = path.read_text(encoding="utf-8-sig", errors="replace")
            except OSError:
                continue
            # strip comments before searching so documentation mentions in comments are handled consistently
            if re.search(r"(?m)^\s*replace_path\s*=", strip_comments_and_strings(content)):
                rep.err(f"{path}: replace_path is forbidden in this mod")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Validate the Operation Postern mod")
    ap.add_argument("--mod", default="OperationPostern", help="Mod folder (default: OperationPostern)")
    ap.add_argument("--game", help="Path to the Hearts of Iron IV installation (enables vanilla country_tags checks)")
    ap.add_argument("--map", action="store_true", help="Map-only mode: state checks, missing generated states is an error")
    args = ap.parse_args(argv)

    mod = Path(args.mod)
    rep = Report()
    if not mod.is_dir():
        print(f"ERROR: mod folder not found: {mod}")
        return 1

    if args.map:
        check_states(mod, args.game, rep, map_only=True)
    else:
        check_descriptor_and_replace_path(mod, rep)
        for path in sorted(mod.rglob("*.txt")):
            check_braces(path, rep)
        focus_ids, focus_files = collect_focus_ids(mod, rep)
        check_focus_refs(focus_files, focus_ids, rep)
        idea_ids, _ = collect_idea_ids(mod)
        check_idea_refs(mod, idea_ids, focus_ids, rep)
        check_events(mod, rep)
        check_characters_and_country_tags(mod, rep)
        check_states(mod, args.game, rep, map_only=False)
        check_localisation(mod, rep)
        check_flags(mod, rep)

    for w in rep.warnings:
        print(f"WARNING: {w}")
    if rep.errors:
        print(f"FAIL: {len(rep.errors)} error(s)")
        for e in rep.errors:
            print(f"  ERROR: {e}")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
