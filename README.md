# Практическая работа №3 — вариант 21

Ассемблер YAML и интерпретатор учебной виртуальной машины.
Язык реализации: Python 3.10+. Студент: Соседов Роман Витальевич,
группа ИКБО-15-25.

## Установка и запуск

```sh
python3 -m pip install -r requirements.txt
./run.sh assembler --source examples/spec.yaml --output output/spec.bin --test
python3 -m unittest discover -s tests -v
```

Windows: `py -3 -m pip install -r requirements.txt`.
Запуск: `run.bat assembler --source examples/spec.yaml --output output/spec.bin --test`.
Тесты: `py -3 -m unittest discover -s tests -v`.

## Язык ассемблера

Документ YAML — непустой список команд. Регистр имён команд значим.
Используется безопасный загрузчик PyYAML; логика УВМ реализована самостоятельно.

| Команда | Поле YAML | A | Биты B | Значение |
| --- | --- | --- | --- | --- |
| LOAD | value | 3 | 3–34 | acc = B, константа uint32 |
| READ | offset | 1 | 3–13 | acc = memory[acc + B], смещение uint11 |
| STORE | address | 6 | 3–28 | memory[B] = acc, адрес uint26 |
| MIN | address | 7 | 3–28 | acc = min(acc, memory[B]) |

Пример:

```yaml
- op: LOAD
  value: 66
- op: STORE
  address: 100
```

Поля обязательны; лишние поля, неизвестные команды, bool вместо int
и операнды вне диапазона вызывают ошибку. Комментарии языка YAML допустимы.

## Этап 1 — промежуточное представление

`--source` задаёт путь YAML, `--output` — будущий бинарный файл.
`--test` печатает поля A и B. На первом этапе бинарный файл не создаётся.
`examples/spec.yaml` воспроизводит все четыре теста из методички.
