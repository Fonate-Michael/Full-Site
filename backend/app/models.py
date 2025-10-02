from django.db import models

# Create your models here.

class PortfolioImage(models.Model):
    CATEGORY_CHOICES = [
        ('logos', 'Brand Identity'),
        ('banners', 'Banners'),
        ('flyers', 'Flyers'),
        ('mockups', 'Mockups'),
        ('bookcovers', 'Book Covers'),
    ]

    title = models.CharField(max_length=255)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='portfolio/')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({self.category})"
