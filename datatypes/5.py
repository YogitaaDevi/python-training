def add_words_to_string(s):
    if len(s) >= 3:
        if s.endswith("ing"):
            return s + "ly"
        else:
            return s + "ing"
    else:
        return s


s = input("Enter a string: ")
print(add_words_to_string(s))