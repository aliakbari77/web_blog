from django.contrib import admin
from .models import Post

# Register your models here.
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'user', 'create_at']


admin.site.register(Post, PostAdmin)
