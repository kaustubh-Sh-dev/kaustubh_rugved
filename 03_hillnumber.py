def is_hill(num):
    s = str(num)
    n = len(s)
    if (n <= 1):
        return True
    
    i = 0
    while (i < n-1 and int(s[i]) < int(s[i+1])):
        i += 1
    
    while (i < n-1 and int(s[i]) > int(s[i+1])):
        i += 1
    
    return i == n-1

print(is_hill(12321))
