from django.test import TestCase
from blog.models import Post
from django.contrib.auth.models import User

class PostTestCase(TestCase):
    def setUp(self):
        user = User.objects.create_user(username="new user", password='123456')
        Post.objects.create(title='title', description='description', user=user)

    def test_post_title(self):
        title = Post.objects.get(title='title')
        self.assertEqual(title.description, 'description')