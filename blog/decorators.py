from django.http import HttpResponse
from django.core.cache import cache
from functools import wraps

from blog.utils import increase_request_count

def rate_limit_decorator(limit=10, window=300):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            user_id = getattr(request.user, 'id', None) or request.META.get('REMOTE_ADDR')
            user_key = f'rate:{user_id}'
            allowed, ttl = increase_request_count(user_key=user_key)

            if not allowed:
                return HttpResponse('Too many requests',
                                    status=429,
                                    headers={'Retry-After': ttl})
            
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator