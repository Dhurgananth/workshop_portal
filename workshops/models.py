from django.db import models
from django.contrib.auth.models import User
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator
)
from django.core.exceptions import ValidationError
from django.utils import timezone


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to="profiles/",
        default="profiles/default.png",
        blank=True
    )

    def __str__(self):
        return self.user.username


class Workshop(models.Model):

    title = models.CharField(max_length=200)

    speaker_name = models.CharField(max_length=150)

    session_date = models.DateTimeField()

    end_date = models.DateTimeField()

    venue = models.CharField(max_length=200)

    seat_limit = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(500)
        ]
    )

    description = models.TextField()

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def clean(self):

        super().clean()

        if self.session_date and self.end_date:

            if self.end_date <= self.session_date:
                raise ValidationError(
                    "End date must be after session start date."
                )

            if self.session_date < timezone.now():
                raise ValidationError(
                    "Workshop date cannot be in the past."
                )

    def __str__(self):
        return self.title


class WorkshopProposal(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    speaker_name = models.CharField(max_length=150)

    proposed_date = models.DateTimeField()

    venue = models.CharField(max_length=200)

    seat_limit = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    description = models.TextField()

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    def clean(self):

        super().clean()

        if self.proposed_date and self.proposed_date < timezone.now():
            raise ValidationError(
                "Proposed workshop date must be in the future."
            )

    def __str__(self):
        return self.title