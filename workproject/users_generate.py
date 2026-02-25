# users_generate.py (в корне проекта, рядом с manage.py)
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'workproject.settings')
django.setup()

from django.contrib.auth.hashers import make_password
from work.models import User, Role

# Создаём роли
roles = {
    'Администратор': Role.objects.get_or_create(rname='Администратор')[0],
    'Менеджер': Role.objects.get_or_create(rname='Менеджер')[0],
    'Клиент': Role.objects.get_or_create(rname='Клиент')[0],
}

# Создаём пользователей с хешированными паролями
users_data = [  # ✅ Обратите внимание: users_data (полное имя)
    {'login': 'admin', 'uname': 'Администратор', 'role': roles['Администратор'], 'password': 'admin123'},
    {'login': 'manager', 'uname': 'Менеджер', 'role': roles['Менеджер'], 'password': 'manager123'},
    {'login': 'client', 'uname': 'Клиент', 'role': roles['Клиент'], 'password': 'client123'},
]

# ✅ Исправленная строка ниже (было: for data in users_)
for data in users_data:  # ← Добавлено "data" и двоеточие ":"
    user, created = User.objects.get_or_create(
        login=data['login'],
        defaults={
            'uname': data['uname'],
            'role': data['role'],
            'password': make_password(data['password'])  # ✅ Хешируем пароль
        }
    )
    print(f"{'✅ Создан' if created else '⚠️ Существует'}: {data['login']}")

print("\n🎉 Готово! Пользователи созданы.")