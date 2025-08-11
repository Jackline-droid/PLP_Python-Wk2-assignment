# Create an empty list
my_list = []
print(my_list)

# Append elements 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

# Insert 15 at the second position (index 1)
my_list.insert(1, 15)
print(my_list)

# Extend with another list
my_list.extend([50, 60, 70])
print(my_list)

# Remove the last element
my_list.pop()
print(my_list)

# Sort in ascending order
my_list.sort()
print(my_list)

# Find and print index of 30
print(my_list.index(30))
