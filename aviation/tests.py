from django.contrib.auth.models import User
from django.test import TestCase


class AccessTests(TestCase):
    """The airline tables are unmanaged, so these cover only the checks made before any query."""

    def test_new_account_cannot_change_records_or_read_personal_data(self):
        self.client.force_login(User.objects.create_user("visitor", password="not-used-here"))
        for url in ("/flights/add/", "/flights/1/delete/", "/airports/1/edit/",
                    "/passengers/", "/passengers/1/", "/bookings/", "/crew/"):
            self.assertEqual(self.client.get(url).status_code, 403, url)

    def test_anonymous_is_sent_to_login(self):
        response = self.client.get("/passengers/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response["Location"])
