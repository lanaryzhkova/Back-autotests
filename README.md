# Back-autotests

### Автотесты написаны на основе заранее подготовленных тест-кейсов для локального проекта WordPress

### В проекте используются инструменты: pytest, requests, pydantic, pymysql, Allure

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest --alluredir=allure-results
```

## Запуск отчёта Allure

```bash
allure serve
```

### Скриншот отчёта
![alt text](image.png)
