import json

# Step 1: Create student records dictionary
students = {
    "S001": {"name": "Sara", "age": 20, "grade": "A"},
    "S002": {"name": "Ali", "age": 22, "grade": "B"},
    "S003": {"name": "Hassan", "age": 21, "grade": "A+"}
}

# Step 2: Save to JSON file
with open("students.json", "w") as f:
    json.dump(students, f)

print("Student records saved to students.json")

# Step 3: Read back from JSON file
with open("students.json", "r") as f:
    loaded_students = json.load(f)

# Step 4: Print reloaded data
print("\nReloaded Student Records:")
for sid, info in loaded_students.items():
    print(f"{sid}: Name={info['name']}, Age={info['age']}, Grade={info['grade']}")