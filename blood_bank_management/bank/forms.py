from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile, Donation, BloodRequest, BLOOD_GROUPS

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)
    phone = forms.CharField(max_length=20)
    address = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}))
    blood_group = forms.ChoiceField(choices=BLOOD_GROUPS)

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            Profile.objects.create(
                user=user, role=self.cleaned_data["role"],
                phone=self.cleaned_data["phone"], address=self.cleaned_data["address"],
                blood_group=self.cleaned_data["blood_group"]
            )
        return user

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ["blood_group", "units", "donated_on", "notes"]
        widgets = {"donated_on": forms.DateInput(attrs={"type": "date"})}

class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ["blood_group", "units", "hospital", "needed_by", "reason"]
        widgets = {"needed_by": forms.DateInput(attrs={"type": "date"})}
