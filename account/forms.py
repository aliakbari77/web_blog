from django import forms
from django.contrib.auth.models import User
from .models import Profile

class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    image = forms.ImageField(required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'image']
    
    def save(self, user_instance=None, commit=True):
        if user_instance:
            user = user_instance
            user.email = self.cleaned_data['email']
            user.username = self.cleaned_data['username']
            if self.cleaned_data['password']:
                user.set_password(self.cleaned_data['password'])
        else:
            user = super().save(commit=False)
            if self.cleaned_data['password']:
                user.set_password(self.cleaned_data['password'])
        
        if commit:
            user.save()
            profile, created = Profile.objects.get_or_create(user=user)
            if self.cleaned_data.get('image'):
                profile.image = self.cleaned_data['image']
                profile.save()
        return user
