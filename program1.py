# Creating a list
numbers = [10, 5, 20, 15, 30]
print("Original List:", numbers)

# Accessing list elements
print("First element:", numbers[0])
print("Last element:", numbers[-1])

# Adding elements
numbers.append(25)          # adds at the end
print("After appending 25:", numbers)

numbers.insert(2, 12)       # adds at index 2
print("After inserting 12 at index 2:", numbers)

# Removing elements
numbers.remove(15)          # removes element 15
print("After removing 15:", numbers)

popped_element = numbers.pop()   # removes last element
print("Popped element:", popped_element)
print("After pop:", numbers)

# Sorting the list
numbers.sort()
print("Sorted List:", numbers)

# Reversing the list
numbers.reverse()
print("Reversed List:", numbers)