from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.PostListCreate.as_view(), name='posts'),
    path('posts/<int:pk>/', views.PostDetail.as_view(), name='post-detail'),
    path('posts/<int:post_id>/comments/', views.PostComments.as_view(), name='post-comments'),
    path('comments/', views.CommentListCreate.as_view(), name='comments'),
    path('comments/<int:pk>/', views.CommentDetail.as_view(), name='comment-detail'),
    path('likes/', views.LikeListCreate.as_view(), name='likes'),
    path('likes/<int:pk>/', views.LikeDetail.as_view(), name='like-detail'),
    path('notifications/', views.NotificationList.as_view(), name='notifications'),
    path('follows/', views.FollowList.as_view(), name='follows'),
    path('follows/<int:pk>/', views.FollowDestroy.as_view(), name='follow-destroy'),
    path('cache/', views.CacheData.as_view(), name='cache-data'),
    path('get-cache/', views.GetCache.as_view(), name='get-cache'),
    path('cache-view/', views.cache_view, name='cache-view'),
    path('rate-limit-view/', views.rate_limit_view, name='rate-limit'),
    path('throttle/', views.ThrottleView.as_view(), name='throttle'),
    path('celery-task/', views.celery_task, name='celery-task'),
]