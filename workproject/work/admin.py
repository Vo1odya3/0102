from django.contrib import admin
from .models import Role, Category, Manufacturer, Supplier, OPP, Status, User, Good, Order

admin.site.register(Role)
admin.site.register(Category)
admin.site.register(Manufacturer)
admin.site.register(Supplier)
admin.site.register(OPP)
admin.site.register(Status)
admin.site.register(User)
admin.site.register(Good)
admin.site.register(Order)