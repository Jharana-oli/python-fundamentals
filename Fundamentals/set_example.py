text = input("Enter a string: ")
unique_chars = set()
for ch in text:
    unique_chars.add(ch)
print("Unique characters:", unique_chars)
print("Count of unique characters:", len(unique_chars))
