# Тестовое задание StafIT на должность Python-разработчика

CLI-утилита для обработки макроэкономических CSV-файлов и формирования отчётов в консоли.

## Что умеет

* Читает **один или несколько CSV-файлов**
* Строит отчёт `average-gdp`
* Считает **средний ВВП по странам**
* Сортирует по убыванию
* Выводит результат **в консоль в виде таблицы**

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python3 main.py --files data/economic1.csv data/economic2.csv --report average-gdp
```
![example_run.png](example_run.png)
