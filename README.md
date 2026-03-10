# Effective Mobile — DevOps Test Task

## Архитектура

Приложение состоит из двух Docker-контейнеров:

- **backend** — простой HTTP-сервер на Python, слушает порт `8080`
- **nginx** — reverse proxy, принимает HTTP-запросы на порт `80` и проксирует их на backend

Схема взаимодействия:

client → nginx:80 → backend:8080

Контейнеры взаимодействуют внутри отдельной Docker-сети.  
Порт backend не публикуется наружу и доступен только nginx.

---

## Запуск проекта

1. Клонировать репозиторий:

```bash
git clone <repository_url>
cd effective-mobile-devops-test

2. Запустить контейнеры:
docker compose up --build -d
