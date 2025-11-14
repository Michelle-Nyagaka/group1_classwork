# Question 1
def first_three(str):
    # Check if the string is shorter than 3 characters
    if len(str) < 3:
        return str
    else:
        # Return only the first three characters
        # Used slicing to get the first three characters
        return str[:3]

print(first_three('ipy'))    
print(first_three('python'))  


# Question 2
def caesar_encryption(text, shift):
    result = ""  # final encrypted text

    for char in text:
        if char.isalpha():  # only shift letters
            # choose the base depending on case
            #base is the starting point for uppercase or lowercase letters
            #supper checks if it is uppercase
            base = 'A' if char.isupper() else 'a'
            # shift the letter and wrap around alphabet
            #add to the end of the existing string +=
            #ord- To shift letters
            #%26 is makes sure the letters wrap around the alphabet
            result += chr((ord(char) - ord(base) + shift) % 26 + ord(base))
        else:
            # leave spaces, numbers, punctuation as is
            result += char

    return result


# Question 3
def remove_duplicates(str):
    result = ""          # Will tore the string without duplicates
    seen = set()         # Keeps track of characters we have already added

    for char in str:
        if char not in seen:
            result += char   # Add char if it's not already in 'seen'
            seen.add(char)   # Mark this char as seen

    return result


# Question 4
#Get input from the user
#\n is used to move the cursor to the next line after the prompt 
original_string = input("Enter the original string:\n")
char_to_remove = input("Enter the character to remove: ")

#  Use the replace() method to remove all occurrences
# string.replace(old, new) replaces all occurrences of 'old' with 'new'
# Here, we replace the character to remove with an empty string ""
modified_string = original_string.replace(char_to_remove, "")


# Question 5
def count_leap_years(year_range):
    # .split method splits the input string into two parts at the hyphen
     # Convert both parts to integers so we can do mathematical comparisons
    start_year, end_year = map(int, year_range.split('-'))
    # Initialize a counter for leap years
    leap_years = 0

    # Loop through every year in the given range 
    for year in range(start_year, end_year + 1):

        # Check if the current year is a leap year 
        # Year must be divisible by 4 - add a leap day
        # If the year is divisible by 100 - skip the leap day
        # it must also be divisible by 400 - add the leap day back
        # Otherwise, it is not a leap year
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            leap_years += 1  # Increment the counter if the year is a leap year

    # After checking all years, return the total number of leap years
    return leap_years


# Question 6
def add_space_before_every_capital_letter(word):
    # Create an empty string to store the final result
    result = ""

    # Loop through each letter in the word using its index
    # range(len(word)) gives us numbers from 0 up to the length of the word - 1
    for i in range(len(word)):          
        char = word[i]  # Get the character at position i

        # Check if the character is uppercase (capital letter)
        # and make sure it's not the very first letter (i != 0)
        #supper checks if it is uppercase
        if char.isupper() and i != 0:
            result += " "  # Add a space before the capital letter

        # Add the current character (capital or not) to the result string
        result += char

    # After finishing the loop, return the final modified string
    return result

