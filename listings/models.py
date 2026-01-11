from django.db import models
from django.contrib.auth.models import User


class Listing(models.Model):
    """Property listing model"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Booking(models.Model):
    """Booking model"""
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name='bookings')
    user_email = models.EmailField()
    check_in = models.DateField()
    check_out = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking for {self.listing.title} by {self.user_email}"
