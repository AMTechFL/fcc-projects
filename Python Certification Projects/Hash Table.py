class HashTable:
    def __init__(self):
        self.collection = {}
    def hash(self, string):
        return sum([ord(char) for char in string])
    def add(self, key, value):
        hash_value = self.hash(key)
        if hash_value not in self.collection:
            self.collection[hash_value] = {}
        self.collection[hash_value][key] = value
    def remove(self, key):
        hash_value = self.hash(key)
        if hash_value not in self.collection:
            return
        if key not in self.collection[hash_value]:
            return
        self.collection[hash_value].pop(key)
    def lookup(self, key):
        hash_value = self.hash(key)
        if hash_value not in self.collection:
            return None
        if key not in self.collection[hash_value]:
            return None
        return self.collection[hash_value][key]
