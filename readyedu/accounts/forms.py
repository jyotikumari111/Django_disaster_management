from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class StyledMixin:
    field_classes = {
        forms.EmailField: 'form-control',
        forms.CharField: 'form-control',
        forms.ChoiceField: 'form-select',
        forms.BooleanField: 'form-check-input',
    }

    def _init_styles(self):
        for name, field in self.fields.items():
            widget = field.widget
            css_class = 'form-control'
            if isinstance(field, forms.BooleanField):
                css_class = 'form-check-input'
            elif isinstance(widget, forms.Select):
                css_class = 'form-select'
            widget.attrs.setdefault('class', css_class)
            widget.attrs.setdefault('placeholder', field.label)
            if field.required and 'placeholder' in widget.attrs:
                widget.attrs['placeholder'] = f"{field.label} *"


class SignUpForm(StyledMixin, UserCreationForm):
    email = forms.EmailField(required=True, help_text="We'll use this to send preparedness updates.")

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'username', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._init_styles()
        self.fields['password1'].help_text = "Use at least 8 characters with a number and a symbol."
        self.fields['password2'].help_text = ""
        self.fields['email'].widget.attrs['placeholder'] = 'college email'

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class StyledAuthenticationForm(StyledMixin, AuthenticationForm):
    username = forms.CharField(label="Username or email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._init_styles()

