def divide_string(string, n):
    length = len(string)
    if (length % n != 0):
        return "Error: String length not divisible by n"
    
    parts = []
    expected = string[:n]
    
    for i in range(0, length, n):
        part = string[i:i+n]
        if (part != expected):
            return "Error: Sequence not same"
        parts.append(part)
    
    return parts

result = divide_string("abcdabcdabcdabcd", 4)
for part in result:
    print(f'"{part}"')
