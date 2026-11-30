from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError

from .models import Workshop, Profile, WorkshopProposal


class SignupForm(UserCreationForm):

    email = forms.EmailField(required=True)

    profile_image = forms.ImageField(required=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password1",
            "password2"
        ]

    def clean_email(self):
        email = self.cleaned_data["email"]

        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("Email already registered.")

        return email

    def clean_profile_image(self):

        image = self.cleaned_data.get("profile_image")

        if image:

            allowed = ["jpg", "jpeg", "png", "webp"]

            ext = image.name.rsplit(".", 1)[-1].lower()

            if ext not in allowed:
                raise ValidationError(
                    "Only JPG, PNG and WEBP images are allowed."
                )

            if image.size > 2 * 1024 * 1024:
                raise ValidationError(
                    "Image size must be below 2 MB."
                )

        return image


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ["image"]

    def clean_image(self):

        image = self.cleaned_data.get("image")

        if image:

            allowed = ["jpg", "jpeg", "png", "webp"]

            ext = image.name.rsplit(".", 1)[-1].lower()

            if ext not in allowed:
                raise ValidationError(
                    "Only JPG, PNG and WEBP images are allowed."
                )

            if image.size > 2 * 1024 * 1024:
                raise ValidationError(
                    "Image size must be below 2 MB."
                )

        return image


class WorkshopForm(forms.ModelForm):

    class Meta:
        model = Workshop

        fields = [
            "title",
            "speaker_name",
            "session_date",
            "end_date",
            "venue",
            "seat_limit",
            "description"
        ]

        widgets = {
            "session_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"}
            ),

            "end_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"}
            ),

            "description": forms.Textarea(
                attrs={"rows": 4}
            ),
        }


class ProposalForm(forms.ModelForm):

    class Meta:
        model = WorkshopProposal

        fields = [
            "title",
            "speaker_name",
            "proposed_date",
            "venue",
            "seat_limit",
            "description"
        ]

        widgets = {
            "proposed_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"}
            )
        }