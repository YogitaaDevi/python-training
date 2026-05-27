sample_list = ['abc', 'xyz', 'aba', '1221']
count = 0
for i in sample_list:
    if len(i) >= 2 and i[0] == i[-1]:
            count += 1
print("Count:", count)