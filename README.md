# BREAK / POINT

Сайт школы брейкинга на Django. Локально запустить:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

## Публикация

Проект подготовлен для бесплатного Render Web Service через Blueprint. После отправки проекта в GitHub откройте [создание Render Blueprint](https://render.com/deploy?repo=https%3A%2F%2Fgithub.com%2Funcomik%2Funcom1k-site), войдите в Render и подтвердите создание сервиса.

Render развернёт сайт по адресу:

**https://breakpoint-dance-studio.onrender.com**

В бесплатном тарифе сервис может засыпать при отсутствии посещений; первый запрос после паузы иногда загружается дольше.

Чтобы кнопки записи открывали чат студии, укажите `WHATSAPP_NUMBER` в настройках Environment сервиса в Render: только цифры, включая код страны, например `79001234567`. Затем выполните redeploy сервиса.
