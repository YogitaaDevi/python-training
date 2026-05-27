def string_from_chars(s):
    if len (s) > 2:
        return s[:2] + s[-2:]
    else:
        return 

s = str(input("Enter a String: "))
print(string_from_chars(s))         



