# Flask Docker Homework

Простое Flask-приложение в Docker контейнере с несколькими API эндпоинтами.

## 📋 Функциональность

- `GET /` - Главная страница с приветствием
- `GET /info` - Информация о приложении
- `GET /calc/<a>/<b>` - Калькулятор (сложение, вычитание, умножение, деление)
- `GET /health` - Проверка здоровья приложения (healthcheck)

## 🚀 Быстрый старт

### Предварительные требования
- Установленный [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- Docker должен быть запущен (зеленая иконка в системном трее)

### Запуск через Docker Compose (рекомендуется)
```bash
# Запустить приложение в фоновом режиме
docker-compose up -d

# Остановить приложение
docker-compose down

# Просмотр логов
docker-compose logs -f
```

### Запуск через Docker CLI
```bash
# Сборка образа
docker build -t my-flask-app .

# Запуск контейнера
docker run -d -p 5000:5000 --name flask-container my-flask-app

# Остановка контейнера
docker stop flask-container
docker rm flask-container
```

## 🌐 Проверка работы

После запуска откройте браузер и перейдите по адресам:

- http://localhost:5000 - Главная страница
- http://localhost:5000/info - Информация
- http://localhost:5000/calc/15/3 - Калькулятор (15 и 3)
- http://localhost:5000/health - Проверка здоровья

Или используйте curl в терминале:
```bash
curl http://localhost:5000
curl http://localhost:5000/calc/20/4
```

## 📁 Структура проекта
```
flask-docker-hw/
├── app.py              # Основное Flask приложение
├── requirements.txt    # Зависимости Python
├── Dockerfile          # Инструкции для сборки Docker образа
├── docker-compose.yml  # Конфигурация для Docker Compose
└── README.md          # Эта документация
```

## 🔧 Технологии
- **Python 3.9** - Основной язык программирования
- **Flask 2.3.3** - Веб-фреймворк
- **Docker** - Контейнеризация приложения
- **Docker Compose** - Оркестрация контейнеров

## 📊 Мониторинг

### Просмотр работающих контейнеров
```bash
docker ps
docker-compose ps
```

### Просмотр логов
```bash
# Логи конкретного контейнера
docker logs flask-container

# Логи через Docker Compose
docker-compose logs flask-app
```

### Очистка Docker
```bash
# Остановить и удалить все контейнеры
docker-compose down

# Удалить все неиспользуемые образы
docker image prune -a

# Удалить все неиспользуемые volumes
docker volume prune
```

## 🐛 Устранение неполадок

### Порт 5000 занят
Измените порт в docker-compose.yml:
```yaml
ports:
  - "5001:5000"  # Внешний порт:внутренний порт
```

### Ошибка "Cannot connect to Docker daemon"
Убедитесь, что Docker Desktop запущен (зеленая иконка в трее).

### Ошибка при сборке
```bash
# Просмотр подробных логов сборки
docker-compose build --no-cache
```

## 📚 Дополнительные материалы
- [Официальная документация Docker](https://docs.docker.com/)
- [Docker для Python разработчиков](https://docs.docker.com/language/python/)
- [Flask документация](https://flask.palletsprojects.com/)

## 📄 Лицензия
MIT License