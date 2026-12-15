from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator

BLOOD_GROUPS = [
    ("A+", "A+"), ("A-", "A-"), ("B+", "B+"), ("B-", "B-"),
    ("AB+", "AB+"), ("AB-", "AB-"), ("O+", "O+"), ("O-", "O-"),
]

class Profile(models.Model):
    ROLE_CHOICES = [("DONOR", "Donor"), ("PATIENT", "Patient")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

class Donation(models.Model):
    donor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="donations")
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    units = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    donated_on = models.DateField()
    notes = models.TextField(blank=True)
    verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.blood_group} - {self.units} unit(s)"

class BloodRequest(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"), ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"), ("FULFILLED", "Fulfilled"),
    ]
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="blood_requests")
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    units = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    hospital = models.CharField(max_length=150)
    needed_by = models.DateField()
    reason = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="PENDING")
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.blood_group} request by {self.patient.username}"
