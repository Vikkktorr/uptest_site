from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

from .forms import LoginForm
from .forms import RegistrationForm


def index(request):

    return render(request, 'main/index.html',)

def russian(request):
    return render(request, 'main/russian.html')

def math(request):
    return render(request, 'main/math.html')
def geographic(request):
    return render(request, 'main/geographic.html')

def biology(request):
    return render(request, 'main/biology.html')

def history(request):
    return render(request, 'main/history.html')

def literature(request):
    return render(request, 'main/literature.html')

def registration(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('/')
    else:
        form = UserCreationForm()
    return render(request, 'main/signup.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('login')

class CustomLoginView(LoginView):
    authentication_form = LoginForm
    template_name = 'main/login.html'
    extra_context = {'title': 'Авторизация на сайте'}

    def get_success_url(self):
        return reverse_lazy('home')


class CustomRegistrationView(CreateView):
    form_class = RegistrationForm
    template_name = 'main/signup.html'
    extra_context = {'title': 'Регистрация на сайте'}

    def get_success_url(self):
        return reverse_lazy('login')

    def form_valid(self, form):
        user = form.save()
        return super().form_valid(form)

def send_email(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            login = form.cleaned_data['login']
            message = form.cleaned_data['message']

            # Формируем текст сообщения
            email_message = f'ФИО: {name}\nЛогин: {login}\n\nДолжность: {message}'

            # Отправляем сообщение на указанный адрес электронной почты
            send_mail(
                subject='Новый запрос на права администратора',
                message=email_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=['uptestsupp@yandex.ru'],  # Замените на ваш адрес электронной почты администратора
            )

            # Перенаправляем пользователя на страницу с подтверждением
            return render(request, 'main/shipped.html')
    else:
        form = ContactForm()

    return render(request, 'main/contact_form.html', {'form': form})
