# inverse table....

num = int(input("Enter your number "))
for i in range(10, 0, -1):
    print(str(num) + "X" + str(i) + "=" + str(i*num))
    #print(f"{num}X{i}={i*num}")



# num = int(input("Enter your number "))
# i = 1 
# while i<=10:
#     print(str(num) + "X" + str(i) + "=" + str(i*num))
#     i = i + 1




# num = (1, 3, 4, 6, 34, 23, 35, 56, 57, 100)
# x = int(input("Enter your num  "))

# i = 0 
# while i < len(num):
#     if (num[i] == x):
#         print("Found", i)
#         break
#     else:
#         print("Finding...")
#     i += 1




# nums = (2, 3, 4, 45, 23, 46, 56, 67, 78, 100)
# x = int(input("Enter your number \n"))

# i = 0
# for item in nums:
#     if item == x:
#         print("Num found at index =>", i)
#     i += 1 