from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import FormView

from .forms import SignUpForm, StyledAuthenticationForm


class SignUpView(FormView):
    template_name = 'accounts/signup.html'
    form_class = SignUpForm
    success_url = reverse_lazy('dashboard:home')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        messages.success(self.request, "Welcome aboard! Let's build campus resilience together.")
        return redirect(self.get_success_url())


class ReadyLoginView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = StyledAuthenticationForm

    def form_valid(self, form):
        messages.success(self.request, "Glad to see you again. Stay prepared!")
        return super().form_valid(form)


@login_required
def ready_logout(request):
    logout(request)
    messages.success(request, "You have been signed out. See you soon!")
    return redirect('landing')
