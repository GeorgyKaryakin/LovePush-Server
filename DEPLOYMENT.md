# LovePush - Инструкции по развертыванию

## 🚀 Быстрый запуск (5 минут)

### 1. Подготовка
```bash
# Клонируйте проект
git clone <your-repo-url>
cd LovePush

# Установите зависимости
pip install -r requirements.txt
```

### 2. Создание бота
1. Откройте Telegram
2. Найдите @BotFather
3. Отправьте `/newbot`
4. Следуйте инструкциям:
   - Введите имя бота: `LovePush`
   - Введите username: `your_lovepush_bot`
5. Скопируйте токен (выглядит как `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### 3. Настройка
```bash
# Создайте файл конфигурации
cp env_example.txt .env

# Отредактируйте .env файл
nano .env
```

Вставьте ваш токен:
```
BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
ADMIN_USERNAME=@your_username
```

### 4. Запуск
```bash
# Быстрый запуск с проверками
python run.py

# Или обычный запуск
python main.py
```

## 🌐 Развертывание на сервере

### VPS/Выделенный сервер

#### 1. Подготовка сервера
```bash
# Обновите систему
sudo apt update && sudo apt upgrade -y

# Установите Python и pip
sudo apt install python3 python3-pip python3-venv -y

# Установите Git
sudo apt install git -y
```

#### 2. Клонирование и настройка
```bash
# Клонируйте проект
git clone <your-repo-url>
cd LovePush

# Создайте виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt
```

#### 3. Настройка конфигурации
```bash
# Создайте .env файл
cp env_example.txt .env
nano .env
```

#### 4. Настройка systemd (автозапуск)
```bash
# Создайте сервис файл
sudo nano /etc/systemd/system/lovepush.service
```

Вставьте содержимое:
```ini
[Unit]
Description=LovePush Telegram Bot
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/LovePush
Environment=PATH=/path/to/LovePush/venv/bin
ExecStart=/path/to/LovePush/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Активируйте сервис
sudo systemctl daemon-reload
sudo systemctl enable lovepush
sudo systemctl start lovepush

# Проверьте статус
sudo systemctl status lovepush
```

### Heroku

#### 1. Подготовка
```bash
# Установите Heroku CLI
# Создайте аккаунт на heroku.com

# Войдите в Heroku
heroku login
```

#### 2. Создание приложения
```bash
# Создайте приложение
heroku create your-lovepush-bot

# Добавьте переменные окружения
heroku config:set BOT_TOKEN=your_bot_token_here
heroku config:set ADMIN_USERNAME=@your_username
```

#### 3. Развертывание
```bash
# Добавьте файлы для Heroku
echo "python main.py" > Procfile

# Закоммитьте изменения
git add .
git commit -m "Deploy to Heroku"

# Разверните
git push heroku main
```

### Railway

#### 1. Подготовка
1. Зарегистрируйтесь на railway.app
2. Подключите GitHub репозиторий

#### 2. Настройка
1. Создайте новый проект
2. Выберите ваш репозиторий
3. Добавьте переменные окружения:
   - `BOT_TOKEN`
   - `ADMIN_USERNAME`

#### 3. Развертывание
Railway автоматически развернет приложение при пуше в репозиторий.

## 📊 Мониторинг и логи

### Просмотр логов
```bash
# Systemd
sudo journalctl -u lovepush -f

# Heroku
heroku logs --tail

# Railway
railway logs
```

### Проверка статуса
```bash
# Systemd
sudo systemctl status lovepush

# Heroku
heroku ps

# Railway
railway status
```

## 🔧 Администрирование

### Управление рекламой
```bash
# Запустите админ-панель
python admin/ad_management.py
```

### Резервное копирование базы
```bash
# SQLite
cp lovepush.db backup_$(date +%Y%m%d_%H%M%S).db

# PostgreSQL
pg_dump your_database > backup_$(date +%Y%m%d_%H%M%S).sql
```

### Обновление бота
```bash
# Остановите сервис
sudo systemctl stop lovepush

# Обновите код
git pull origin main

# Установите новые зависимости
pip install -r requirements.txt

# Запустите сервис
sudo systemctl start lovepush
```

## 🛠 Устранение неполадок

### Бот не отвечает
1. Проверьте токен в `.env`
2. Проверьте логи: `sudo journalctl -u lovepush -f`
3. Убедитесь, что бот не заблокирован

### Ошибки базы данных
1. Проверьте права доступа к файлу БД
2. Убедитесь, что SQLite установлен
3. Проверьте свободное место на диске

### Проблемы с планировщиком
1. Проверьте системное время
2. Убедитесь, что планировщик запущен
3. Проверьте логи на ошибки

## 📈 Масштабирование

### Для большого количества пользователей

#### 1. Переход на PostgreSQL
```bash
# Установите PostgreSQL
sudo apt install postgresql postgresql-contrib

# Создайте базу данных
sudo -u postgres createdb lovepush

# Обновите DATABASE_URL в .env
DATABASE_URL=postgresql://username:password@localhost/lovepush
```

#### 2. Настройка Redis для кэширования
```bash
# Установите Redis
sudo apt install redis-server

# Добавьте в requirements.txt
redis==4.5.0
```

#### 3. Настройка балансировщика нагрузки
- Используйте nginx для проксирования
- Настройте несколько экземпляров бота
- Используйте Docker для контейнеризации

## 🔒 Безопасность

### Рекомендации
1. Используйте HTTPS для webhook
2. Ограничьте доступ к админ-панели
3. Регулярно обновляйте зависимости
4. Используйте сильные пароли
5. Настройте firewall

### Переменные окружения
```bash
# Никогда не коммитьте .env файл
echo ".env" >> .gitignore

# Используйте секреты в production
heroku config:set SECRET_KEY=your_secret_key
```

## 📞 Поддержка

При возникновении проблем:
1. Проверьте логи
2. Убедитесь в правильности конфигурации
3. Проверьте документацию
4. Создайте issue в репозитории

## 🎯 Чек-лист развертывания

- [ ] Установлены зависимости
- [ ] Создан бот в Telegram
- [ ] Настроен .env файл
- [ ] Протестирован локально
- [ ] Настроен автозапуск
- [ ] Проверены логи
- [ ] Настроен мониторинг
- [ ] Создана резервная копия 