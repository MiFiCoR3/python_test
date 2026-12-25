# Operation Postern — S2 notes (country_tags, countries, characters, ideas, on_actions)

## Сделано в S2

- **Тег DAN:** новый файл `OperationPostern/common/country_tags/zz_postern_countries.txt` со строкой
  `DAN = "countries/Danzig.txt"`. Файлы в `common/country_tags/` загружаются аддитивно и мерджатся
  с ванильным `00_countries.txt`, поэтому ванильные теги не теряются и полная копия ванильного
  файла не нужна. Определение страны: `OperationPostern/common/countries/Danzig.txt`
  (`western_european_gfx`, `western_european_2d`, цвет) — без `common/countries/colors.txt`,
  чтобы не перетереть ванильные цвета всех стран.
- **Персонажи:** 127 персонажей для 29 тегов (28 европейских + DAN) в
  `OperationPostern/common/characters/postern_<tag>.txt`, формат `characters = { TAG_name = { name, gender, country_leader/advisor } }`.
  Типы идеологий — только ванильные подтипы (conservatism, liberalism, socialism, populism, marxism,
  fascism_ideology, falangism, rexism, despotism, oligarchism, moderatism, centrism); подтипы
  nazism/gen_nazism и реальные нацистские лидеры не используются. Германский фашист — вымышленный Ансельм Раух.
- **Портреты:** ссылки на `GFX_*` в персонажах S2 отсутствуют намеренно: движок присваивает случайные
  генерические портреты из ванильных пулов `portraits/*.txt` после старта. Риск: у DAN пула может не быть —
  проверить на игре в S12, при необходимости сделать DAN-портреты отдельными файлами.
- **Идеи (национальные духи):** 123 идеи `OP_<TAG>_<имя>` в `OperationPostern/common/ideas/postern_<tag>.txt`,
  формат `ideas = { country = { ... } }`, `allowed = { original_tag = ... }`,
  `allowed_civil_war = { always = yes }`, модификаторы только `political_power_gain`,
  `stability_factor`, `war_support_factor`. Для каждой идеи определён спрайт
  `GFX_idea_OP_<TAG>_<имя>` в `OperationPostern/interface/postern_sprites.gfx`, указывающий на один из
  шести сгенерированных TGA-иконок 64×64 в `gfx/interface/postern/`.
- **Локализация:** 29 пар файлов ru/en (`postern_<tag>_l_russian.yml` / `_l_english.yml`), UTF-8 с BOM;
  ключи: имена и `_desc` персонажей, имена и `_desc` идей, имя страны DAN (`DAN`).
- **on_actions:** `on_startup` ставит стартовые country flags (`postern_ger_path_open`,
  `postern_rus_cliques_initialized`, `postern_fra_reaction_armed`, `postern_eng_succession_pending`,
  `postern_ita_theatre_open`, `postern_pol_pincers_open`, `postern_dan_free_city`) для будущих событий/фокусов.
- Генератор контента: `tools/generate_s2_content.py` (данные таблицами в скрипте; перегенерация идемпотентна).

## Реестр S2-решений для S3+

1. В `history/countries` (S3) персонажей рекрутировать **до** `set_politics`, иначе движок создаст
   генерического лидера. Первый рекрутированный лидер идеологической группы становится лидером партии:
   для республик сначала рекрутировать главу правительства, затем главу государства; порядок
   рекрутирования фиксируется в каждом history-файле S3 по таблице стартовых лидеров Библии.
2. Имена файлов персонажей/идей `postern_<tag>.txt` не перетирают ванильные файлы: ванильные персонажи
   остаются определёнными, но не рекрутируются нашими history-файлами и потому не появляются.
3. `expire`: Георг V — `1936.1.20`, Дьюла Гёмбёш — `1936.10.6` (события преемственности — страновые этапы).
4. Квоты после S2: персонажей 127/168 цели (добавить ≥23 на страновых этапах: генералы, новые лидеры);
   идей 123/138 цели (добавить ≥15: ограничения Германии уже включены, клики России включены).

## Что проверить на установленной игре (S12 QA)

- Имена графических культур `western_european_gfx/_2d` в `common/graphicalculturetype.txt`.
- Наличие пулов генерических портретов для DAN в `portraits/*.txt`.
- Поддержку `.tga` texturefile в spriteType (по вики допустимы tga/png).
- Что аддитивный файл country_tags действительно подхватывается лаунчером 1.20 (альтернатива — полная копия ванильного файла через генератор).
