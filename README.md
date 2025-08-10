# 📄 List Operations in Python

This simple Python script demonstrates basic operations on Python lists, including appending, inserting, extending, removing, sorting, and searching for elements.

## 🚀 Features Demonstrated

1. **Create an empty list**
2. **Append elements** to the list
3. **Insert a value** at a specific position
4. **Combine two lists**
5. **Remove the last element**
6. **Sort the list in ascending order**
7. **Find the index of a specific value**

---

## 🧾 Code Summary

```python
# Create an empty list
my_list = []

# Append values to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Replace the second item (index 1) with 15
my_list[1] = 15

# Output: [10, 15, 30, 40]
print(my_list)

# Create a second list
my_list2 = [50, 60, 70]

# Combine the two lists
combined = my_list + my_list2

# Output: [10, 15, 30, 40, 50, 60, 70]
print(combined)

# Remove the last item from the first list
my_list.pop()

# Output: [10, 15, 30]
print(my_list)

# Sort the list
my_list.sort()

# Output: [10, 15, 30]
print(my_list)

# Find the index of the value 30
position = my_list.index(30)

# Output: 2
print(position)
