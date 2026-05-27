a = list(map(int, input("Enter a list of numbers separated by space: ").split()))
def find_max_min(a):
    if len(a) == 0:
        return None
    max_num = a[0]
    min_num = a[0]
    for num in a:
        if num > max_num:
            max_num = num
        if num < min_num:
            min_num = num
    return min_num, max_num

print(find_max_min(a))