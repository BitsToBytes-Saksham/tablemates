from django import forms
from core import policy


class DemoLoginForm(forms.Form):
    username = forms.CharField(label="Demo user ID", max_length=64)
    password = forms.CharField(label="Demo password", max_length=128, widget=forms.PasswordInput)


class ReportForm(forms.Form):
    subject = forms.SlugField(max_length=24, widget=forms.HiddenInput)
    context = forms.ChoiceField(choices=[("line", "Profile line"), ("message", "Message"), ("conduct", "Conduct at a table")])
    message = forms.UUIDField(required=False, widget=forms.HiddenInput)
    category = forms.ChoiceField(choices=[("", "Choose a category")] + list(policy.REPORT_CATEGORIES.items()))
    note = forms.CharField(label="Optional note — fictional information only", required=False,
                          max_length=policy.REPORT_NOTE_MAX_CHARS, widget=forms.Textarea(attrs={"rows": 4}))
