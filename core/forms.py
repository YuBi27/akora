from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        label="Imię i nazwisko",
        required=True,
        widget=forms.TextInput(attrs={
            "placeholder": "Jan Kowalski",
            "class": "form__input-name",
        })
    )
    email = forms.EmailField(
        label="Adres e‑mail",
        required=True,
        widget=forms.EmailInput(attrs={
            "placeholder": "jan.kowalski@firma.pl",
            "class": "form__input-email",
        })
    )
    message = forms.CharField(
        label="Wiadomość",
        required=True,
        widget=forms.Textarea(attrs={
        "placeholder": "Potrzebujemy wsparcia w kompletacji i pakowaniu...",
        "class": "form__input-message",
    }))