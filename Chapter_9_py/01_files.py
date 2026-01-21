# # use open function to read the content of a file! 
# f = open("sample.txt")
# data = f.read(10)   # first five charactors from the file..
# print(data)
# f.close()



# readline function
f = open("sample.txt")
# read first line 
data = f.readline()
print(data)

# read second line 
data = f.readline()
print(data)
f.close()
