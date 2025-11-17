from django.urls import path

from . import views

app_name = 'learning'

urlpatterns = [
    path('', views.module_list, name='module_list'),
    path('<int:pk>/', views.module_detail, name='module_detail'),
]

