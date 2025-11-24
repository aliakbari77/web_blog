from rest_framework import serializers
from .models import Follow, Notification, Post, Comment, Like

class LikeDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = ['id', 'user', 'liked', 'post']
    
    def update(self, instance, validated_data):
        if instance.liked != validated_data.get('liked'):
            instance.liked = validated_data.get('liked')
        instance.save()
        return instance

class LikePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = ['user', 'liked']

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'user', 'post', 'text', 'create_at']

class CommentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['user', 'text']

class PostSerializer(serializers.ModelSerializer):
    comments = CommentDetailSerializer(many=True, read_only=True )
    likes = LikePostSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'user', 'comments', 'likes']
        read_only_fields = ['id', 'user']

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['message', 'user']

class FollowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields = ['id', 'follower', 'following']