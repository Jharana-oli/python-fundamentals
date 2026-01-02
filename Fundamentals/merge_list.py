list1 = list(map(int, input("Enter elements of first list: ").split()))
list2 = list(map(int, input("Enter elements of second list: ").split()))
merged_list = []
for num in list1:
    merged_list.append(num)
for num in list2:
    merged_list.append(num)
merged_list.sort()
print("Merged and sorted list:", merged_list)
