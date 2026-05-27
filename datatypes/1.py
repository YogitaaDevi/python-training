a = str(input("Enter a String: "))
b = {}
for i in a:
    b[i] = a.count(i)
sorted = dict(sorted(b.items(), key=lambda item: item[1], reverse=True))
print(sorted)