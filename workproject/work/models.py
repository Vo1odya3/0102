from django.db import models
from django.contrib.auth.hashers import make_password, check_password as django_check_password


class Role(models.Model):
    rname = models.CharField(max_length=50, verbose_name="Название роли")

    def __str__(self):
        return self.rname


class Category(models.Model):
    cname = models.CharField(max_length=100)

    def __str__(self):
        return self.cname


class Manufacturer(models.Model):
    mname = models.CharField(max_length=100)

    def __str__(self):
        return self.mname


class Supplier(models.Model):
    supname = models.CharField(max_length=100)

    def __str__(self):
        return self.supname


class OPP(models.Model):
    adress = models.CharField(max_length=200)

    def __str__(self):
        return self.adress


class Status(models.Model):
    sname = models.CharField(max_length=50)

    def __str__(self):
        return self.sname


class User(models.Model):
    """✅ Кастомная модель пользователя (по ТЗ)"""
    uname = models.CharField(max_length=100, verbose_name="ФИО")
    role = models.ForeignKey(Role, on_delete=models.CASCADE, verbose_name="Роль")
    login = models.CharField(max_length=50, unique=True, verbose_name="Логин")
    password = models.CharField(max_length=128, verbose_name="Пароль")

    def __str__(self):
        return f"{self.uname} ({self.role.rname})"

    def check_password(self, password):
        """✅ Безопасная проверка пароля через Django hashers"""
        return django_check_password(password, self.password)

    def set_password(self, password):
        """✅ Установка пароля с хешированием"""
        self.password = make_password(password)
        self.save()


class Good(models.Model):
    article = models.CharField(max_length=50)
    gname = models.CharField(max_length=100)
    uom = models.CharField(max_length=20)
    price = models.IntegerField()
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    discount = models.IntegerField(default=0)
    quantity_in_stock = models.IntegerField()
    description = models.TextField()
    photo = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.gname


class Order(models.Model):
    good = models.ForeignKey(Good, on_delete=models.CASCADE, related_name='orders')
    amount = models.IntegerField()
    order_date = models.DateField()
    delivery_date = models.DateField()
    opp = models.ForeignKey(OPP, on_delete=models.CASCADE)
    client = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.IntegerField()
    status = models.ForeignKey(Status, on_delete=models.CASCADE)

    def __str__(self):
        return f"Заказ #{self.code}"