from urllib.parse import parse_qs, urlparse

from django.test import TestCase, override_settings


class HomePageTests(TestCase):
    def test_homepage_shows_studio_sections_and_whatsapp_booking(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="schedule"')
        self.assertContains(response, 'id="team"')
        self.assertContains(response, 'id="contacts"')
        self.assertContains(response, "Узнать расписание")
        self.assertContains(response, "Спросить в WhatsApp")
        self.assertContains(response, "https://wa.me/?text=")

    @override_settings(WHATSAPP_NUMBER="+7 (900) 123-45-67")
    def test_booking_link_uses_configured_phone_and_prefilled_message(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "https://wa.me/79001234567?text=",
        )
        href = "https://wa.me/79001234567?" + response.content.decode().split(
            "https://wa.me/79001234567?", 1
        )[1].split('"', 1)[0]
        self.assertIn("Хочу записаться на пробную тренировку", parse_qs(urlparse(href).query)["text"][0])
