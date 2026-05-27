l1 = list(map(str, input("Enter a list of string: ").split()))
l2 = list(map(str, input("Enter another list of string: ").split()))
print(set(l1) & set(l2))