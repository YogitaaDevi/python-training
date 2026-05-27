t1 = tuple(map(int, input("Enter the first list of numbers: ").split()))
t2 = tuple(map(int, input("Enter the second list of numbers: ").split()))
s1 = set(t1)
s2 = set(t2)
s3 = s1 | s2
t3 = tuple(s3)
print(t3)