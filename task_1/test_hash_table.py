from hash_table import HashTable

H = HashTable(5)

print("\n--- Insert test ---")
H.insert("apple", 10)
H.insert("orange", 20)
H.insert("banana", 30)
print("apple:", H.get("apple"))
print("orange:", H.get("orange"))
print("banana:", H.get("banana"))

print("\n--- Delete test ---")
print("delete orange ->", H.delete("orange"))
print("get orange ->", H.get("orange"))   # має бути None
print("delete mango ->", H.delete("mango"))   # ключа нема → False

print("\n--- Rewrite value ---")
H.insert("apple", 99)
print("apple after rewrite:", H.get("apple"))