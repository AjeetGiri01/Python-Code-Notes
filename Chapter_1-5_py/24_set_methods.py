# Creating an empty set 
a = set()
print(type(a))

# Adding values to an empty set
a.add(3)
a.add(5)
a.add(4)
a.add(4)
a.add((1, 2))
print(a)

print(len(a)) # Print the length of the set

a.remove(5) # Removes 5 from set b
print(a)

print(a.pop())

print(a.union({8,9}))
print(a.intersection({3,9}))