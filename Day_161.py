# ========================= Question =========================
#
# You are required to build a TTLCache class that works as
# an in-memory cache with time-based expiration.
#
# Each cached item contains:
#   - A unique key
#   - A value associated with that key
#   - An expiry timestamp based on its TTL (time-to-live)
#
# Your task is to implement a TTLCache class with the
# following methods:
#
# 1. set(key, value, ttl: float)
#    - Store the given key and value in the cache.
#    - The key should expire after ttl seconds.
#    - If the key already exists, update its value and expiry.
#
# 2. get(key)
#    - Return the stored value if the key exists and has
#      not expired.
#    - If the key has expired, delete it and return None.
#    - If the key does not exist, return None.
#
# 3. delete(key)
#    - Remove the given key from the cache immediately.
#    - Do nothing if the key does not exist.
#
# 4. cleanup()
#    - Remove all keys that have expired.
#    - Update the expired_keys_cleaned counter for every
#      expired key removed.
#
# 5. stats()
#    - Return a dictionary containing:
#        "total_keys": int
#        "expired_keys_cleaned": int
#        "hit_rate": float
#
# Additional Requirements:
#   - Track the number of successful cache requests (hits).
#   - Track the number of unsuccessful cache requests (misses).
#   - A cache hit occurs when get() returns a valid value.
#   - A cache miss occurs when a key does not exist or
#     has already expired.
#   - Calculate hit_rate as:
#       hits / (hits + misses)
#   - If there are no cache requests, hit_rate should be 0.0.
#   - total_keys should represent the number of currently
#     valid keys in the cache.
#
# Example:
#
# Input:
# cache = TTLCache()
# cache.set("member:1", {"name": "Avinash"}, ttl=2.0)
# print(cache.get("member:1"))
#
# time.sleep(2.5)
#
# print(cache.get("member:1"))
# print(cache.stats())
#
# Output:
# {"name": "Avinash"}
# None
# {
#     "total_keys": 0,
#     "expired_keys_cleaned": 1,
#     "hit_rate": 0.5
# }
#
# Explanation:
# A cache entry is stored with an expiry time of 2 seconds.
# The first get() request happens before expiration, so
# the stored value is returned and counted as a cache hit.
#
# After 2.5 seconds, the entry has expired.
# The second get() request removes the expired entry,
# returns None, and is counted as a cache miss.
#
# The final statistics show:
#   - total_keys = 0 because no valid keys remain.
#   - expired_keys_cleaned = 1 because one expired key
#     was removed.
#   - hit_rate = 1 / (1 + 1) = 0.5
#
# ============================================================
import time

class TTLCache:
    def __init__(self):
        self.cache = {}
        self.cache_hits = 0
        self.cache_misses = 0
        self.cache_expired_keys_cleaned = 0 

    
    def set(self, key, value, ttl: float):
        expiry_time = time.monotonic() + ttl
        self.cache[key] = (value, expiry_time)


    def get(self, key):
        if key in self.cache:
            value, expiry_time = self.cache[key]
            if time.monotonic() < expiry_time:
                self.cache_hits += 1
                return value
            else:
                del self.cache[key]
                self.cache_misses += 1
                self.cache_expired_keys_cleaned += 1
                return None
        else:
            self.cache_misses += 1
            return None

    
    def delete(self, key):
        self.cache.pop(key, None)
    
    
    def cleanup(self):
        all_items = list(self.cache.items())

        for key, (value, expiry_time) in all_items:
            if time.monotonic() >= expiry_time:
                del self.cache[key]
                self.cache_expired_keys_cleaned += 1

    
    def stats(self):
        self.cleanup()

        total_keys = len(self.cache)

        if self.cache_hits + self.cache_misses > 0:
            hit_rate = self.cache_hits / (self.cache_hits + self.cache_misses)
        else:
            hit_rate = 0.0

        return {
            "total_keys": total_keys,
            "expired_keys_cleaned": self.cache_expired_keys_cleaned,
            "hit_rate": hit_rate
        }


# ========================= Example =========================
cache = TTLCache()

# 1. Store three items with different expiry times
cache.set("user:1", {"name": "Avinash"}, ttl=5.0)
cache.set("user:2", {"name": "Rahul"}, ttl=10.0)
cache.set("user:3", {"name": "Amit"}, ttl=2.0)

# 2. Get existing keys (cache hits)
print(cache.get("user:1"))
print(cache.get("user:2"))

# 3. Get a missing key (cache miss)
print(cache.get("user:4"))

# 4. Wait for user:3 to expire
time.sleep(2.5)

# 5. Try accessing expired key
print(cache.get("user:3"))

# 6. Delete a key manually
cache.delete("user:2")

# 7. Clean up all remaining expired keys
cache.cleanup()

# 8. Display cache statistics
print(cache.stats())
