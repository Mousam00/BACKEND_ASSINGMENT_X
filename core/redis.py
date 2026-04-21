import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True  # important (returns string instead of bytes)
)