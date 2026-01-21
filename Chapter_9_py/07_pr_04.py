with open(r"C:\Users\user\Desktop\Chapter 9 py\sample.txt") as f:
    content = f.read()

content = content.replace("donkey", "$%$#*%")

with open(r'C:\Users\user\Desktop\Chapter 9 py\sample.txt', 'w') as f:
    f.write(content)