# Поиск и устранение неисправностей

## 1. Ошибка: ssh.ParsePrivateKey: ssh: no key found

**Симптом:** GitHub Actions падает на шаге деплоя с ошибкой `ssh: no key found`.

**Причина:** Неправильно передан приватный ключ в GitHub Secrets.

**Решение:** Убедитесь, что в секрете `SERVER2_SSH_PRIVATE_KEY` сохранён **весь** вывод `cat ~/.ssh/id_ed25519_cicd`, включая строки `-----BEGIN OPENSSH PRIVATE KEY-----` и `-----END OPENSSH PRIVATE KEY-----`. Удалите лишние пробелы или пустые строки.

## 2. Ошибка: Permission denied (publickey)

**Симптом:** Workflow не может подключиться к серверу.

**Причина:** Публичный ключ пользователя `cicd` не добавлен в `authorized_keys` на сервере.

**Решение:**

```bash
ssh-copy-id cicd@185.75.189.29
```

## 3. Ошибка: cd: /home/user/docker-env: Permission denied

**Симптом:** Workflow не может перейти в директорию с проектом.

**Причина:** В `deploy.yml` указан неверный путь.

**Решение:** Проверьте путь в файле `.github/workflows/deploy.yml`:

```yaml
script: |
  cd /home/cicd/docker-env
```

Вместо `/home/user/docker-env`.

## 4. Ошибка: Cannot connect to the Docker daemon

**Симптом:** `docker-compose` не может запустить контейнеры на сервере.

**Причина:** Пользователь `cicd` не добавлен в группу `docker`.

**Решение:**

```bash
sudo usermod -aG docker cicd
```

Выйдите и зайдите заново в сессию.

## 5. Ошибка: build-and-test падает с ошибкой curl

**Симптом:** Шаг `Run Container Tests` завершается с ошибкой.

**Причина:** Docker-образ не собрался или контейнер не запускается.

**Решение:** Посмотрите лог сборки. Возможно, ошибка в `requirements.txt` или `Dockerfile`. Исправьте локально, закоммитьте и запушьте заново.

## 6. Предупреждение: Node.js 20 actions are deprecated

**Симптом:** В логе workflow есть жёлтое предупреждение.

**Причина:** GitHub обновляет версию Node.js на раннерах.

**Решение:** Предупреждение не влияет на работу. Обновите версии action-пакетов, когда выйдут новые версии, совместимые с Node.js 24.

## 7. Workflow не запускается автоматически

**Симптом:** После пуша в main Actions не реагирует.

**Причина:** Неправильно указана ветка в `deploy.yml`.

**Решение:** Убедитесь, что файл `.github/workflows/deploy.yml` содержит:

```yaml
on:
  push:
    branches: [ main ]
```

## 8. Контейнеры не обновляются после пуша

**Симптом:** Код изменился, но на сервере всё по-старому.

**Причина:** Workflow не перезапустил контейнеры.

**Решение:** В `deploy.yml` добавьте флаг `--build`:

```yaml
docker-compose up -d --build
```

## 9. Ошибка: docker-compose: command not found

**Симптом:** На сервере не выполняется `docker-compose`.

**Причина:** Docker Compose не установлен.

**Решение:** Установите на сервере:

```bash
sudo apt update
sudo apt install docker-compose -y
```

## 10. Ошибка: This action is being deprecated. Use appleboy/ssh-action instead

**Симптом:** Устаревшее предупреждение об action.

**Причина:** Используется старая версия appleboy/ssh-action.

**Решение:** Обновите версию в `deploy.yml`:

```yaml
uses: appleboy/ssh-action@v1.0.3
```
