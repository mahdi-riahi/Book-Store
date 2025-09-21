from django.test import TestCase
from django.urls import reverse

from .models import CustomUser


class AccountsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.custom_user = CustomUser.objects.create_user(
            username='Mehrabad',
            password='84jfr89h23fh11',
            age=43,
            email='45ffd@example.com',
        )

    # Custom user model, objects
    def test_custom_user_object(self):
        self.assertTrue(CustomUser.objects.filter(username='Mehrabad').exists())

    # not logged in
    def test_not_logged_in(self):
        response1 = self.client.get('/')
        self.assertContains(response1, 'Log in')
        self.assertContains(response1, 'Sign up')

        response2 = self.client.get(reverse('login'))
        self.assertContains(response2, 'form')

        response3 = self.client.get(reverse('signup'))
        self.assertContains(response3, 'form')

    # signup
    def test_signup_url(self):
        response1 = self.client.get('/accounts/signup/')
        self.assertEqual(response1.status_code, 200)

        response2 = self.client.get(reverse('signup'))
        self.assertEqual(response2.status_code, 200)

    def test_signup(self):
        response = self.client.post(reverse('signup'), {
            'username': 'mani725',
            'age': 27,
            'first_name': 'Mani',
            'email': '3443@gmail.com',
            'password1': 'yfha98uj8AJ8h8//',
            'password2': 'yfha98uj8AJ8h8//',
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(CustomUser.objects.last().username, 'mani725')
        self.assertEqual(CustomUser.objects.last().age, 27)
        self.assertEqual(CustomUser.objects.last().first_name, 'Mani')
        self.assertEqual(CustomUser.objects.last().email, '3443@gmail.com')

    # login
    def test_login_url(self):
        response1 = self.client.get('/accounts/login/')
        self.assertEqual(response1.status_code, 200)

        response2 = self.client.get(reverse('login'))
        self.assertEqual(response2.status_code, 200)

    def test_login_logout(self):
        response1 = self.client.post(reverse('login'), {
            'username': 'Mehrabad',
            'password': '84jfr89h23fh11',
        })
        self.assertEqual(response1.status_code, 302)
        # logged in -> checking elements in different pages
        response2 = self.client.get('/')
        self.assertContains(response2, 'welcome Mehrabad')

        response3 = self.client.get('/accounts/login/')
        self.assertContains(response3, 'You have already logged in')

        response4 = self.client.get('/accounts/signup/')
        self.assertContains(response4, 'You have already logged in')

        # log out
        response5 = self.client.post(reverse('logout'))
        self.assertEqual(response5.status_code, 302)
