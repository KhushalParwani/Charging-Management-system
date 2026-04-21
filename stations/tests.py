from django.test import TestCase
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import Station


class StationModelTests(TestCase):
    def setUp(self):
        self.station = Station.objects.create(
            name='Test Station',
            location_address='123 Main St, Test City',
            pin_code='110001',
            connector_type='ccs',
            status='operational',
            image=SimpleUploadedFile(
                name='test.jpg',
                content=b'file_content',
                content_type='image/jpeg'
            )
        )

    def test_station_creation(self):
        self.assertEqual(self.station.name, 'Test Station')
        self.assertEqual(self.station.status, 'operational')

    def test_station_str(self):
        self.assertEqual(str(self.station), 'Test Station - Operational')


class StationViewTests(TestCase):
    def setUp(self):
        self.station = Station.objects.create(
            name='Test Station',
            location_address='123 Main St, Test City',
            pin_code='110001',
            connector_type='type2',
            status='operational',
            image=SimpleUploadedFile(
                name='test.jpg',
                content=b'file_content',
                content_type='image/jpeg'
            )
        )

    def test_dashboard_view(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Station')

    def test_api_stats_view(self):
        response = self.client.get(reverse('api_stats'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['total_stations'], 1)
        self.assertEqual(data['operational'], 1)
