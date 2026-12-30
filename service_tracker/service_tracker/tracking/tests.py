from django.test import TestCase
from reports.models import Report


class TrackingTests(TestCase):
    def test_confirmation_link_and_manual_search(self):
        report = Report.objects.create(category='Pothole', description='Test report')
        url = '/track/?ref=' + report.reference_number
        response = self.client.get(url)
        self.assertEqual(response.context['report'], report)
        self.assertContains(response, report.reference_number)
        # A manual search must take priority over the previous link.
        missing = self.client.post(url, {'reference_number': 'INVALID'})
        self.assertContains(missing, 'No report found')
        manual = self.client.post('/track/', {'reference_number': report.reference_number.lower()})
        self.assertEqual(manual.context['report'], report)
