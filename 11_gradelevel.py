def coleman_liau(text):
    letters = sum(1 for c in text if c.isalpha())
    words = len(text.split())
    sentences = text.count('.') + text.count('!') + text.count('?')
    
    if (words == 0):
        return 0
    
    L = (letters / words) * 100
    S = (sentences / words) * 100
    index = 0.0588 * L - 0.296 * S - 15.8
    
    grade = round(index)
    print(f"Grade {grade}")

text = input("Text: ")
coleman_liau(text)
