def double_each_no(t):
    print(tuple(i*2 for i in t))

t = tuple(map(int, input("Enter a list of numbers: ").split()))
double_each_no(t)
