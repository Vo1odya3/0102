from django.test import TestCase, Client
from django.urls import reverse
from work.models import User, Role


class AccessControlTest(TestCase):
    """Тестирование контроля доступа к страницам"""

    def setUp(self):
        """Создание клиентов и пользователей для тестов"""
        # Создаём HTTP-клиент для эмуляции запросов
        self.client = Client()
        # Создаём роль "Гость"
        self.role_guest = Role.objects.create(rname="Гость")
        # Создаём роль "Менеджер"
        self.role_manager = Role.objects.create(rname="Менеджер")
        # Создаём пользователя-менеджера с хешированным паролем
        self.manager = User.objects.create(
            uname="Петров П.П.",
            role=self.role_manager,
            login="manager1"
        )
        self.manager.set_password("manager123")
        self.manager.save()

    def test_guest_page_access(self):
        """Проверка доступа к странице гостя без авторизации"""
        # Отправляем GET-запрос на страницу гостя
        response = self.client.get(reverse('guest_page'))
        # Проверяем, что страница доступна (статус 200 OK)
        self.assertEqual(response.status_code, 200)
        # Проверяем, что используется правильный шаблон
        self.assertTemplateUsed(response, 'guest.html')

    def test_manager_page_requires_auth(self):
        """Проверка требования авторизации для страницы менеджера"""
        # Отправляем GET-запрос на страницу менеджера без входа
        response = self.client.get(reverse('manager_page'))
        # Проверяем перенаправление на страницу входа (статус 302)
        self.assertEqual(response.status_code, 302)
        # Авторизуемся под менеджером
        self.client.login(login='manager1', password='manager123')
        # Повторяем запрос после авторизации
        response = self.client.get(reverse('manager_page'))
        # Проверяем успешный доступ (статус 200 OK)
        self.assertEqual(response.status_code, 200)