from django import forms

from .models import Question


class QuizForm(forms.Form):
    def __init__(self, *args, **kwargs):
        questions = kwargs.pop('questions')
        super().__init__(*args, **kwargs)
        for question in questions:
            choices = [
                ('A', question.option_a),
                ('B', question.option_b),
            ]
            if question.option_c:
                choices.append(('C', question.option_c))
            if question.option_d:
                choices.append(('D', question.option_d))
            self.fields[str(question.pk)] = forms.ChoiceField(
                label=question.prompt,
                choices=choices,
                widget=forms.RadioSelect(attrs={'class': 'form-check-input quiz-radio'}),
                required=True,
            )

