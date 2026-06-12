from django import forms
from django.core.validators import RegexValidator


class MurojaatForm(forms.Form):
    mavzu = forms.CharField(
        max_length=150,
        label="Mavzu",
        widget=forms.TextInput(attrs={'placeholder': 'Murojaat mavzusini kiriting...'})
    )

    email = forms.EmailField(
        label="Email manzilingiz",
        widget=forms.EmailInput(attrs={'placeholder': 'example@gmail.com'})
    )

    tel_kod = RegexValidator(
        regex=r'^\+998\d{9}$',
        message="Telefon raqami '+998XXXXXXXXX' formatida bo'lishi kerak."
    )

    tel = forms.CharField(
        validators=[tel_kod],
        max_length=13,
        label="Telefon raqamingiz",
        widget=forms.TextInput(attrs={'placeholder': '+998901234567'})
    )