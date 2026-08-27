# Hybrid Test Automation Framework (Python)

Гибридный сквозной тестовый фреймворк для автоматизации тестирования интернет-магазина **Toolshop**. Пайплайн объединяет в один монолитный сценарий тестирование бэкенда (API), валидацию реляционной БД и проверку пользовательских путей на фронтенде (UI).

## 🛠️ Технологический стек

*   **Core:** Python 3.11+, PyTest
*   **UI Automation:** Playwright (Python)
*   **API Testing:** Requests
*   **Database:** SQLite3
*   **Data Validation:** Pydantic DTO (Data Transfer Object) models
*   **CI/CD:** GitHub Actions (Ubuntu runner, Headless mode)
*   **Design Patterns:** Page Object Model (POM), Component-based architecture, 3-Layer Architecture
*   **Data Management:** Data-Driven Testing (DDT) через внешние JSON конфигурации

## 🏗️ Архитектура проекта

Проект выстроен по строгой трехуровневой архитектурной схеме, полностью исключающей хардкод данных и локаторов в тестовых сценариях:
1. **Слой сценариев (`tests/`):** Содержит исключительно бизнес-шаги и ассерты. Избавлен от технических деталей протоколов HTTP и SQL.
2. **Слой бизнес-логики (`pages/`):** Оперирует изолированными классами страниц (Page Objects) и хелперами данных.
3. **Слой конфигураций и данных:** Глобальные фикстуры, DTO-модели Pydantic и внешнее управление переменными окружения через `test_data.json`.

## ⚙️ Локальный запуск тестов

1. Установите зависимости:
   ```bash
   pip install pytest-playwright requests pydantic pytest
   playwright install --with-deps
   ```
2. Запустите тесты в детальном режиме:
   ```bash
   pytest -v
   ```