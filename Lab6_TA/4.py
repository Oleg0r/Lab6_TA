def chisla(n):
    i = 0
    while i < n:
        yield i
        i = i + 1

for x in chisla(5):
    print(x)

print("---")

def parni(n):
    i = 0
    while i <= n:
        if i % 2 == 0:
            yield i
        i = i + 1

for x in parni(10):
    print(x)

print("---")

def kvadrat(n):
    i = 1
    while i <= n:
        yield i * i
        i = i + 1

for x in kvadrat(5):
    print(x)