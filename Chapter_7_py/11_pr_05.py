# n = int(input("Enter your number \n"))
# sum = 0
# i = 1
# while i <= n:
#     sum = sum+i
#     i += 1

# print("Total sum =>", sum)




# factorial...
n = int(input("Enter your number \n"))
fact = 1 

for i in range(1, n+1):
    fact *= i

print("factorial =>", fact)