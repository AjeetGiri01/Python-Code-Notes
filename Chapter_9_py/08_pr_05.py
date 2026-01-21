words = ["donkey", "kaddu", "mote"]

with open(r"C:\Users\user\Desktop\Chapter 9 py\sample.txt") as f:
    content = f.read()

for word in words:
    content = content.replace(word, "$%$#*%")

with open(r'C:\Users\user\Desktop\Chapter 9 py\sample.txt', 'w') as f:
    f.write(content)