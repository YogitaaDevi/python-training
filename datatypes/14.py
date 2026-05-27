t = tuple(map(int, input("Enter a list of numbers: ").split()))
l = list(t)
first = l[0]
last = l[-1]
l[0] = last
l[-1] = first
t = tuple(l)
print(t)