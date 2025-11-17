from django import forms

from .models import Feedback


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['category', 'message']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Share your thoughts, suggestions, or concerns about disaster preparedness...'
            }),
        }
        labels = {
            'category': 'Category',
            'message': 'Your Feedback',
        }
        help_texts = {
            'message': 'Help us improve by sharing your ideas, campus needs, or any issues you\'ve encountered.',
        }

