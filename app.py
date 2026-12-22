import redis
import time

def get_redis_connection():
    return redis.Redis(host='redis', port=6379, decode_responses=True)

def increment_visits(r):
    return r.incr('visits')

def main():
    r = get_redis_connection()

    for attempt in range(10):
        try:
            count = increment_visits(r)
            print(f"This page has been visited {count} times.")
            return
        except redis.exceptions.ConnectionError:
            print(f"Waiting for Redis... (attempt {attempt + 1})")
            time.sleep(2)

    print("Could not connect to Redis after multiple attempts.")

if __name__ == "__main__":
    main()
