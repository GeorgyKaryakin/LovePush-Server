# 🚀 Руководство по развертыванию LovePush

## 📋 Подготовка к развертыванию

### 1. 📁 Структура проекта
Убедитесь, что у вас есть все необходимые файлы:
```
Love Push/
├── main.py                 # Точка входа
├── requirements.txt        # Зависимости
├── .env                   # Переменные окружения
├── bot/                   # Основной код бота
├── config/                # Конфигурация
├── database/              # Схема БД
├── admin/                 # Админ-панель
└── README.md              # Документация
```

### 2. 🔧 Файл .env
Создайте файл `.env` с вашими данными:
```env
BOT_TOKEN=your_bot_token_here
ADMIN_USERNAME=@your_admin_username
DATABASE_URL=sqlite:///lovepush.db
```

---

## 🌐 Варианты хостинга

### 1. 🆓 Бесплатные варианты

#### A) Railway (Рекомендуется)
**Преимущества:** Бесплатный, простой, автоматический деплой
```bash
# 1. Зарегистрируйтесь на railway.app
# 2. Подключите GitHub репозиторий
# 3. Добавьте переменные окружения в Railway
# 4. Автоматический деплой!
```

#### B) Render
**Преимущества:** Бесплатный, хорошая документация
```bash
# 1. Создайте аккаунт на render.com
# 2. Подключите GitHub
# 3. Выберите "Web Service"
# 4. Настройте переменные окружения
```

#### C) Heroku (Ограниченный бесплатный план)
**Преимущества:** Популярный, много документации
```bash
# 1. Установите Heroku CLI
# 2. Создайте Procfile:
echo "worker: python main.py" > Procfile

# 3. Деплой:
heroku create your-bot-name
git push heroku main
```

### 2. 💰 Платные варианты

#### A) VPS (DigitalOcean, Vultr, Linode)
**Преимущества:** Полный контроль, неограниченные ресурсы
```bash
# 1. Арендуйте VPS (Ubuntu 20.04+)
# 2. Подключитесь по SSH
# 3. Установите Python и зависимости
# 4. Настройте systemd сервис
```

#### B) AWS/GCP/Azure
**Преимущества:** Масштабируемость, интеграция с другими сервисами

---

## 🛠️ Пошаговое развертывание

### Вариант 1: Railway (Самый простой)

#### Шаг 1: Подготовка репозитория
```bash
# Создайте GitHub репозиторий
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/your-username/lovepush-bot.git
git push -u origin main
```

#### Шаг 2: Настройка Railway
1. Зайдите на [railway.app](https://railway.app)
2. Войдите через GitHub
3. Нажмите "New Project" → "Deploy from GitHub repo"
4. Выберите ваш репозиторий
5. В настройках проекта добавьте переменные окружения:
   - `BOT_TOKEN` = ваш токен бота
   - `ADMIN_USERNAME` = @ваш_username
   - `DATABASE_URL` = оставьте по умолчанию

#### Шаг 3: Запуск
Railway автоматически развернет ваш бот!

### Вариант 2: VPS (Полный контроль)

#### Шаг 1: Подготовка сервера
```bash
# Подключитесь к VPS
ssh root@your-server-ip

# Обновите систему
apt update && apt upgrade -y

# Установите Python и pip
apt install python3 python3-pip python3-venv -y

# Установите Git
apt install git -y
```

#### Шаг 2: Развертывание бота
```bash
# Создайте директорию для бота
mkdir /opt/lovepush
cd /opt/lovepush

# Клонируйте репозиторий
git clone https://github.com/your-username/lovepush-bot.git .

# Создайте виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt

# Создайте файл .env
nano .env
# Добавьте ваши переменные окружения
```

#### Шаг 3: Настройка systemd сервиса
```bash
# Создайте файл сервиса
nano /etc/systemd/system/lovepush.service
```

Содержимое файла:
```ini
[Unit]
Description=LovePush Telegram Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/lovepush
Environment=PATH=/opt/lovepush/venv/bin
ExecStart=/opt/lovepush/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Включите и запустите сервис
systemctl daemon-reload
systemctl enable lovepush
systemctl start lovepush

# Проверьте статус
systemctl status lovepush
```

---

## 🔧 Дополнительные настройки

### 1. 🔒 Безопасность
```bash
# Настройте firewall (для VPS)
ufw allow ssh
ufw allow 80
ufw allow 443
ufw enable
```

### 2. 📊 Мониторинг
```bash
# Просмотр логов
journalctl -u lovepush -f

# Проверка статуса
systemctl status lovepush
```

### 3. 🔄 Автоматическое обновление
```bash
# Создайте скрипт обновления
nano /opt/lovepush/update.sh
```

Содержимое скрипта:
```bash
#!/bin/bash
cd /opt/lovepush
git pull
source venv/bin/activate
pip install -r requirements.txt
systemctl restart lovepush
```

```bash
chmod +x /opt/lovepush/update.sh
```

---

## 🚨 Устранение неполадок

### Проблема 1: Бот не запускается
```bash
# Проверьте логи
journalctl -u lovepush -f

# Проверьте переменные окружения
cat .env

# Проверьте токен бота
curl https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getMe
```

### Проблема 2: Ошибки базы данных
```bash
# Проверьте права доступа к файлу БД
ls -la lovepush.db

# Пересоздайте БД при необходимости
rm lovepush.db
python main.py
```

### Проблема 3: Проблемы с зависимостями
```bash
# Обновите pip
pip install --upgrade pip

# Переустановите зависимости
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

---

## 📈 Масштабирование

### 1. 🔄 Балансировка нагрузки
- Используйте несколько экземпляров бота
- Настройте Redis для кэширования
- Используйте PostgreSQL вместо SQLite

### 2. 📊 Мониторинг и аналитика
- Подключите Sentry для отслеживания ошибок
- Настройте логирование в файлы
- Добавьте метрики производительности

### 3. 💾 Резервное копирование
```bash
# Создайте скрипт бэкапа
nano /opt/lovepush/backup.sh
```

```bash
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
cp /opt/lovepush/lovepush.db /opt/lovepush/backups/lovepush_$DATE.db
# Удалите старые бэкапы (оставьте последние 7)
find /opt/lovepush/backups -name "*.db" -mtime +7 -delete
```

---

## 🎯 Рекомендации

### Для начала:
1. **Используйте Railway** - самый простой способ
2. **Настройте мониторинг** - следите за логами
3. **Сделайте бэкапы** - регулярно сохраняйте данные

### Для продакшена:
1. **Используйте VPS** - полный контроль
2. **Настройте SSL** - безопасность
3. **Добавьте мониторинг** - отслеживание состояния
4. **Настройте CI/CD** - автоматический деплой

---

## 🎉 Готово!

После развертывания ваш LovePush бот будет:
- ✅ **Работать 24/7**
- ✅ **Автоматически перезапускаться** при сбоях
- ✅ **Отправлять сообщения** по расписанию
- ✅ **Поддерживать переподписку** пользователей
- ✅ **Показывать информационные сообщения** о рекламе

**Удачи с развертыванием!** 🚀💕 