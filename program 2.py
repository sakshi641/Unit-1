# Creating sets
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

print("Set 1:", set1)
print("Set 2:", set2)

# Accessing set elements (using loop)
print("Elements in Set 1:")
for element in set1:
    print(element)

# Union of sets
union_set = set1.union(set2)
print("Union of Set1 and Set2:", union_set)

# Intersection of sets
intersection_set = set1.intersection(set2)
print("Intersection of Set1 and Set2:", intersection_set)

# Difference of sets
difference_set = set1.difference(set2)
print("Difference of Set1 and Set2 (Set1 - Set2):", difference_set)