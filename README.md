# Diplom_3 — UI-автотесты Stellar Burgers

## Описание
Автотесты веб-приложения [Stellar Burgers](https://stellarburgers.education-services.ru/)  
с использованием **Page Object Model**, **Selenium**, **pytest** и **Allure**.

Браузеры: **Google Chrome** и **Mozilla Firefox**.

### Покрытые сценарии

**Основная функциональность**
- Переход по клику на «Конструктор»
- Переход по клику на «Лента заказов»
- При клике на ингредиент появляется всплывающее окно с деталями
- Всплывающее окно закрывается кликом по крестику
- При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается

**Лента заказов**
- При создании нового заказа счётчик «Выполнено за всё время» увеличивается
- При создании нового заказа счётчик «Выполнено за сегодня» увеличивается
- После оформления заказа его номер появляется в разделе «В работе»

## Структура
```
Diplom_3/
├── helpers/          # API-хелперы (создание пользователя)
├── locators/         # Локаторы элементов, отдельно от Page Object
│   ├── main_page_locators.py
│   ├── login_page_locators.py
│   └── order_feed_locators.py
├── pages/            # Page Object
│   ├── base_page.py
│   ├── main_page.py
│   ├── order_feed_page.py
│   └── login_page.py
├── tests/
│   ├── conftest.py
│   ├── test_main_functionality.py
│   └── test_order_feed.py
├── requirements.txt
└── README.md
```

## Установка
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск
```bash
# Chrome (по умолчанию)
pytest --browser=chrome --alluredir=allure-results -v

# Firefox
pytest --browser=firefox --alluredir=allure-results -v

# Конкретный файл
pytest tests/test_main_functionality.py -v
```

## Allure-отчёт
```bash
allure serve allure-results
```

## Как приложить Allure-отчёт к пул-реквесту

Папка `allure-results/` не хранится в репозитории (см. `.gitignore`), отчёт
нужно приложить к самому пул-реквесту — так же, как описано в README
проекта `Diplom_2`: собери статический отчёт (`allure generate ...`),
заархивируй и прикрепи к описанию PR на GitHub, либо приложи скриншоты.
