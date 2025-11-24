import pytest
from django.contrib.auth.models import User
from blog.models import Post

@pytest.mark.django_db
def test_post():
    user = User.objects.create_user(username="username", password="123456")
    post = Post.objects.create(title="title", description="description", user=user)
    assert post.title == "title"