# Function to assign grade based on marks
def assign_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"

# Store data for 5 students using dictionaries
students = [
    {"name": "Alice", "marks": 92},
    {"name": "Bob", "marks": 78},
    {"name": "Charlie", "marks": 65},
    {"name": "Diana", "marks": 88},
    {"name": "Ethan", "marks": 55}
]

# Calculate topper
topper = max(students, key=lambda x: x["marks"])

# Calculate class average
total_marks = sum(student["marks"] for student in students)
class_average = total_marks / len(students)

# Print student details with grades
print("Student Data:\n")
for student in students:
    grade = assign_grade(student["marks"])
    print(f"Name: {student['name']}, Marks: {student['marks']}, Grade: {grade}")

# Print topper and class average
print("\n--- Results ---")
print(f"Topper: {topper['name']} with {topper['marks']} marks")
print(f"Class Average: {class_average:.2f}")
