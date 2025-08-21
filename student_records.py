import json

students = {
    "S001": {"name": "Hussnain", "age": 18, "grade": "A"},
    "S002": {"name": "Ali", "age": 23, "grade": "B"},
    "S003": {"name": "Hassan", "age": 21, "grade": "A+"}
}

with open("students.json", "w") as f:
    json.dump(students, f)

print("Student records saved to students.json")

# Step 3: Read back from JSON file
with open("students.json", "r") as f:
    loaded_students = json.load(f)

print("\nReloaded Student Records:")
for sid, info in loaded_students.items():
    print(f"{sid}: Name={info['name']}, Age={info['age']}, Grade={info['grade']}")