from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model


class AccountsTest(TestCase):
    username = 'Mehrabad'
    password = '84jfr89h23fh11'
    email = '45ffd@example.com'

    # not authenticated
    def test_not_authenticated(self):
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
        self.assertEqual(get_user_model().objects.last().username, 'mani725')
        self.assertEqual(get_user_model().objects.last().age, 27)
        self.assertEqual(get_user_model().objects.last().first_name, 'Mani')
        self.assertEqual(get_user_model().objects.last().email, '3443@gmail.com')

    # login
    def test_login_url(self):
        response1 = self.client.get('/accounts/login/')
        self.assertEqual(response1.status_code, 200)

        response2 = self.client.get(reverse('login'))
        self.assertEqual(response2.status_code, 200)

    def test_login_logout(self):
        custom_user = get_user_model().objects.create_user(
            username=self.username,
            password=self.password,
            age=43,
            email=self.email,
        )
        self.assertTrue(get_user_model().objects.filter(username=self.username).exists())

        response1 = self.client.post(reverse('login'), {
            'username': self.username,
            'password': self.password,
        })
        self.assertEqual(response1.status_code, 302)

        # logged in -> checking elements in different pages
        response2 = self.client.get('/')
        self.assertContains(response2, f'welcome {self.username}')
        response3 = self.client.get('/accounts/login/')
        self.assertContains(response3, 'You have already logged in')
        response4 = self.client.get('/accounts/signup/')
        self.assertContains(response4, 'You have already logged in')

        # log out after log in
        response5 = self.client.post(reverse('logout'))
        self.assertEqual(response5.status_code, 302)
