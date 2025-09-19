from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity
    
    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # 최근 사용으로 갱신
        return self.cache[key]
    
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)  # 오래된 것 삭제

lru = LRUCache(2)
lru.put(1, "A")
lru.put(2, "B")
print(lru.get(1))   # A
lru.put(3, "C")     # 2번 제거됨
print(lru.get(2))   # -1
