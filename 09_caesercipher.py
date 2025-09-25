def caesar_cipher(text, shift):
    result = ""
    for c in text:
        if (c.isalpha()):
            ascii_offset = ord('A') if c.isupper() else ord('a')
            shifted = (ord(c) - ascii_offset + shift) % 26
            result += chr(shifted + ascii_offset)
        else:
            result += c
    return result

print(caesar_cipher("Hello", 3))
