from django.test import TestCase
from django.utils import timezone
from django.contrib.auth.models import User
from .models import TravelOption, Booking

class BookingFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('alice', 'a@a.com', 'pass12345')
        self.travel = TravelOption.objects.create(
            travel_id='FL100',
            type='Flight',
            source='Jalandhar',
            destination='Delhi',
            datetime=timezone.now() + timezone.timedelta(days=1),
            price=1500,
            available_seats=10
        )

    def test_booking_reduces_seats(self):
        self.client.login(username='alice', password='pass12345')
        res = self.client.post(f'/travel/{self.travel.pk}/book/', {'number_of_seats': 2})
        self.assertEqual(res.status_code, 302)
        self.travel.refresh_from_db()
        self.assertEqual(self.travel.available_seats, 8)
