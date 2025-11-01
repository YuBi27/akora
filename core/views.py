# core/views.py
from django.shortcuts import render
from .models import Hero, Service, Testimonial, SiteSettings  # Removed Reason

def index(request):
    context = {
        'hero': Hero.objects.first(),                      # перший блок Hero
        'services': Service.objects.all(),                # усі послуги
        # 'reasons': Reason.objects.all(),               # блок "Dlaczego my" - поки відключено
        'testimonials': Testimonial.objects.all(),        # усі відгуки
        'site_settings': SiteSettings.objects.first(),    # налаштування сайту
    }
    return render(request, 'core/index.html', context)
