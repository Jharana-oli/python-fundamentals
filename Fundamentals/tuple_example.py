t = (1, 2, 3, 4, 5, 6, 7, 8)
even = []
odd = []
for num in t:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
even_tuple = tuple(even)
odd_tuple = tuple(odd)
print("Even tuple:", even_tuple)
print("Odd tuple:", odd_tuple)
