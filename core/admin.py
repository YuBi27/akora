from django.contrib import admin
from .models import Hero, Service, Testimonial, SiteSettings

@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ('headline', 'subtext', 'image')

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('author', 'order')
    list_editable = ('order',)

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # ensure only one instance
        return not SiteSettings.objects.exists()
