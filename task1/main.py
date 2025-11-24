"""Hash table implementation with chaining collision resolution."""


class HashTable:
    """Hash table with chaining for collision resolution."""

    def __init__(self, size):
        """Initialize hash table with given size."""
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        """Compute hash index for a key."""
        return hash(key) % self.size

    def insert(self, key, value):
        """Insert or update key-value pair."""
        key_hash = self.hash_function(key)
        key_value = [key, value]

        if self.table[key_hash] is None:
            self.table[key_hash] = list([key_value])
            return True
        else:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    pair[1] = value
                    return True
            self.table[key_hash].append(key_value)
            return True

    def get(self, key):
        """Retrieve value by key, or None if not found."""
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    return pair[1]
        return None

    def delete(self, key):
        """Delete key-value pair; return True if found, False otherwise."""
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for i, pair in enumerate(self.table[key_hash]):
                if pair[0] == key:
                    del self.table[key_hash][i]
                    return True
        return False

# Тестуємо нашу хеш-таблицю:
H = HashTable(5)
H.insert("apple", 10)
H.insert("orange", 20)
H.insert("banana", 30)

print(H.get("apple"))   # Виведе: 10
print(H.get("orange"))  # Виведе: 20
print(H.get("banana"))  # Виведе: 30
print(H.delete("apple"))  # Виведе: True
print(H.get("apple"))  # Виведе: None
