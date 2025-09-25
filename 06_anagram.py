def anagram(s1, s2):
    if len(s1) != len(s2):
        return False
    
    s1.lower()
    s2.lower()

    if (sorted(s1) == sorted(s2)):
        return True
    else:
        return False

s1 = input("Enter String 1: ")
s2 = input("Enter String 2: ")
print(anagram(s1, s2))