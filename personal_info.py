# Personal Information Manager
# My first Python project - Week 1
# Name: Mulinti Ekambaram Goud

# Welcome message
print("=" * 40)
print("    PERSONAL INFORMATION MANAGER")
print("=" * 40)
print()

# Step 2: Store static information
name = "Mulinti Ekambaram Goud"
age = 21
city = "Kurnool"
hobby = "Gaming"

# Step 3: Get user input
print("Please tell me about yourself:")
print("-" * 30)

favorite_food = input("What's your favorite food? ")
while favorite_food.strip() == "":
    print("Please enter a valid food!")
    favorite_food = input("What's your favorite food? ")

favorite_color = input("What's your favorite color? ")
while favorite_color.strip() == "":
    print("Please enter a valid color!")
    favorite_color = input("What's your favorite color? ")

# Step 4: Display information
print()
print("=" * 40)
print("    PERSONAL INFORMATION")
print("=" * 40)
print(f"Name: {name.title()}")
print(f"Age: {age} ({age * 12} months old)")
print(f"City: {city.title()}")
print(f"Hobby: {hobby.title()}")
print()
print(f"Favorite Food: {favorite_food.title()}")
print(f"Favorite Color: {favorite_color.title()}")
print("=" * 40)
print("Thank you for using the program!")