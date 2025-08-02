# Kinopoisk User Ratings Parser

## Задача

Парсер автоматически собирает оценки фильмов пользователя с сайта [Кинопоиск](https://www.kinopoisk.ru/), включая название, год, дату и выставленную оценку.  
Все данные сохраняются в Excel-таблицу.

---

## Запуск

### Зависимости

- Python 3
- Библиотеки:
  - requests
  - beautifulsoup4
  - lxml
  - pandas
  - openpyxl

### Установка

```bash
pip install requests beautifulsoup4 lxml pandas openpyxl
```

### Старт

```bash
python kinopoisk_parser.py
```

В результате будет создан файл `kinopoisk_ratings.xlsx` со всеми оценками.
