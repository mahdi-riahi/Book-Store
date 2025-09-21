from django.test import TestCase
from django.urls import reverse


class PagesTest(TestCase):
    def test_home_page_url(self):
        response1 = self.client.get('/')
        self.assertEqual(response1.status_code, 200)
        response2 = self.client.get(reverse('home'))
        self.assertEqual(response2.status_code, 200)
        self.assertContains(response2, 'Home Page')

    def test_home_page_template(self):
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'home.html')

    def test_about_page_url(self):
        response1 = self.client.get('/about/')
        self.assertEqual(response1.status_code, 200)
        response2 = self.client.get(reverse('about'))
        self.assertEqual(response2.status_code, 200)
        self.assertContains(response2, 'About Us Page')

    def test_about_page_template(self):
        response = self.client.get('/about/')
        self.assertTemplateUsed(response, 'pages/about.html')

    def test_contact_page_url(self):
        response1 = self.client.get('/contact/')
        self.assertEqual(response1.status_code, 200)
        response2 = self.client.get(reverse('contact'))
        self.assertEqual(response2.status_code, 200)
        self.assertContains(response2, 'Contact Us Page')

    def test_contact_page_template(self):
        response = self.client.get('/contact/')
        self.assertTemplateUsed(response, 'pages/contact.html')
