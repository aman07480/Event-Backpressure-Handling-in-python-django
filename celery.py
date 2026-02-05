import redis

r = redis.Redis()

def get_queue_size():
    return r.llen("celery")
