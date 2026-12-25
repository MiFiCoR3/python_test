# S12 — Pack & QA (1.0.0)

## Финальный пакет

`pack/OperationPostern.pack.txt` — один текстовый файл (661 файл: 561 текстовых +
100 бинарных, флаги/thumbnail бай-в-байт в base64). Распаковка:

```
python tools/unpack.py pack/OperationPostern.pack.txt --dest .
```

Раундтрип проверен: unpack в чистую папку → `verify.py` OK; BOM локализации
и флаги совпадают побайтно с оригиналом.

## Установка на машине с игрой 1.20

1. Распаковать pack в папку с репозиторием.
2. Одна команда (генерирует `history/states/` из ванили и локализацию
   `STATE_9000/9001`):
   `python tools/build_from_vanilla.py --game "<HoI4>" --mod OperationPostern --report build_report.md`
3. Скопировать `OperationPostern/` и `OperationPostern.mod` в
   `Documents/Paradox Interactive/Hearts of Iron IV/mod/`, включить мод,
   закладка 1936.

## QA

См. `docs/QA_REPORT.md`: verify OK, перекрёстный аудит ссылок чист
(178/178 focus-ссылок, 331/331 event-ссылок), квоты Библии выполнены точно.
Остаточные риски живой игры (OOB авиации/флота, имена технологий, порядок
start-лидеров, военные цели) перечислены в QA_REPORT §«Известные ограничения»;
все они лечатся правками таблиц в генераторах на месте по error.log.
