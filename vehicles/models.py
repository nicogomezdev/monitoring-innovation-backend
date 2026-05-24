from django.db import models
from django.conf import settings

class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    locality = models.CharField(max_length=100)
    applicant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name = 'vehicles'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.brand}, {self.locality}, {self.applicant}'