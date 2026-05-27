l = list(map(str, input("Enter a list of string: ").split()))
print({i: len(i) for i in l})