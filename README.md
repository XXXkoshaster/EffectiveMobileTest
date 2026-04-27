# Effective Mobile DevOps Test

Простое веб-приложение на Python за Nginx reverse proxy. Проект запускается в Docker Compose двумя контейнерами: `nginx` принимает запросы с хоста на порту 80 и проксирует их во внутренний `backend` на порт 8080.

## Структура

```text
.
├── backend/
│   ├── Dockerfile
│   └── app.py
├── nginx/
│   └── nginx.conf
├── docker-compose.yml
├── .env.example
└── README.md
```

## Запуск

```bash
cp .env.example .env
docker compose up -d --build
```

## Проверка

```bash
curl http://localhost
```

Ожидаемый ответ:

```text
Hello from Effective Mobile!
```

## Как это работает

```text
Host:80 -> nginx:80 -> backend:8080
```

Наружу публикуется только порт Nginx. Backend доступен только внутри Docker-сети `app-network`.

## Использованные технологии

- Docker
- Docker Compose
- Python `http.server`
- Nginx
