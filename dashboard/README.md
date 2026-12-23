# Анализ на продажбите с Power BI

Отворете [sales_dashboard.pbix](sales_dashboard.pbix) в Power BI Desktop.
Моделът съдържа 10 000 синтетични поръчки за 2023 и 2024 г. и 25 мерки.
За преглед на записаните данни не е необходимо да стартирате Python.

## Работа с отчета

Изберете година, регион или категория. Филтрите са общи за четирите страници.
За пълния период върнете Year, Region и Category на All.

| Страница | Какво показва | Пример за 2024 г. |
| --- | --- | --- |
| [Overview](screenshots/01-overview.png) | Оборот, печалба и марж | Марж 23,10% |
| [Products & regions](screenshots/02-products-regions.png) | Класиране по печалба и регионални сравнения | 4 931 поръчки от 799 клиенти |
| [Time analysis](screenshots/03-time-analysis.png) | Продажби и промяна спрямо предходния месец | Март има най-висок оборот |
| [Statistics](screenshots/04-statistics.png) | Разпределение на поръчките, загуби и корелация | Медиана 235,39 |

[Общият изглед без филтри](screenshots/05-unfiltered-overview.png) показва марж
23,21%. Картите съкращават големите стойности. Точните суми са в таблицата
на Products & regions и в резултатите от проверката.

## Обновяване на данните

1. Отворете Transform data и изберете Manage Parameters.
2. Задайте на SalesCsvPath абсолютния път до
   [обработения CSV файл](../data/processed/sales_orders_cleaned.csv) на вашия компютър.
3. Изберете Close & Apply и Refresh. Проверете за 10 000 поръчки без филтри.
   Ако входните данни са променени, изчислете отново референтните стойности.

## Код и проверка

- [MODEL.md](MODEL.md) описва импорта, календара и връзката по дата на поръчката.
- [SalesOrders.pq](queries/SalesOrders.pq) и [Calendar.dax](queries/Calendar.dax) съдържат заявката и календарната таблица.
- [dax_measures.txt](dax_measures.txt) съдържа мерките и примерни заявки.
  [TMDL скриптът](SalesOrders-measures.tmdl) служи за групово добавяне на мерките при изграждане на модела.
- [PBIR](pbir/README.md) съдържа описанията на страниците и визуализациите.
  [theme.json](theme.json) задава цветовата палитра и шрифтовете.
- [Проверката](validation/README.md) сравнява мерките с Python. Записаният
  [резултат](validation/model_result.tsv) съдържа 95 успешни проверки от 95.
- [Техническо описание](../docs/lyubi/power_bi_specification.md) и
  [общ доклад](../docs/final/project_report.docx).

Промените във външните текстови файлове не обновяват автоматично PBIX файла.
След промяна на модела повторете проверките и запазете отчета.
