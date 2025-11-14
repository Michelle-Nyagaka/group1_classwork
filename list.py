# 1️ Write a Python program to generate and print a list of the
# first and last 5 elements where the values are square numbers
# between 1 and 30 (both included).


# we use slicing [:5] to get the first 5, and [-5:] to get the last 5.

squares = [x**2 for x in range(1, 31)]
print("First 5:", squares[:5])
print("Last 5:", squares[-5:])




# 2️ Write a Python program to calculate the difference
# between the two lists.



# chane both lists into sets to remove duplicates and make comparison easier.
# Use minus to find elements that appear in the first set only

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
diff = list(set(list1) - set(list2))
print("Difference:", diff)




# 3️ Write a Python program to create a list by concatenating
# a given list with a range from 1 to n.
# Sample list: ['p', 'q']
# n = 5
# Sample Output : ['p1', 'q1', 'p2', 'q2', 'p3', 'q3', 'p4', 'q4', 'p5', 'q5']




# - Loop through numbers from 1 to n, and for each number,
#   combine it with each element from the list.

lst = ['p', 'q']
n = 5
result = [x + str(i) for i in range(1, n+1) for x in lst]
print(result)




# 4️ Write a Python program to convert a list to a list of dictionaries.
# Sample lists:
# ["Black", "Red", "Maroon", "Yellow"],
# ["#000000", "#FF0000", "#800000", "#FFFF00"]
# Expected Output:
# [{'color_name': 'Black', 'color_code': '#000000'}, ...]



# -  zip()  pairs each color name with its corresponding color code.


color_names = ["Black", "Red", "Maroon", "Yellow"]
color_codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]

result = [{'color_name': name, 'color_code': code} for name, code in zip(color_names, color_codes)]
print(result)




# 5️ Write a Python program to move all zero digits to the end
# of a given list of numbers.



# list comprehension separates non-zero elements and zeros.
#  Then combine them, placing zeros at the end.

nums = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
result = [x for x in nums if x != 0] + [0 for x in nums if x == 0]
print(result)




# 6️ Write a Python program to round the numbers in a given list,
# print the minimum and maximum numbers and multiply the numbers by 5.
# Print the unique numbers in ascending order separated by space.



# - Use round() to round each number.
# - Use min() and max() to find smallest and largest numbers.
# - Multiply each number by 5 using list comprehension.
# - Use set() to remove duplicates and sorted() to order them.

nums = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
rounded = [round(x) for x in nums]
print("Minimum value:", min(rounded))
print("Maximum value:", max(rounded))

result = sorted(set([x * 5 for x in rounded]))
print("Result:", *result)




# 7️ Write a Python program to count the number of lists in a given list of lists.


# - Use the len() function to count how many sub-lists are present
#   inside the main list.

lists1 = [[1, 3], [5, 7], [9, 11], [13, 15, 17]]
print("Number of lists in first list:", len(lists1))

lists2 = [[2, 4], [[6, 8], [4, 5, 8]], [10, 12, 14]]
print("Number of lists in second list:", len(lists2))