def print_digits(n):
    rev = 0
    temp = n
    while temp > 0:
        rev = rev * 10 + (temp % 10)
        temp = temp // 10
    while rev > 0:
        print(rev % 10)
        rev = rev // 10
print_digits(312)
