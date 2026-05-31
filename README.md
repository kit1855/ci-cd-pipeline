# CI/CD Pipeline

Автоматическая сборка, тестирование и деплой Docker-приложения через GitHub Actions.

## Технологии

- GitHub Actions (CI/CD)
- Docker / Docker Compose
- Python (Flask)
- PostgreSQL
- Nginx
- SSH

## Архитектура пайплайна

- Push в ветку main
- GitHub Actions (build-and-test)
  - Сборка Docker-образа
  - Запуск тестов (curl /health)
- GitHub Actions (deploy)
  - Подключение по SSH к server2
  - docker-compose down
  - docker-compose pull
  - docker-compose up -d --build

## Быстрая проверка

| Команда / ссылка | Что проверяет |
|------------------|---------------|
| `https://github.com/kit1855/ci-cd-pipeline/actions` | Статус последнего CI/CD запуска |
| `ssh cicd@185.75.189.29 "cd /home/cicd/docker-env && docker-compose ps"` | Статус контейнеров на server2 |
| `curl http://185.75.189.29:8081/health` | API здоровье бэкенда |
| `curl http://185.75.189.29:8081/db-check` | Проверка связи с PostgreSQL |

## Скриншоты

| Скриншот | Что показывает |
|----------|----------------|
| [workflow-list.png](./screenshots/workflow-list.png) | Список успешных запусков CI/CD |
| [workflow-success.png](./screenshots/workflow-success.png) | Статус последнего запуска (Success) |
| [deploy-log-end.png](./screenshots/deploy-log-end.png) | Лог деплоя с ✅ |
| [server2-containers.png](./screenshots/server2-containers.png) | Контейнеры на server2 после деплоя |

## Переменные окружения (секреты GitHub Actions)

| Секрет | Значение |
|--------|----------|
| `SERVER2_IP` | IP-адрес сервера (185.75.189.29) |
| `SERVER2_USER` | Пользователь для подключения (cicd) |
| `SERVER2_SSH_PRIVATE_KEY` | Приватный SSH-ключ для доступа |
