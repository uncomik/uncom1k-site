from urllib.parse import quote

from django.conf import settings
from django.shortcuts import render


def home(request):
    phone_number = "".join(
        character for character in settings.WHATSAPP_NUMBER if character.isdecimal()
    )
    whatsapp_base_url = f"https://wa.me/{phone_number}" if phone_number else "https://wa.me/"
    message = "Привет! Хочу записаться на пробную тренировку по брейкингу."
    whatsapp_url = f"{whatsapp_base_url}?text={quote(message, safe='')}"
    return render(request, "home.html", {"whatsapp_url": whatsapp_url})