with open(r"C:\Users\user\Desktop\Chapter 9 py\this.txt") as f:
    content = f.read()

with open("copy.txt", 'w') as f:
    f.write(content)