from django.db import models

class Hero(models.Model):
    headline = models.CharField(max_length=400)
    subtext = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Hero'
        verbose_name_plural = 'Hero'

    def __str__(self):
        return self.headline[:50]

class Service(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

class Testimonial(models.Model):
    author = models.CharField(max_length=200)
    text = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.author}: {self.text[:30]}"

class SiteSettings(models.Model):
    site_title = models.CharField(max_length=200, default='AKORA — Ludzie, na których możesz polegać.')
    footer_text = models.CharField(max_length=200, default='© 2025 AKORA. Wszelkie prawa zastrzeżone.')

    class Meta:
        verbose_name = 'Site settings'
        verbose_name_plural = 'Site settings'

    def __str__(self):
        return 'Site settings'
