# Operation Postern — delivery repository

Hearts of Iron IV **1.20.\*** alternate-history mod (Germany lost WWI, Russia remains a constitutional monarchy).

- `OperationPostern/` — the mod folder (copy into `Documents/Paradox Interactive/Hearts of Iron IV/mod/`)
- `OperationPostern.mod` — launcher file placed next to the mod folder
- `tools/` — `build_from_vanilla.py` (generates state files from your installed game), `verify.py`, `unpack.py`, `make_pack.py`, `install.sh` / `install.bat`
- `docs/` — `WORLD_BIBLE.md` (world bible), `MAP_CHANGES.md` (1936 map changes)
- `pack/` — generated text package (S12)

Start with `OperationPostern/README.md`. Status: **S3** — skeleton, tags/characters/ideas (S2), starting histories, land OOBs, 1936 bookmark and flags (S3);
generated `history/states/` files require running `build_from_vanilla.py` against an installed 1.20 game. Country content (focus trees etc.) follows in S4–S11.
