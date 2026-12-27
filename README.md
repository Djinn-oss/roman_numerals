# Roman Numerals

Решение задачи [Roman Numerals](https://exercism.org/tracks/python/exercises/roman-numerals) из Python-трека на Exercism.

## Задача

Перевести обычное (арабское) число в римскую запись. Например, `1996` → `MCMXCVI`.

## Как решено

В словаре `roman_dict` значения идут от большего к меньшему, включая пары вычитания (`CM`, `CD`, `XC`, `XL`, `IX`, `IV`). Функция проходит по словарю и, пока число не меньше текущего значения, вычитает его и добавляет соответствующий символ к строке.

## Использование

```python
from roman_numerals import roman

roman(2026)  # 'MMXXVI'
```

При импорте модуль также печатает пример: `MIV`.

## Запуск

```bash
python3 roman_numerals.py
python3 -m unittest -v
```

## Файлы

| Файл | Назначение |
|---|---|
| `roman_numerals.py` | решение |
| `test_roman_numerals.py` | тесты |
