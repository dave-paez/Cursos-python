def factorial(n):
    if n == 0:
        return 1
    else:
        return n*factorial(n-1)

factorial_5 = print(factorial(30))

# --------------------------------------------

def naturales(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return naturales(n-1) + 1
    
numbers = 5
print(naturales(numbers))