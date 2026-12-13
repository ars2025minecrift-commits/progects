def factorial(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

f5 = factorial(5)
f4 = factorial(4)
f8 = factorial(8)
f6 = factorial(6)
ans = (2*f5+3*f8)/(f6+f4)
print(ans)