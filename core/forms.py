from django import forms


class DemoLoginForm(forms.Form):
    username = forms.CharField(label="Demo user ID", max_length=64)
    password = forms.CharField(label="Demo password", max_length=128, widget=forms.PasswordInput)
