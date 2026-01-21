myDict = {
    "Fast": "In a Quick Manner",
    "Ajeet": "A coder",
    "Marks": [1, 2, 3],
    1: 2
}

# Dictionary Methods
print(list(myDict.keys())) # prints the keys of the dictionary
print(list(myDict.values())) # prints the values of the dictionary 
print(list(myDict.items())) # prints the (key, value) for all contents of the dictionary
print(myDict)
updateDict = {
    "Lovish": "Friend",
    "Divya": "Friend",
    "Ajeet": "A Cricketer"

}
myDict.update(updateDict)
print(myDict)

print(myDict.get("Ajeet"))
