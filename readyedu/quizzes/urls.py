from django.urls import path

from . import views

app_name = 'quizzes'

urlpatterns = [
    path('', views.quiz_list, name='quiz_list'),
    path('<int:pk>/', views.take_quiz, name='take_quiz'),
    path('<int:quiz_pk>/attempt/<int:attempt_pk>/', views.quiz_result, name='quiz_result'),
]

