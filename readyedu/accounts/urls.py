from django.urls import path

from .views import ReadyLoginView, SignUpView, ready_logout

app_name = 'accounts'

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', ReadyLoginView.as_view(), name='login'),
    path('logout/', ready_logout, name='logout'),
]

