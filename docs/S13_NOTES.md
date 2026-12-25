# S13 — wargoals + air/naval OOB (1.0.1)

## Военные цели
`WARGAL_BY_FOCUS` в `tools/genlib.py` (применяется в `write_tree`):
OP_GER_saar_return→FRA{9000}, alsace_return→FRA{28}, danzig_return→DAN{85},
upper_silesia_return→POL{67}, memel_return→LIT{188},
north_schleswig_return→DEN{9001} (take_state_focus), anschluss_completed→AUS
(annex_everything). Синтаксис сверен с вики Effects/create_wargoal.
Прочим странам wargoals не выданы: id штатов не подтверждены в песочнице.

## Авиация и флот (`tools/gen_s13.py`, идемпотентен)
- Air: 26 стран × (legacy fighter_equipment_0… + BBA *_plane_airframe_0),
  загрузка `set_air_oob` через if/else has_dlc в историях. GER/ALB/DAN — без ВВС
  (GER по канону). Крылья спавнятся в столичном штате (нужен air_base).
- Naval: 11 прибрежных столиц (ENG полная эскадра: 2BB 1CV 4CA 6CL 12DD 4SS),
  `set_naval_oob`, ship_hull_*_1. FRA/ITA/RUS/SPA/POL — флот не задан: нужны
  province id портов с живой игры (таблица DATA в gen_s13.py).

## Проверка на живой игре (первым делом)
error.log: Unknown equipment/ship hull, air/naval base missing; затем внести
порты и недостающие wargoal-штаты в таблицы genlib.py/gen_s13.py.
