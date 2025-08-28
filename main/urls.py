from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.index, name ="home"),
    path('russian', views.russian, name="russian"),
    path('informatics', views.math, name="informatics"),
    path('geographic', views.geographic, name="geo"),
    path('biology', views.biology, name="biology"),
    path('history', views.history, name="history"),
    path('literature', views.literature, name="literature"),
    path('signup', views.CustomRegistrationView.as_view(), name="signup"),
    path('login', views.CustomLoginView.as_view(), name="login"),
    path('logout/',  views.user_logout, name='logout'),
    path('contact_form/', views.send_email, name='contact_form'),

]