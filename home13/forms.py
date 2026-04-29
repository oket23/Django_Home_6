from django import forms
from django.core.exceptions import ValidationError

class AppReviewForm(forms.Form):
    STARS_CHOICES = [
        ('1', '1 зірка'),
        ('2', '2 зірки'),
        ('3', '3 зірки'),
        ('4', '4 зірки'),
        ('5', '5 зірок'),
    ]

    nickname = forms.CharField(label="Нік", max_length=50)
    email = forms.EmailField(label="Email")
    stars = forms.ChoiceField(choices=STARS_CHOICES, widget=forms.RadioSelect, label="Кількість зірочок додатка")
    description = forms.CharField(widget=forms.Textarea(attrs={'rows': 4}), label="Опис вашого досвіду")

    def clean_nickname(self):
        nickname = self.cleaned_data.get('nickname')
        if len(nickname) < 3:
            raise ValidationError("Нік повинен містити мінімум 3 символи!")
        return nickname

class BookReviewForm(forms.Form):
    nickname = forms.CharField(label="Нік", max_length=50)
    rating = forms.IntegerField(label="Ваш рейтинг книги (від 0 до 100)", min_value=0, max_value=100, widget=forms.NumberInput(attrs={'placeholder': 'Наприклад: 85'}))
    review_text = forms.CharField(widget=forms.Textarea(attrs={'rows': 5}), label="Рецензія на книгу")
    has_spoilers = forms.BooleanField(required=False, label="Містить спойлери")

class PersonSearchForm(forms.Form):
    full_name = forms.CharField(label="ПІБ", max_length=150, required=False, widget=forms.TextInput(attrs={'placeholder': 'Введіть ім\'я...'}))
    city = forms.CharField(label="Місто", max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Введіть місто...'}))