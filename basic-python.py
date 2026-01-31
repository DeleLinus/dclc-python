# 1 Calculate the multiplication and sum of two numbers
def multiply_and_sum(a, b):
    multiplication = a * b
    if multiplication <= 1000:
        return multiplication
    else:
        return a + b
#################################################################################################    
# Example usage
result1 = multiply_and_sum(20, 30)
print("Result 1:", result1)  # Output: Result 1: 600
result2 = multiply_and_sum(40, 30)
print("Result 2:", result2)  # Output: Result 2: 70

# 2 Print the Sum of a Current Number and a Previous number
def sum_with_previous(number):
    print(f"Printing current and previous number sum in a range({number})")
    for i in range(number):
        if i == 0:
            print(f"Current Number {i} Previous Number:  {i}  Sum:  {i}")
        else:
            print(f"Current Number {i} Previous Number  {i-1}  Sum:  {i + (i - 1)}")

sum_with_previous(10)


#################################################################################################
# 3 Print characters present at an even index number
def print_even_index_chars(s):
    for i in range(0, len(s), 2):
        print(s[i])

print_even_index_chars("PYnative")


#################################################################################################
# Exercise 4: Remove first n characters from a string
def remove_first_n_chars(word, n):
    if n > len(word):
        return "Error: n is greater than the string length."
    return word[n:]

# Example usage
print(remove_first_n_chars("pynative", 2))

#################################################################################################
# Exercise 5: Check if the first and last numbers of a list are the same
def check_first_last_same(num_list):
    if len(num_list) < 1:
        return False
    return num_list[0] == num_list[-1]

# Example usage
print(check_first_last_same([10, 20, 30, 40, 10]))  # Output: True

#################################################################################################
# Exercise 6: Display numbers divisible by 5
def check_numbers_divisible_by_5(num_list):
    print(f"Given list is  {num_list}")
    print("Divisible by 5:")
    for num in num_list:
        if num % 5 == 0:
            print(num)
        
check_numbers_divisible_by_5([10, 20, 33, 46, 55])

#################################################################################################
# Exercise 7: Find the number of occurrences of a substring in a string
def emma_count(sentence):
    substr_to_count = 'Emma'
    count = sentence.count(substr_to_count)
    print(f"Emma appeared {count} times")

# Example usage
str_x = "Emma is good developer. Emma is a writer"
emma_count(str_x)

#################################################################################################
# Exercise 8: Print the following pattern
def print_pattern():
    for i in range(1, 6):
        for j in range(i):
            print(i, end=' ')
        print()

# Example usage
print_pattern()

#################################################################################################
# Exercise 9: Check Palindrome Number
def is_palindrome_number(num):
    print(f"original number {num}")
    original_num = str(num)
    reversed_num = original_num[::-1]
    if original_num == reversed_num:
        print("Yes. given number is palindrome number")
    else:
        print("No. given number is not palindrome number")

# Example usage
is_palindrome_number(121)
is_palindrome_number(125)

#################################################################################################
# Exercise 10: Merge two lists using the following condition
# Given two lists of numbers, write Python code to create a new list containing odd numbers 
# from the first list and even numbers from the second list.
def list_merger(list1, list2):
     merged_list = []
     for i in list1:
         if i % 2 != 0:
             merged_list.append(i)
     for j in list2:
         if j % 2 == 0:
             merged_list.append(j)
     print(f"result list: {merged_list}")

# Example usage
list1 = [10, 20, 25, 30, 35]
list2 = [40, 45, 60, 75, 90]
list_merger(list1, list2)

#################################################################################################
# Exercise 11: Get each digit from a number in the reverse order.
# For example, If the given integer number is 7536, the output shall be “6 3 5 7“, with a space separating the digits.
def reverse_digits(num):
    print(f"Number: {num}")
    reversed_num_str = str(num)[::-1]
    reversed_digits = ' '.join(reversed_num_str)
    return f"{reversed_digits}"

# Example usage
print(reverse_digits(7536))


#################################################################################################
"""Exercise 12: Calculate income tax
Calculate income tax for the given income by adhering to the rules below

Taxable Income	Rate (in %)
First $10,000	0
Next $10,000	10
The remaining	20
Expected Output:

For example, suppose the income is 45000, and the income tax payable is

10000*0% + 10000*10%  + 25000*20% = $6000"""


def calculate_income_tax(income):
    tax_payable = 0
    taxable_amount = income

    if taxable_amount < 20000:
        print("Amount is less than 20000. No tax applicable.")
        return
    output_txt = ""
    if taxable_amount > 10000:
        taxable_amount -= 10000
        output_txt += "10000*0%"
    if taxable_amount >= 10000:
        tax_payable += 10000 * 0.10
        output_txt += " + 10000*10%"
        taxable_amount -= 10000
    if taxable_amount > 0:
        tax_payable += taxable_amount * 0.20
        output_txt += f" + {taxable_amount}*20%"

    print(f"{output_txt} = ${tax_payable}")

# Example usage
calculate_income_tax(19000)



# #################################################################################################
# Exercise 13: Print multiplication table from 1 to 10
for i in range(1, 11):
    print(f"{i}  ", end= "")
    for j in range(1, 11):
        print(f"{i*j} ", end= "")
    print()



# #################################################################################################
# Exercise 14: Print a downward half-pyramid pattern of stars
for i in range(5, 0, -1):
    print('* ' * i)


#################################################################################################
def exponent(base, exp):
    res = base ** exp
    return f"{base} raises to the power of {exp}: {res} i.e. ({' *'.join([str(base)]*exp)}) = {res})"

# Example usage
print(exponent(base=2, exp=5))
print(exponent(base=5, exp=4))