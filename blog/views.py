from django.core.cache import cache
from django.views.decorators.cache import cache_page
from django.http.response import HttpResponse
from django.shortcuts import render
from django.utils.decorators import method_decorator
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
    DestroyAPIView
)

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.pagination import PageNumberPagination
from django.contrib.auth.mixins import LoginRequiredMixin

from blog.mixins import CacheMixin
from blog.serializers import (
    CommentSerializer,
    FollowSerializer,
    LikeDetailSerializer,
    LikePostSerializer,
    NotificationSerializer,
    PostSerializer
)
from blog.tasks import log_signup
from blog.throttles import RedisRateThrottle
from .models import Follow, Like, Post, Comment, Notification
from .permissions import EditPostPermission
from .decorators import rate_limit_decorator

class StandardResultSetPagination(PageNumberPagination):
    page_size = 2
    page_size_query_param = 'page_size'
    max_page_size = 100


# @method_decorator(cache_page(60 * 5), name='dispatch')
class PostListCreate(CacheMixin, ListCreateAPIView):
    pagination_class = StandardResultSetPagination
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes= [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['title', 'user']
    search_fields = ['title']
    ordering_fields = ['title']

    def get_queryset(self):
        queryset = Post.objects.all()
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PostDetail(RetrieveUpdateDestroyAPIView):
    serializer_class = PostSerializer
    permission_classes = [EditPostPermission]

    def get_queryset(self):
        queryset = Post.objects.all()
        return queryset


class CommentListCreate(ListCreateAPIView):
    serializer_class = CommentSerializer
    queryset = Comment.objects.all()                    


class CommentDetail(RetrieveUpdateDestroyAPIView):
    serializer_class = CommentSerializer
    queryset = Comment.objects.all()


class PostComments(ListCreateAPIView):
    serializer_class = CommentSerializer
    
    def get_queryset(self):
        post_id = self.kwargs.get('post_id')
        post = Post.objects.get(id=post_id)
        if post_id:
            return Comment.objects.filter(post=post)
        return Comment.objects.all()


class LikeListCreate(ListCreateAPIView):
    queryset = Like.objects.all()
    serializer_class = LikeDetailSerializer


class LikeDetail(RetrieveUpdateDestroyAPIView):
    queryset = Like.objects.all()
    serializer_class = LikeDetailSerializer


class NotificationList(ListCreateAPIView):
    serializer_class = NotificationSerializer
    queryset = Notification.objects.all()


class FollowList(ListCreateAPIView):
    serializer_class = FollowSerializer
    queryset = Follow.objects.all()


class FollowDestroy(DestroyAPIView):
    serializer_class = FollowSerializer
    queryset = Follow.objects.all()


class CacheData(APIView):
    def get(self, request):
        cache.set('otp_ali', '1234', timeout=300)
        return Response({
            "message": "OTP is set."
        })

class GetCache(APIView):
    def get(self, request):
        value = cache.get('otp_ali')
        if value:
            return Response({
                "value": value
            })
        return Response({
            "message": "otp expired."
        })
        
# @cache_page(5 * 60)
def cache_view(request):
    return render(request, 'cache_page.html', {})


@rate_limit_decorator()
def rate_limit_view(request):
    return HttpResponse('ok')


class ThrottleView(APIView):
    throttle_classes = [RedisRateThrottle]
    
    def get(self, request):
        return Response({"message": "ok"})


def celery_task(request):
    log_signup.delay('a@b.com')
    return HttpResponse({"status": "task sent"})