f = open('another.txt', 'w')
f.write("I am writing in this file named another.txt")
f.close()

c = open('another.txt', 'a')
c.write("What do you thik about it??")
c.close()
