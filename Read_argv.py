filename = input("Enter file name: ")

try:
    with open(filename, "r") as f:
        print("\nFile content:\n")
        print(f.read())
except FileNotFoundError:
    print("Error: File not found.")