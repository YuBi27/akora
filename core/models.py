from django.db import models
from django.utils.translation import gettext_lazy as _

class Hero(models.Model):
    headline = models.TextField(_('Headline'), blank=True, null=True)
    subtext = models.TextField(_('Subtext'), blank=True, null=True)
    image = models.ImageField(_('Image'), upload_to="images/hero", blank=True)
    image_600 = models.ImageField(_('Image'), upload_to="images/hero", blank=True)

    class Meta:
        verbose_name = _('Hero')
        verbose_name_plural = _('Hero')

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
