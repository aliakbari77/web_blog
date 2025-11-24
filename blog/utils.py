from django.core.cache import cache

def increase_request_count(user_key, limit=10, window=300):
    added = cache.add(user_key, 1, timeout=window)
    if added:
        return True, window
    
    count = cache.incr(user_key, 1)
    ttl = cache.ttl(user_key) or window

    if count > limit:
        return False, ttl
    
    return True, ttl