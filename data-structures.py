# https://pynative.com/python-data-structure-exercise-for-beginners/

####################################################################
# Exercise 1: List Creation using two lists
# Write a code to create a new list using odd-indexed elements from the 
# first list and even-indexed elements from the second
# Given two lists, l1 and l2, write a program to create a third list l3 by picking
#  an odd-index element from the list l1 and even index elements from the list l2.
l1 = [3, 6, 9, 12, 15, 18, 21]
l2 = [4, 8, 12, 16, 20, 24, 28]
l3 = []
print(f"Element at odd-index positions from list one {l1[1::2]}")
print(f"Element at even-index positions from list two {l2[0::2]}")
print("Printing Final third list")
l3.extend(l1[1::2])  # Add odd-indexed elements from l1
l3.extend(l2[0::2])  # Add even-indexed elements from l2
print(l3)



####################################################################
# Exercise 2: Remove and add item in a list
# Write a program to remove the item present at index 4 
# and add it to the 2nd position and at the end of the list.
list1 = [54, 44, 27, 79, 91, 41]
item = list1.pop(4)  # Remove item at index 4
print(f"List After removing element at index 4  {list1}")
list1.insert(2, item)  # Add it to the 2nd position
print(f"List after Adding element at index 2  {list1}")
list1.append(item)  # Add it to the end of the list
print(f"List after Adding element at last  {list1}")


####################################################################
# Exercise 3: Slice list into 3 equal chunks and reverse each chunk
sample_list = [11, 45, 8, 23, 14, 12, 78, 45, 89]
chunk_size = len(sample_list) // 3
chunks = [sample_list[i:i + chunk_size] for i in range(0, len(sample_list), chunk_size)]
reversed_chunks = [chunk[::-1] for chunk in chunks]
print(f"Chunk  1 {chunks[0]}")
print(f"After reversing it  {reversed_chunks[0]}")
print(f"Chunk  2 {chunks[1]}")
print(f"After reversing it  {reversed_chunks[1]}")
print(f"Chunk  3 {chunks[2]}")
print(f"After reversing it  {reversed_chunks[2]}")

####################################################################
# Exercise 4: Count the occurrence of each element from a list
sample_list = [11, 45, 8, 11, 23, 45, 23, 45, 89]
freq_count = {}
for k in sample_list:
    freq_count[k] = freq_count.get(k, 0) + 1

print(f"Printing count of each item {freq_count}")

####################################################################
# Exercise 5: Paired Elements from Two Lists as a Set
# Write a code to create a Python set such that it shows the element from both lists in a pair.
first_list = [2, 3, 4, 5, 6, 7, 8]
second_list = [4, 9, 16, 25, 36, 49, 64]
result_set = set(zip(first_list, second_list))
print(f"Result is {result_set}")


####################################################################
# Exercise 6: Set Intersection and Removal
# Write a code to find the intersection (common) 
# of two sets and remove those elements from the first set.
first_set = {23, 42, 65, 57, 78, 83, 29}
second_set = {57, 83, 29, 67, 73, 43, 48}
intersection_set = first_set & second_set
print(f"Intersection is: {intersection_set}")
first_set -= intersection_set  # Remove common elements from first set
print(f"First Set after removing common elements: {first_set}")

####################################################################
# Exercise 7: Subset or Superset of another set
# Write a code to checks if one set is a subset or superset of another set. 
# If found, delete all elements from that set.
first_set = {57, 83, 29}
second_set = {57, 83, 29, 67, 73, 43, 48}

print("First Set ", first_set)
print("Second Set ", second_set)

print("First set is subset of second set -", first_set.issubset(second_set))
print("Second set is subset of First set - ", second_set.issubset(first_set))

print("First set is Super set of second set - ", first_set.issuperset(second_set))
print("Second set is Super set of First set - ", second_set.issuperset(first_set))

if first_set.issubset(second_set):
    first_set.clear()

if second_set.issubset(first_set):
    second_set.clear()

print("First Set ", first_set)
print("Second Set ", second_set)

####################################################################
# Exercise 8: Filter List Against Dictionary Values
# Write a program to iterate a given list and check if a given element exists as a 
# key’s value in a dictionary. If not, delete it from the list
roll_number = [47, 64, 69, 37, 76, 83, 95, 97]
sample_dict = {'Jhon':47, 'Emma':69, 'Kelly':76, 'Jason':97}
remaining_list = [i for i in roll_number if i in sample_dict.values()]
print(f"After removing unwanted elements from list: {remaining_list}")

####################################################################
# Exercise 9: Extract Unique Dictionary Values to List
# Write a code to get all values from the dictionary and add them to a list but don’t add duplicates
speed = {'jan': 47, 'feb': 52, 'march': 47, 'April': 44, 'May': 52, 
         'June': 53, 'july': 54, 'Aug': 44, 'Sept': 54}

unique_vals = []
for i in speed.values():
    if i not in unique_vals:
        unique_vals.append(i)
print("unique list", unique_vals)

####################################################################
# Exercise 10: remove duplicates from a list
# Write a code to remove duplicates from a list and create a 
# tuple and find the minimum and maximum number
sample_list = [87, 45, 41, 65, 94, 41, 99, 94]
non_duplicated = list(set(sample_list))
print(f"unique items {non_duplicated}")
print(f"tuple {tuple(non_duplicated)}")
print(f"min {min(non_duplicated)}")
print(f"max {max(non_duplicated)}")