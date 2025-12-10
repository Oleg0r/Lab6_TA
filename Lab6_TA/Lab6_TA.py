def f(n):
    l = []
    for i in range(1, n + 1):
        s = i * i
        if s > 100:
            break
        l.append(s)
    return l

print(f(15))
print(f(8))
print(f(20))
print(f(2))