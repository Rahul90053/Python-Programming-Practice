
"""A tuple is similar to a list but with one important difference: it is immutable. This
means that once you create a tuple, you cannot change, add, or remove elements"""

# Creating a tuple
my_tuple = (1, 2, 3, "apple", "banana", True)
print("My Tuple:", my_tuple)
# Accessing items in a tuple
print("First item:", my_tuple[0])  # Accessing the first item
print("Fourth item:", my_tuple[3])  # Accessing the fourth item
# Example of printing the entire tuple
print("Final Tuple:", my_tuple)
# Example of printing a specific item from the tuple
print("Item at index 2:", my_tuple[2])
# Example of printing the length of the tuple
print("Length of the tuple:", len(my_tuple))
# Example of iterating through the tuple and printing each item
print("Items in the tuple:")
for item in my_tuple:
    print(item)
# Example of printing a slice of the tuple
print("Slice of the tuple (index 1 to 4):", my_tuple[1:5])
# Example of printing the reversed tuple
print("Reversed Tuple:", my_tuple[::-1])
# Example of printing whether an item is in the tuple
is_banana_in_tuple = "banana" in my_tuple
print("Is 'banana' in My Tuple?:", is_banana_in_tuple)
# Example of printing whether an item is not in the tuple
is_grape_not_in_tuple = "grape" not in my_tuple
print("Is 'grape' not in My Tuple?:", is_grape_not_in_tuple)

# Note: Since tuples are immutable, operations like adding, removing, or modifying items are not possible.
"""A tuple is similar to a list but with one important difference: it is immutable. This
means that once you create a tuple, you cannot """
