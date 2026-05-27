def set_operations(s1, s2):
    print("Union:", s1 | s2)
    print("Intersection:", s1 & s2)
    print("Difference (s1 - s2):", s1 - s2)
    print("Difference (s2 - s1):", s2 - s1)
    print("Symmetric Difference:", s1 ^ s2)


s1 = set(map(int, input("Enter the first set (space-separated integers): ").split()))
s2 = set(map(int, input("Enter the second set (space-separated integers): ").split()))
set_operations(s1, s2)
