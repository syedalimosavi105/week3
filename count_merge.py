with open("merged.txt", "r") as f:
    content = f.read()

line_count = len(content.splitlines())
word_count = len(content.split())
char_count = len(content)

print(f"Lines: {line_count}")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")