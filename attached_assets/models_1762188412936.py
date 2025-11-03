from django.db import models

class Applicant(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    experience_years = models.PositiveIntegerField(default=0)
    skills = models.TextField(blank=True)
    preferred_role = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, blank=True)
    expected_ctc = models.CharField(max_length=60, blank=True)
    resume_url = models.URLField(blank=True)
    reg_fee = models.IntegerField(default=500)                 # ₹500
    reg_payment_status = models.CharField(max_length=20, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.email})"


class Property(models.Model):
    title = models.CharField(max_length=160)
    city = models.CharField(max_length=80, blank=True)
    price = models.IntegerField()                              # ₹
    bedrooms = models.PositiveIntegerField(default=2)
    bathrooms = models.PositiveIntegerField(default=2)
    area_sqft = models.PositiveIntegerField(default=900)
    image_filename = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Properties"

    def __str__(self):
        return self.title
