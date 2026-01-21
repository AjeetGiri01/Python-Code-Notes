# sum(n) = sum(n-1) + n

def func_rec(n):
    if n == 1 or n == 0:
        return 1
    return n + func_rec(n-1)

s = func_rec(int(input("Enter your num \n")))
print(s)