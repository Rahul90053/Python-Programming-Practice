
"""A dictionary is like a collection of key-value pairs. Each value is associated with a
unique key. You can use the key to access the value. Dictionaries are very flexible and allow you to
change, add, or remove key-value pairs."""

# Creating a dictionary
my_dict = {
    "name": "Alice",    
    "age": 25,
    "city": "New York",
    "is_student": False
}
print("My Dictionary:", my_dict)
# Accessing items in a dictionary
print("Name:", my_dict["name"])  # Accessing the value associated with the key "name"
print("Age:", my_dict["age"])    # Accessing the value associated with the key "age"
# Modifying an item in a dictionary
my_dict["age"] = 26
print("Modified Dictionary:", my_dict)
# Adding a key-value pair to a dictionary
my_dict["country"] = "USA"
print("Dictionary after adding a key-value pair:", my_dict)
# Removing a key-value pair from a dictionary
del my_dict["is_student"]
print("Dictionary after removing a key-value pair:", my_dict)
# Example of printing the entire dictionary
print("Final Dictionary:", my_dict)
# Example of printing a specific value from the dictionary
print("City:", my_dict["city"])
# Example of printing the length of the dictionary
print("Length of the dictionary:", len(my_dict))
# Example of iterating through the dictionary and printing each key-value pair
print("Key-Value pairs in the dictionary:")
for key, value in my_dict.items():
    print(f"{key}: {value}")
# Example of printing the keys of the dictionary
print("Keys in the dictionary:", my_dict.keys())
# Example of printing the values of the dictionary
print("Values in the dictionary:", my_dict.values())
is_banana_in_dict = "banana" in my_dict
print("Is 'banana' a key in My Dictionary?:", is_banana_in_dict)
is_name_in_dict = "name" in my_dict
print("Is 'name' a key in My Dictionary?:", is_name_in_dict)
# Example of printing whether a key is not in the dictionary
is_age_not_in_dict = "age" not in my_dict
print("Is 'age' not a key in My Dictionary?:", is_age_not_in_dict)
# Note: Dictionaries are mutable, so you can change, add, or remove key-value pairs as needed.
"""A dictionary is like a collection of key-value pairs. Each value is associated with a
unique key. You can use the key to access the value. Dictionaries are very flexible and allow you to
change, add, or remove key-value pairs."""