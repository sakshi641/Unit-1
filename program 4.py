# Creating a dictionary
student = {
    "name": "Rahul",
    "age": 18,
    "course": "BTech"
}

print("Original Dictionary:", student)

# Accessing dictionary elements
print("Name:", student["name"])
print("Age:", student.get("age"))

# Updating dictionary
student["age"] = 19          # Updating existing value
student["city"] = "Pune"     # Adding new key-value pair
print("After Updating:", student)

# Removing elements
student.pop("course")        # Removes specific key
print("After Removing 'course':", student)

# Merging dictionaries
dict2 = {
    "grade": "A",
    "year": 1
}

merged_dict = {**student, **dict2}
print("Merged Dictionary:", merged_dict)