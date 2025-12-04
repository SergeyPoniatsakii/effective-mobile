# Проект Автоматизация тестирования главной страницы https://www.effective-mobile.ru/

Тестируемые сценарии:
1. Проверка переходов на странице.

## Установка

1. Клонируйте репозиторий на локальную машину:
   ```bash
   git clone https://github.com/SergeyPoniatsakii/effective-mobile.git
   ```
   ```bash
   cd Sprint_6
   ```

2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

## Запуск тестов и генерация Allure отчета

1. Запуск тестов:
   ```bash
   pytest --alluredir=allure-results
   ```

2. Генерация и просмотр отчета Allure:
   ```bash
   allure serve allure-results
   ```

## Структура проекта

- **data/** - тестовые данные и URL-адреса, используемые в тестах.
- **locators/** - локаторы элементов страниц.
- **pages/** - Page Object для страниц тестируемого веб-приложения.
- **tests/** - файлы с тестовыми сценариями.
- **conftest.py** - фикстуры для тестов.
- **requirements.txt** - писок зависимостей для проекта.
