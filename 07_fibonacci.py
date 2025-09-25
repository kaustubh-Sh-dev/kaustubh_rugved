def print_fib(n):
    if (n <= 0):
        print("Invalid input")
        return
    
    a, b = 0, 1
    print(a, end="")
    if (n > 1):
        print(f" {b}", end="")
    
    for i in range(2, n):
        c = a + b
        print(f" {c}", end="")
        a, b = b, c
    print()

n = int(input("Enter n: "))
print_fib(n)
