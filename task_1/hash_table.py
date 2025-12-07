class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]  # список кошиків

    def hash_function(self, key):
        return hash(key) % self.size

    # INSERT -----------------------------------------
    def insert(self, key, value):
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]

        for pair in bucket:
            if pair[0] == key:
                pair[1] = value  # перезапис значення
                return True

        bucket.append([key, value])
        return True

    # GET --------------------------------------------
    def get(self, key):
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]

        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None

    # DELETE -----------------------------------------
    def delete(self, key):
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]

        for i, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[i]
                return True
        return False  # якщо ключ не знайдений


# Можна використати для швидкого ручного тесту
if __name__ == "__main__":
    H = HashTable(5)
    H.insert("apple", 10)
    H.insert("orange", 20)
    H.insert("banana", 30)

    print("apple =", H.get("apple"))
    print("delete orange:", H.delete("orange"))
    print("orange =", H.get("orange"))
    print("delete pear:", H.delete("pear"))