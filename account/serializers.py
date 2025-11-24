from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile

class UserSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(source='profile.image', required=False)
    password = serializers.CharField(write_only=True, allow_blank=True)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'image']
    
    def update(self, instance, validated_data):
        profile_data = validated_data.pop('profile', {})

        instance.username = validated_data.get('username', instance.username)
        instance.email = validated_data.get('email', instance.email)
        
        password = validated_data.get('password')
        if password:
            instance.set_password(password)
        instance.save()

        profile = instance.profile
        if 'image' in profile_data:
            profile.image = profile_data['image']
        profile.save()
        
        return instance
    
    def create(self, validated_data):
        profile_data = validated_data.pop('profile', {})
        password = validated_data.pop('password')

        new_user = User.objects.create_user(password=password, **validated_data)
        profile = new_user.profile
        if 'image' in profile_data:
            profile.image = validated_data.get('image')
        profile.save()
        return new_user