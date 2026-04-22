def pares(limit):
    a = 0
    while a< limit+1:
        yield a
        a = a+2

for num in pares(10):
    print(num)

# --------------------------------------------------

def impares(limit):
    a = 1
    while a< limit+1:
        yield a
        a = a+2

for num in impares(11):
    print(num)