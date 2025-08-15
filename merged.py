with open("file1.txt", "w") as f1:
    f1.write("This is the content of File 1.\n")

with open("file2.txt", "w") as f2:
    f2.write("This is the content of File 2.\n")

with open("file1.txt", "r") as f1, open("file2.txt", "r") as f2:
    content1 = f1.read()
    content2 = f2.read()

with open("merged.txt", "w") as merged:
    merged.write(content1 + "\n" + content2)

print("Files merged successfully into merged.txt")