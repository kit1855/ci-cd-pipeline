# Установка и настройка CI/CD пайплайна

## Предварительные требования

- Репозиторий на GitHub
- Удалённый сервер (Ubuntu 22.04) с доступом по SSH
- Docker и docker-compose установлены на сервере

## Настройка сервера

### 1. Создать пользователя для CI/CD

```bash
sudo adduser cicd
sudo usermod -aG docker cicd
```

### 2. Создать директорию для приложения

```bash
sudo mkdir -p /home/cicd/docker-env
sudo cp -r /путь/к/вашему/проекту/* /home/cicd/docker-env/
sudo chown -R cicd:cicd /home/cicd/docker-env
```

### 3. Настроить sudo без пароля для docker-compose

```bash
sudo visudo -f /etc/sudoers.d/cicd
```

Добавить строку:

```
cicd ALL=(ALL) NOPASSWD: /usr/bin/docker-compose
```

### 4. Настроить SSH-доступ

На сервере, с которого будет выполняться деплой (локальная машина или GitHub runner):

```bash
ssh-copy-id cicd@IP_сервера
```

## Настройка GitHub Secrets

В репозитории перейдите в **Settings → Secrets and variables → Actions** и добавьте:

| Secret name | Значение |
|-------------|----------|
| `SERVER2_IP` | IP-адрес вашего сервера |
| `SERVER2_USER` | `cicd` |
| `SERVER2_SSH_PRIVATE_KEY` | Приватный SSH-ключ пользователя cicd |

## Структура репозитория

```
ci-cd-pipeline/
├── .github/workflows/deploy.yml
├── backend/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
├── frontend/
├── docker-compose.yml
└── screenshots/
```

## Запуск пайплайна

1. Сделайте изменения в коде
2. Выполните коммит и пуш в ветку `main`

```bash
git add .
git commit -m "Update app"
git push origin main
```

3. Перейдите в раздел **Actions** репозитория
4. Workflow запустится автоматически

## Проверка результатов

```bash
ssh cicd@185.75.189.29
cd /home/cicd/docker-env
docker-compose ps
curl http://localhost:8081/health
curl http://localhost:8081/db-check
```
