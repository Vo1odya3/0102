from django.test import TestCase
from work.models import User, Role, Good, Category, Manufacturer, Supplier

class UserPasswordTest(TestCase):
    """Тестирование безопасности паролей в модели User"""

    def setUp(self):
        """Создание тестовых данных перед каждым тестом"""
        # Создаём роль "Клиент" в тестовой базе данных
        self.role = Role.objects.create(rname="Клиент")

    def test_password_hashing(self):
        """Проверка хеширования и проверки пароля"""
        # Создаём пользователя через конструктор модели
        user = User(
            uname="Иванов Иван",
            role=self.role,
            login="ivanov_test"
        )
        # Устанавливаем пароль через метод с хешированием
        user.set_password("MySecret123!")
        # Сохраняем объект в тестовую базу данных
        user.save()

        # Проверяем, что пароль не хранится в открытом виде
        self.assertNotEqual(user.password, "MySecret123!")
        # Проверяем, что хеш начинается с префикса алгоритма (pbkdf2_sha256)
        self.assertTrue(user.password.startswith('pbkdf2_sha256_'))
        # Проверяем корректность метода проверки пароля
        self.assertTrue(user.check_password("MySecret123!"))
        # Проверяем отклонение неверного пароля
        self.assertFalse(user.check_password("WrongPassword"))


class GoodModelTest(TestCase):
    """Тестирование модели товара (Good)"""

    def setUp(self):
        """Создание зависимых объектов для товара"""
        # Создаём категорию для связи по внешнему ключу
        self.category = Category.objects.create(cname="Кроссовки")
        # Создаём производителя для связи по внешнему ключу
        self.manufacturer = Manufacturer.objects.create(mname="Nike")
        # Создаём поставщика для связи по внешнему ключу
        self.supplier = Supplier.objects.create(supname="ООО Спорт")

    def test_good_creation(self):
        """Проверка создания и расчётов товара"""
        # Создаём товар со всеми обязательными полями
        good = Good.objects.create(
            article="NK-001",  # Артикул товара
            gname="Nike Air Max",  # Название товара
            uom="пара",  # Единица измерения
            price=15000,  # Базовая цена
            supplier=self.supplier,  # Связь с поставщиком
            manufacturer=self.manufacturer,  # Связь с производителем
            category=self.category,  # Связь с категорией
            discount=20,  # Скидка в процентах
            quantity_in_stock=50,  # Остаток на складе
            description="Классические кроссовки"  # Описание
        )

        # Проверяем сохранение названия товара
        self.assertEqual(good.gname, "Nike Air Max")
        # Проверяем корректность связи с категорией
        self.assertEqual(good.category.cname, "Кроссовки")
        # Проверяем остаток на складе
        self.assertEqual(good.quantity_in_stock, 50)
        # Проверяем расчёт цены со скидкой (15000 * 0.8 = 12000)
        discounted_price = good.price * (100 - good.discount) / 100
        self.assertEqual(discounted_price, 12000)