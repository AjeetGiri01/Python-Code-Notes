def remove_strip(string, word):
    newStr = string.replace(word, "")
    return newStr.strip()

This = "    My name is Ajeet   "
n = remove_strip(This, "Ajeet")
print(n)

# print(This)
# print(This.strip())      # Strip function 
