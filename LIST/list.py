
# List in Python

"""A list is like a collection of items. You can store multiple items in a list, and each
item can be accessed by its position (index). Lists are very flexible and allow you
to change, add, or remove items."""

# Creating a list
my_list = [1, 2, 3, "apple", "banana", True]
print("My List:", my_list)
# Accessing items in a list
print("First item:", my_list[0])  # Accessing the first item
print("Fourth item:", my_list[3])  # Accessing the fourth item
# Modifying an item in a list
my_list[1] = 20
print("Modified List:", my_list)
# Adding an item to a list
my_list.append("orange")
print("List after adding an item:", my_list)
# Removing an item from a list
my_list.remove("apple")
print("List after removing an item:", my_list)
# Example of printing the entire list
print("Final List:", my_list)
# Example of printing a specific item from the list
print("Item at index 2:", my_list[2])
# Example of printing the length of the list
print("Length of the list:", len(my_list))
# Example of iterating through the list and printing each item
print("Items in the list:")
for item in my_list:
    print(item)
# Example of printing a slice of the list
print("Slice of the list (index 1 to 4):", my_list[1:5])
# Example of printing the reversed list
print("Reversed List:", my_list[::-1])
# Example of printing the list after sorting (only works if all items are of the same type)
numeric_list = [5, 2, 9, 1]
numeric_list.sort()
print("Sorted Numeric List:", numeric_list)
# Example of printing the list after clearing all items
my_list.clear()
print("Cleared List:", my_list)
# Example of printing the list after copying it
copied_list = numeric_list.copy()
print("Copied List:", copied_list)
# Example of printing the index of a specific item
index_of_nine = numeric_list.index(9)
print("Index of 9 in Numeric List:", index_of_nine)
# Example of printing the count of a specific item
count_of_two = numeric_list.count(2)
print("Count of 2 in Numeric List:", count_of_two)
# Example of printing the concatenation of two lists
another_list = [10, 20, 30]
concatenated_list = numeric_list + another_list
print("Concatenated List:", concatenated_list)
# Example of printing the repetition of a list
repeated_list = another_list * 2
print("Repeated List:", repeated_list)
# Example of printing whether an item is in the list
is_twenty_in_list = 20 in another_list
print("Is 20 in Another List?:", is_twenty_in_list)
# Example of printing whether an item is not in the list
is_fifty_not_in_list = 50 not in another_list
print("Is 50 not in Another List?:", is_fifty_not_in_list)
# Example of printing the maximum and minimum values in a numeric list
print("Maximum in Numeric List:", max(numeric_list))
print("Minimum in Numeric List:", min(numeric_list))
# Example of printing the sum of all items in a numeric list

print("Sum of Numeric List:", sum(numeric_list))
# Example of printing the list after inserting an item at a specific position
numeric_list.insert(2, 15)
print("Numeric List after insertion:", numeric_list)
# Example of printing the list after popping an item from a specific position
popped_item = numeric_list.pop(3)
print("Popped Item:", popped_item)
print("Numeric List after popping an item:", numeric_list)
# Example of printing the list after extending it with another list
numeric_list.extend([25, 35])
print("Numeric List after extending:", numeric_list)
# Example of printing the list after reversing it
numeric_list.reverse()
print("Reversed Numeric List:", numeric_list)
# Example of printing the list after sorting it in descending order
numeric_list.sort(reverse=True)
print("Sorted Numeric List in Descending Order:", numeric_list) 
# Example of printing the type of the list
print("Type of my_list:", type(my_list))
# Example of printing the type of an item in the list
print("Type of first item in my_list:", type(my_list[0]))
# Example of printing the id of the list
print("ID of my_list:", id(my_list))
# Example of printing the id of an item in the list
print("ID of first item in my_list:", id(my_list[0]))
# Example of printing the list using f-string
print(f"My List using f-string: {my_list}")
# Example of printing the list using format() method
print("My List using format(): {}".format(my_list))
print("Sum of Numeric List:", sum(numeric_list))


