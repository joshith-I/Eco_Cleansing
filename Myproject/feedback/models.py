# feedback/models.py

from django.db import models

class Feedback(models.Model):
    rating = models.IntegerField()           # Star rating: 1 to 5
    comment = models.TextField(blank=True)   # User's written feedback (optional)
    reply = models.TextField(blank=True)     # Admin's reply (optional)
    replied = models.BooleanField(default=False)  # Has admin replied?
    created_at = models.DateTimeField(auto_now_add=True)  # Auto timestamp

    def __str__(self):
        return f"Feedback #{self.id} - Rating: {self.rating}"