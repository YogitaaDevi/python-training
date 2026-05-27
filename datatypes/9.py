l = list(map(str, input("Enter a list of string: ").split()))
final_list = [i for i in l if (l.count(i) > 1)]
print(set(final_list))