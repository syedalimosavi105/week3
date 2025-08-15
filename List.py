import os

print("Python files and their sizes:\n")
for file in os.listdir():
    if file.endswith(".py") and os.path.isfile(file):
        size = os.path.getsize(file)
        print(f"{file} - {size} bytes")