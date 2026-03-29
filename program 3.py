# Creating a tuple
tuple1 = (10, 20, 30, 40)
print("Original Tuple:", tuple1)

# Accessing tuple elements
print("First element:", tuple1[0])
print("Last element:", tuple1[-1])

# Nested Tuple
nested_tuple = (1, 2, (3, 4, 5), 6)
print("Nested Tuple:", nested_tuple)
print("Accessing element inside nested tuple:", nested_tuple[2][1])  # 4

# Repetition of tuple
repeated_tuple = tuple1 * 2
print("Repeated Tuple:", repeated_tuple)

# Concatenation of tuples
tuple2 = (50, 60)
concatenated_tuple = tuple1 + tuple2
print("Concatenated Tuple:", concatenated_tuple)