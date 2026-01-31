# Source: https://pynative.com/python-dictionary-exercise-with-solutions/

###########################################################################
# Exercise 1: Perform basic dictionary operations
my_dict = {'name': 'Alice', 'age': 35, 'city': 'New York'}
print("Original Dictionary:", my_dict)
my_dict['profession'] = 'Doctor' # Add a new key-value pair
print("Updated Dictionary after adding 'profession':", my_dict)
my_dict['age'] = 40 # Update the value of an existing key
print("Updated Dictionary after changing 'age':", my_dict)
print("City: ", my_dict['city'])# access a value by key

##########################################################################
# Exercise 2: Perform dictionary operations
my_dict = {'name': 'Alice', 'age': 35, 'city': 'New York', 'profession': 'Doctor'}

print(f"Original dictionary: {my_dict}")

# Remove the 'model' key-value pair using del
del my_dict['profession']
print(f"Updated dictionary after removing 'profession': {my_dict}")

print("Printing all key-value pairs:")
for key, value in my_dict.items():
  print(f"{key}: {value}")
  
key1 = 'age'
print(f"Does '{key1}' exist? {key1 in my_dict}")



##########################################################################
# Exercise 3: Dictionary from Lists
keys = ['Ten', 'Twenty', 'Thirty']
values = [10, 20, 30]
my_dict = dict(zip(keys, values))
print(my_dict)


###########################################################################
# Exercise 4: Clear Dictionary

my_dict = {'name': 'Alice', 'age': 35, 'city': 'New York'}
print(f"dictionary: {my_dict}")

my_dict.clear()
print(f"dictionary after removing all items: {my_dict}")


###########################################################################
# Exercise 5: Merge two Python dictionaries into one
dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30}
dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}
dict1.update(dict2)
print(f"Merged dictionary: {dict1}")

###########################################################################
# Exercise 6: Count Character Frequencies
def count_char_frequencies(input_string):
  frequency_dict = {}
  for char in input_string:
    # Use get() method: if char is in dict, get its value; otherwise, default to 0
    frequency_dict[char] = frequency_dict.get(char, 0) + 1
  return frequency_dict

string1 = 'Jessa'
print(f"Frequencies for '{string1}': {count_char_frequencies(string1)}")



###########################################################################
# Exercise 7: Access Nested Dictionary
nested_person_dict = {'person': {'name': 'Alice', 'age': 30}}
print(f"Nested dictionary: {nested_person_dict}")
# Access and print Alice's age
alices_age = nested_person_dict['person']['age']

print(f"Alice's age is: {alices_age}")


###########################################################################
# Exercise 8: Print the value of key ‘history’ from nested dict
sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(sampleDict['class']['student']['marks']['history'])

###########################################################################
# Exercise 9: Modify Nested Dictionary
# In the below dictionary, change name to ‘Jessa’.
nested_student_dict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}

nested_student_dict['class']['student']['name'] = 'Jessa'
print(nested_student_dict)

###########################################################################
# Exercise 10: Initialize dictionary with default values
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}
employee_dict = dict.fromkeys(employees, defaults)
print(employee_dict)


# Source: https://pynative.com/python-dictionary-exercise-with-solutions/
###########################################################################
# Exercise 1: Perform Basic Tuple Operations
my_tuple = (1, 2, 3, 4, 5)# Create a Tuple
print(f"My tuple: {my_tuple}") 

third_element = my_tuple[2] # Access Elements
print(f"The third element of my_tuple: {third_element}")

tuple_length = len(my_tuple) # Tuple Length
print(f"The length of my_tuple: {tuple_length}")

###########################################################################
# Exercise 2: Tuple Repetition
original_tuple = ('a', 'b')
repeated_tuple = original_tuple * 3
print(f"Original tuple: {original_tuple}")
print(f"Repeated tuple: {repeated_tuple}")
###########################################################################
# Exercise 3: Slicing Tuples
# Slice below tuple to get elements from the 4th to the 7th position.
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
sliced_tuple = numbers[3:7]
print(sliced_tuple)
###########################################################################
# Exercise 4: Reverse the tuple
tuple1 = (10, 20, 30, 40, 50)
reversed_tuple = tuple1[::-1]
print(f"Reversed tuple: {reversed_tuple}")
###########################################################################
# Exercise 5: Access Nested Tuples
# Write a code to access and print value 20 from given nested tuple.
tuple1 = ("Orange", [10, 20, 30], (5, 15, 25))
print(tuple1[1][1])
###########################################################################
# Exercise 6: Create a tuple with single item 50
single_item_tuple = (50,)
print(f"Single item tuple: {single_item_tuple}")
###########################################################################
# Exercise 7: Unpack the tuple into 4 variables
# Write a code to unpack the following tuple into four variables and display each variable.
tuple1 = (10, 20, 30, 40)
a, b, c, d = tuple1
print(a)
print(b)
print(c)
print(d)

###########################################################################
# Exercise 8: Swap two tuples in Python
tuple1 = (11, 22)
tuple2 = (99, 88)
tuple1, tuple2 = tuple2, tuple1
print(f"Original tuple1: {tuple1}")
print(f"Original tuple2: {tuple2}")
###########################################################################
# Exercise 9: Copy Specific Elements From Tuple
# Write a program to copy elements 44 and 55 from the following tuple into a new tuple.
tuple1 = (11, 22, 33, 44, 55, 66)
new_tuple = (tuple1[3:5])
print(f"New tuple: {new_tuple}")
###########################################################################
# Exercise 10: List to Tuple
# Convert a list my_list = [10, 20, 30] into a tuple.
my_list = [10, 20, 30]
my_tuple = tuple(my_list)  
print(f"Converted tuple: {my_tuple}")