list1 = [1, 2, 3]
list2 = [3, 4]
set1 = set(list1)
set2 = set(list2)
if set1 & set2:
    print("Lists share common elements")
else:
    print("Lists share no common elements")
