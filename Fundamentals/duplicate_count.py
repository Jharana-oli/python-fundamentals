lst = [1, 2, 3, 2, 4, 5, 1, 6, 1]
duplicates = set()
for item in set(lst):
    if lst.count(item) > 1:
        duplicates.add(item)
print("Duplicate elements:", duplicates)
