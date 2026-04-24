# Taking inputs from the user
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

# Categorizing age using conditionals
if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior"

# Printing personalized message
print(f"Hello {name}! You are {age} years old, which makes you a {category}.")
print(f"It's great that you enjoy {hobby}!")
