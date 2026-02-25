# work/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User, Good
from .forms import LoginForm


def login_view(request):
    """Страница входа в систему"""
    # Если пользователь уже авторизован
    if 'user_id' in request.session:
        try:
            user = User.objects.get(id=request.session['user_id'])
            return redirect_by_role(user.role.rname)
        except User.DoesNotExist:
            request.session.flush()

    if request.method == 'POST':
        login = request.POST.get('login')
        password = request.POST.get('password')

        try:
            user = User.objects.get(login=login)
            if user.check_password(password):
                # Сохраняем данные в сессии
                request.session['user_id'] = user.id
                request.session['user_name'] = user.uname
                request.session['user_role'] = user.role.rname
                request.session['is_authenticated'] = True

                messages.success(request, f'Добро пожаловать, {user.uname}!')
                return redirect_by_role(user.role.rname)
            else:
                messages.error(request, 'Неверный пароль')
        except User.DoesNotExist:
            messages.error(request, 'Пользователь не найден')

    return render(request, 'login.html', {'form': LoginForm()})


def redirect_by_role(role_name):
    """Перенаправление по роли"""
    if role_name == 'Администратор':
        return redirect('admin_page')
    elif role_name == 'Менеджер':
        return redirect('manager_page')
    elif role_name == 'Клиент':
        return redirect('client_page')
    else:
        return redirect('guest_page')


def guest_page(request):
    """Страница для гостя"""
    goods = Good.objects.all()

    # ✅ Считаем итоговую цену для каждого товара
    for good in goods:
        if good.discount > 0:
            good.final_price = good.price * (100 - good.discount) / 100
        else:
            good.final_price = good.price

    return render(request, 'guest.html', {'goods': goods})


def client_page(request):
    """Страница клиента"""
    if not request.session.get('is_authenticated'):
        messages.error(request, 'Необходимо авторизоваться')
        return redirect('login')

    try:
        user = User.objects.get(id=request.session['user_id'])
    except User.DoesNotExist:
        request.session.flush()
        return redirect('login')

    goods = Good.objects.all()

    # ✅ Считаем итоговую цену для каждого товара
    for good in goods:
        if good.discount > 0:
            good.final_price = good.price * (100 - good.discount) / 100
        else:
            good.final_price = good.price

    return render(request, 'client.html', {'user': user, 'goods': goods})


def manager_page(request):
    """Страница менеджера"""
    if not request.session.get('is_authenticated'):
        messages.error(request, 'Необходимо авторизоваться')
        return redirect('login')

    try:
        user = User.objects.get(id=request.session['user_id'])
    except User.DoesNotExist:
        request.session.flush()
        return redirect('login')

    if user.role.rname != 'Менеджер':
        messages.error(request, 'Доступ запрещен')
        return redirect_by_role(user.role.rname)

    goods = Good.objects.all()
    return render(request, 'manager.html', {'user': user, 'goods': goods})


def admin_page(request):
    """Страница администратора"""
    if not request.session.get('is_authenticated'):
        messages.error(request, 'Необходимо авторизоваться')
        return redirect('login')

    try:
        user = User.objects.get(id=request.session['user_id'])
    except User.DoesNotExist:
        request.session.flush()
        return redirect('login')

    if user.role.rname != 'Администратор':
        messages.error(request, 'Доступ запрещен')
        return redirect_by_role(user.role.rname)

    users = User.objects.all()
    goods = Good.objects.all()

    # ✅ Считаем итоговую цену для каждого товара
    for good in goods:
        if good.discount > 0:
            good.final_price = good.price * (100 - good.discount) / 100
        else:
            good.final_price = good.price

    return render(request, 'admin.html', {'user': user, 'users': users, 'goods': goods})


def logout_view(request):
    """Выход из системы"""
    request.session.flush()
    messages.info(request, 'Вы вышли из системы')
    return redirect('login')