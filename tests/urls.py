from django.urls import path
from . import views

urlpatterns = [
    path('test_list', views.test_list, name ="test_list"),
    path('<int:test_id>', views.take_test, name='take_test'),
    path('russian-test/', views.take_russian_test, name='take_russian_test'),
    path('math-test/', views.take_math_test, name='take_math_test'),
    path('geo-test/', views.take_geo_test, name='take_geo_test'),
    path('biology-test/', views.take_biology_test, name='take_biology_test'),
    path('history-test/', views.take_history_test, name='take_history_test'),
    path('literature-test/', views.take_literature_test, name='take_literature_test'),
    path('test_result/', views.test_result, name='test_result'),


    #path('russian', views.tests, name ="tests"),
    #path('<int:pk>', views.TestDetailView.as_view(), name='news-detail')
]