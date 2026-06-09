# Автоматизация тестирования API JSONPlaceholder

## Описание проекта

Данный проект представляет собой набор автоматизированных тестов для проверки базовых CRUD-операций (GET, POST, PUT, DELETE) REST API публичного сервиса [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

Тесты написаны на языке Python с использованием фреймворка **pytest** и библиотеки **requests**. Проект реализован в рамках тестового задания от Tivali.

В проекте реализованы:
- позитивные тесты для всех основных HTTP-методов;
- негативный тест (обращение к несуществующему ресурсу);
- параметризация тестов для проверки нескольких сценариев;
- фикстуры для переиспользования общего кода (сессия, базовый URL);
- проверки статус-кода, структуры JSON и содержимого ответа.

## Технологии

- Python 3.10+
- pytest 8.3.3
- requests 2.32.3

## Структура проекта
```text
project/
├── tests/
│   ├── __init__.py          # Инициализация пакета tests
│   ├── conftest.py          # Фикстуры (сессия, базовый URL)
│   └── test_posts.py        # Класс TestPosts с тестами
├── requirements.txt         # Зависимости проекта с фиксированными версиями
├── README.md                # Описание проекта и инструкции
└── .gitignore               # Исключения для системы контроля версий
```
## Установка зависимостей
   Все необходимые библиотеки устанавливаются командой: 

     pip install -r requirements.txt

## Запуск тестов

   Для запуска всех тестов с подробным выводом используется команда:

    pytest tests/ -v

## Ожидаемые значения тестов

tests/test_posts.py::TestPosts::test_get_post[1] PASSED                                                                                                   [ 12%]
tests/test_posts.py::TestPosts::test_get_post[2] PASSED                                                                                                   [ 25%]
tests/test_posts.py::TestPosts::test_create_post[\u0422\u0435\u0441\u0442\u043e\u0432\u044b\u0439 \u0437\u0430\u0433\u043e\u043b\u043e\u0432\u043e\u043a-\u0422\u0435\u0441\u0442\u043e\u0432\u043e\u0435 \u0441\u043e\u0434\u0435\u0440\u0436\u0430\u043d\u0438\u0435-201] PASSED [ 37%]
tests/test_posts.py::TestPosts::test_create_post[\u0415\u0449\u0435 \u0442\u0435\u0441\u0442\u043e\u0432\u044b\u0439 \u0437\u0430\u0433\u043e\u043b\u043e\u0432\u
043e\u043a-\u0415\u0449\u0435 \u043e\u0434\u043d\u043e \u0442\u0435\u0441\u0442\u043e\u0432\u043e\u0435 \u0441\u043e\u0434\u0435\u0440\u0436\u0430\u043d\u0438\u0435-201] PASSED [ 50%]
tests/test_posts.py::TestPosts::test_update_post[1-\u041e\u0431\u043d\u043e\u0432\u043b\u044f\u0435\u043c \u0442\u0435\u0441\u0442\u043e\u0432\u044b\u0439 \u0437
\u0430\u0433\u043e\u043b\u043e\u0432\u043e\u043a-\u041e\u0431\u043d\u043e\u0432\u043b\u044f\u0435\u043c \u0442\u0435\u0441\u0442\u043e\u0432\u043e\u0435 \u0441\u043e\u0434\u0435\u0440\u0436\u0438\u043c\u043e\u0435] PASSED [ 62%]
tests/test_posts.py::TestPosts::test_update_post[2-\u041e\u0431\u043d\u043e\u0432\u043b\u044f\u0435\u043c \u0435\u0449\u0435 \u0442\u0435\u0441\u0442\u043e\u0432
\u044b\u0439 \u0437\u0430\u0433\u043e\u043b\u043e\u0432\u043e\u043a-\u041e\u0431\u043d\u043e\u0432\u043b\u044f\u0435\u043c \u0435\u0449\u0435 \u0442\u0435\u0441\u0442\u043e\u0432\u043e\u0435 \u0441\u043e\u0434\u0435\u0440\u0436\u0438\u043c\u043e\u0435] PASSED [ 75%]
tests/test_posts.py::TestPosts::test_delete_post PASSED                                                                                                   [ 87%]
tests/test_posts.py::TestPosts::test__post_negative PASSED