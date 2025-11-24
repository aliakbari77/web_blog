from rest_framework.throttling import BaseThrottle, AnonRateThrottle

from blog.utils import increase_request_count

class RedisRateThrottle(BaseThrottle):
    def __init__(self, limit=10, window=10):
        self.limit = limit
        self.window = window
        self.ttl = None

    def get_cache_key(self, request):
        user_id = getattr(request.user, 'id', None) or request.META.get('REMOTE_ADDR')
        user_key = f'rate:{user_id}'
        return user_key
    
    def wait(self):
        return self.ttl
    
    def allow_request(self, request, view):
        user_key = self.get_cache_key(request)
        allowed, ttl = increase_request_count(user_key)
        
        if not allowed:
            self.ttl = ttl
            self.wait()
        return allowed
        