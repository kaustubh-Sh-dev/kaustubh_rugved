def is_valid_card(card_num):
    digits = [int(d) for d in str(card_num)]
    n = len(digits)
    
    total = 0
    for i in range(n-2, -1, -2):
        doubled = digits[i] * 2
        if (doubled > 9):
            doubled = doubled // 10 + doubled % 10
        digits[i] = doubled
    
    total = sum(digits)
    return total % 10 == 0

print(is_valid_card(4532015112830366))
