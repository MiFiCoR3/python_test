# CHANGELOG — Operation Postern

## 1.0.1 (S13)

- Военные цели: ирредентные фокусы GER (Саар 9000, Эльзас 28, Данциг 85, Верхняя Силезия 67, Мемель 188, Сев. Шлезвиг 9001) выдают create_wargoal take_state_focus; аншлюс — annex_everything (таблица WARGAL_BY_FOCUS в genlib.py).
- Авиация: стартовые авиакрылья 26 стран (GER — по канону без ВВС), файлы legacy + BBA через set_air_oob.
- Флот: стартовые флотилии 11 прибрежных столиц (ENG — полная эскадра), формат ship_hull_* 1.20; порты FRA/ITA/RUS требуют province id на живой игре.

# CHANGELOG — Operation Postern

## 1.0.0 (S4–S12)

- Фокусы S4–S10: 1 370 по всем 29 странам (квоты Библии §8, включая DAN 24).
- События: 331 в неймспейсах postern_<страна> (реакции соседей, пульс 1938/1940, мир «Постерн»).
- Решения: 184; идеи OP_*: 138 (123 + 15); персонажи: 168 (127 + 41, все рекрутируются).
- Карта: build_from_vanilla выдаёт локализацию STATE_9000/9001; фикстура 1.20 OK.
- Пакет: один файл pack/OperationPostern.pack.txt (текст + бинарники base64).

## 0.3.0-s3 — 2026-12-24

- S3: стартовые истории 29 игровых тегов (`history/countries/`): столицы 1936,
  рекрутирование персонажей S2 до `set_politics`, популярности суммой 100,
  стартовые идеи, технологии, стабильность/вар-сппорт по Библии §6.
- Безземельные заглушки SOV/SPR (штаты уходят тегам RUS/SPA через `bulk_transfer`
  в `tools/state_overrides.json`; генератор карты `bulk_transfer` поддерживает).
- Сухопутные OOB 29 армий (446 дивизий по Библии §6), DAN — без армии по канону.
- Закладка 1936 (`common/bookmarks/postern_1936.txt`) + глобальная локализация закладки.
- Синтетические флаги TGA всех 31 тегов в размерах 82x52 / 41x26 / 10x7 (93 файла).
- Таблица штатов v2 по фактическим ID 1.20 (Эльзас 28, Мосельланд 42, Гольштейн 58,
  Верхняя Силезия 67, Бессарабия 78, Буковина 80, Данциг 85, Познань 86,
  Станиславов 89, Львов 91, Мемель 188, Gdynia 807); docs/MAP_CHANGES.md уточнён.
- `tools/generate_s3_content.py`; синтетическая сборка карты: build=0, verify --map OK.
- См. `docs/S3_NOTES.md`.

# Changelog — Operation Postern

## 0.2.0-s2 — 2026-12-24

- S2: тег DAN аддитивным файлом `common/country_tags/zz_postern_countries.txt`
  + `common/countries/Danzig.txt` (без перетирания ванильных тегов и colors.txt).
- 127 персонажей для 29 тегов (`common/characters/postern_<tag>.txt`),
  только ванильные подтипы идеологий; без `nazism`/`gen_nazism`, фашист Германии — вымышленный Ансельм Раух.
- 123 национальные идеи `OP_<TAG>_*` (`common/ideas/postern_<tag>.txt`) + спрайты
  `GFX_idea_OP_*` в `interface/postern_sprites.gfx` на 6 сгенерированных TGA-иконках 64x64.
- Локализация S2: 29 пар ru/en с BOM (персонажи, идеи, имя страны DAN).
- `common/on_actions/postern_on_actions.txt`: стартовые country flags для будущих этапов.
- `tools/generate_s2_content.py` + проверки в `tools/verify.py`
  (дубли персонажей, recruit_character, обязательные loc-ключи, цель тега DAN).
- См. `docs/S2_NOTES.md`.

## 0.1.0-s1 — 2026-12-24

- S1: структура поставки `OperationPostern/` + `OperationPostern.mod`,
  `descriptor.mod` с `supported_version="1.20.*"` (без `replace_path`).
- `tools/build_from_vanilla.py` + `tools/state_overrides.json`: генерация
  ваниль-зависимых файлов штатов из установленной игры 1.20 (transfer/split,
  новые штаты (id 9000/9001), деление VP/построек/ресурсов/manpower, отчёт).
- `tools/verify.py`: валидатор (id, ссылки фокусов/идей/событий, штаты и
  провинции, локализация ru/en + BOM, флаги, `--map`).
- `tools/unpack.py`, `tools/make_pack.py`, `tools/install.sh`, `tools/install.bat`.
- `docs/MAP_CHANGES.md`: таблица изменений карты 1936 по канону Промта №2,
  включая мандаты по бывшим германским колониям.
- `docs/WORLD_BIBLE.md`: Библия мира (Этап 1) с пометкой о приоритете Промта №2 по карте.
- Сгенерированный `thumbnail.png` (460x215).
