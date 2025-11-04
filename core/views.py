from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives
from email.mime.image import MIMEImage
from django.template.loader import render_to_string
from django.conf import settings
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from .forms import ContactForm
from .models import Hero, Service, Testimonial, SiteSettings  # Removed Reason

def index(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            subject = _("Nowa wiadomość od akorasp.com")
            from_email = settings.DEFAULT_FROM_EMAIL
            to = ['biuro@akorasp.com']

            text_content = (
                f'Nazwa: {data["name"]}\n'
                f'Email: {data["email"]}\n'
                f'Wiadomość: \n{data["message"]}'
            )
            html_content = render_to_string("email/contact_email.html", data)
            msg = EmailMultiAlternatives(subject, text_content, from_email, to)
            msg.attach_alternative(html_content, "text/html")
            with open("static/assets/img/logo.png", "rb") as f:
                logo = MIMEImage(f.read())
                logo.add_header("Content-ID", "<logo.png>")  # Обязательно угловые скобки!
                logo.add_header("Content-Disposition", "inline", filename="logo.png")
                msg.attach(logo)

            msg.send()

            messages.success(request, _("You message send successfully!"))
            return redirect(reverse("index") + "#napisz")
    else:
        form = ContactForm()

    context = {
        'form': form,
        'hero': Hero.objects.first(),                      # перший блок Hero
        'services': Service.objects.all(),                # усі послуги
        # 'reasons': Reason.objects.all(),               # блок "Dlaczego my" - поки відключено
        'testimonials': Testimonial.objects.all(),        # усі відгуки
        'site_settings': SiteSettings.objects.first(),    # налаштування сайту
    }
    return render(request, 'core/index.html', context)
