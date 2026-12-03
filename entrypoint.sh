#!/bin/bash

# Останавливаем выполнение при любой ошибке
set -e

# Получаем количество доступных процессорных ядер
CORES=$(nproc || echo 2)

# Рассчитываем количество Gunicorn workers
WORKERS=$((2 * CORES + 1))

# Применяем миграции базы данных
echo "Running migrations..."
python manage.py migrate

# Собираем статические файлы
echo "Collecting static files..."
python manage.py collectstatic --noinput

# Запускаем Gunicorn
echo "Starting Gunicorn with $WORKERS workers..."

exec gunicorn mysite.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers $WORKERS \
    --access-logfile - \
    --error-logfile -
