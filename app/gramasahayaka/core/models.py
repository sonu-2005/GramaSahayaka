import uuid

from django.db import models
from django.utils import timezone


class HelpRequest(models.Model):
    CATEGORY_CHOICES = [
        ('Medical', 'Medical'),
        ('Police', 'Police'),
        ('Fire', 'Fire'),
        ('Other', 'Other'),
    ]

    URGENCY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('cancelled', 'Cancelled'),
    ]

    tracking_id = models.CharField(max_length=12, unique=True, editable=False, blank=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    urgency = models.CharField(max_length=10, choices=URGENCY_CHOICES, default='medium')
    location = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    language = models.CharField(max_length=10, default='en-IN')
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-submitted_at']

    def save(self, *args, **kwargs):
        if not self.tracking_id:
            self.tracking_id = uuid.uuid4().hex[:8].upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tracking_id} - {self.name} ({self.category})"

    @property
    def status_color(self):
        return {
            'pending': 'amber',
            'in_progress': 'blue',
            'resolved': 'emerald',
            'cancelled': 'slate',
        }.get(self.status, 'slate')

    @property
    def urgency_color(self):
        return {
            'low': 'emerald',
            'medium': 'amber',
            'high': 'orange',
            'critical': 'rose',
        }.get(self.urgency, 'slate')
