# CSF101 - Programming Methodology
# Assignment 2: Personal Pattern Toolkit
# Student Name: Jigyel Rabten
# Student ID  : 02240312
 
# TASK 1 
# This function keeps asking the user for a number until
# they enter a valid one between 3 and 9.
def get_valid_number():
 
    while True:                          # Loop forever until we return
        try:
            # Ask user to type a number and convert it to integer
            number = int(input("Enter a number between 3 and 9: "))
 
            if 3 <= number <= 9:         # Check if number is in valid range
                return number            # Valid! Send it back and stop looping
 
            else:
                # Tell user the number is out of range
                print("Invalid input. Please enter a number between 3 and 9.")
 
        except ValueError:
            # This runs if user types letters instead of a number
            print("Invalid input. Please enter a whole number.")
 
 
# TASK 2 
# This function builds a personal code like: F-02240312-L
# First letter of keyword + Student ID + Last letter of keyword
def generate_personal_code(student_id, keyword):
 
    # Filter out only alphabet letters from keyword (ignore spaces/symbols)
    letters_only = [ch for ch in keyword if ch.isalpha()]
 
    first_letter = letters_only[0].upper()   # First letter, made uppercase
    last_letter  = letters_only[-1].upper()  # Last letter, made uppercase
 
    # Combine them into the personal code format
    personal_code = f"{first_letter}-{student_id}-{last_letter}"
 
    return personal_code   # Send the code back to whoever called this function
 
 
# TASK 3
# This function counts how many times each letter appears in the name.
# It uses a dictionary: { 'a': 3, 'k': 2, ... }
def count_character_frequency(name):
 
    frequency = {}   # Start with empty dictionary
 
    for ch in name:               # Go through every character in the name
 
        if ch == ' ':             # Skip spaces, we don't count them
            continue
 
        ch = ch.lower()           # Make it lowercase so A and a are the same
 
        if ch in frequency:
            frequency[ch] += 1    # Letter already seen, add 1 to its count
        else:
            frequency[ch] = 1     # First time seeing this letter, start at 1
 
    return frequency   # Return the completed dictionary
 
 
# TASK 4
# This function finds all unique vowels and consonants
# from the combined name + keyword text.
def find_unique_vowels_consonants(text):
 
    vowels_set     = set()    # Set automatically removes duplicates
    consonants_set = set()
    vowel_letters  = "aeiou"  # These are the vowels we check against
 
    for ch in text:               # Go through every character in the text
 
        if ch.isalpha():          # Only process letters, skip spaces/symbols
 
            ch = ch.lower()       # Lowercase so we don't get duplicates like A and a
 
            if ch in vowel_letters:
                vowels_set.add(ch)      # It's a vowel, add to vowels set
            else:
                consonants_set.add(ch)  # It's a consonant, add to consonants set
 
    # Sort both sets alphabetically for clean display
    unique_vowels     = sorted(list(vowels_set))
    unique_consonants = sorted(list(consonants_set))
 
    return unique_vowels, unique_consonants   # Return both lists
 
 
# TASK 5 
# This function checks if brackets are balanced using a STACK.
# A stack works like a pile — Last In First Out (LIFO).
# Example: ({[]}) → Balanced   |   ({[}) → Not balanced
def check_balanced_brackets(expression):
 
    stack   = []                              # Our stack (empty list to start)
    matching = {')': '(', ']': '[', '}': '{'}  # Each closing bracket maps to its opening pair
    opening  = set('([{')                     # Set of all opening brackets
    closing  = set(')]}')                     # Set of all closing brackets
 
    for ch in expression:         # Go through each character in the expression
 
        if ch in opening:
            stack.append(ch)      # Opening bracket → push it onto the stack
 
        elif ch in closing:
            if len(stack) == 0:   # No opening bracket to match with → not balanced
                return False
 
            top = stack.pop()     # Take the most recent opening bracket off the stack
 
            if top != matching[ch]:   # Check if it matches the current closing bracket
                return False          # Mismatch → not balanced
 
    # If stack is empty, all brackets were matched correctly
    return len(stack) == 0
 
 
# TASK 6 
# This function simulates a QUEUE using a list.
# A queue works like a line — First In First Out (FIFO).
# We create one task per character in the keyword, then process them in order.
def process_keyword_queue(keyword):
 
    queue = []   # Our queue (empty list to start)
 
    # ENQUEUE: Add a task for each character in the keyword
    for ch in keyword:
        queue.append(f"Analyse {ch}")   # Add to the back of the queue
 
    print("Queue Processing:")
 
    # DEQUEUE: Remove and process tasks from the front (FIFO order)
    while len(queue) > 0:
        task = queue.pop(0)             # pop(0) removes from the FRONT of the list
        print(f"  Processing: {task}")
 
 
# TASK 7 
# This function prints a number triangle using nested loops.
# Outer loop controls the row, inner loop prints numbers in that row.
# Example for 3:
#   1
#   1 2
#   1 2 3
def print_number_pattern(number):
 
    print("Number Pattern:")
 
    for i in range(1, number + 1):      # Outer loop: row 1, 2, 3 ... up to number
 
        row = ""                         # Start with empty string for this row
 
        for j in range(1, i + 1):       # Inner loop: print numbers 1 to i
            row += str(j) + " "         # Add each number followed by a space
 
        print(" ", row.strip())         # Print the row (strip removes trailing space)
 
 
# TASK 8 
# This function calculates the sum of digits using RECURSION.
# Recursion means the function calls itself with a smaller problem each time.
# Example: "02240312" → 0+2+2+4+0+3+1+2 = 14
def recursive_digit_sum(student_id):
 
    # BASE CASE: if only one digit left, just return it as integer
    if len(student_id) == 1:
        return int(student_id)
 
    # RECURSIVE CASE: take the first digit + call itself with the rest
    # e.g. "02240312" → int("0") + recursive_digit_sum("2240312")
    return int(student_id[0]) + recursive_digit_sum(student_id[1:])
 
 
# TASK 9 
# This function collects and prints all the results together neatly.
def display_summary(student_id, name, keyword, number, expression):
    print("\n" + "=" * 40)
    print("         RESULTS SUMMARY")
    print("=" * 40)
 
    # Call Task 2 and print personal code
    code = generate_personal_code(student_id, keyword)
    print(f"\nPersonal Code: {code}")
 
    # Call Task 3 and print character frequencies
    freq = count_character_frequency(name)
    print("\nCharacter Frequency:")
    for ch, count in freq.items():       # Loop through dictionary items
        print(f"  {ch} : {count}")

    # Call Task 4 using name + keyword combined
    combined_text = name + keyword
    vowels, consonants = find_unique_vowels_consonants(combined_text)
    print(f"\nUnique Vowels: {', '.join(vowels)}")        # Join list into string
    print(f"Unique Consonants: {', '.join(consonants)}")
 
    # Call Task 5 and print Yes or No
    balanced = check_balanced_brackets(expression)
    print(f"\nBalanced Brackets: {'Yes' if balanced else 'No'}")
 
    # Call Task 6
    print()
    process_keyword_queue(keyword)
    
    # Call Task 7
    print()
    print_number_pattern(number)
 
    # Call Task 8
    digit_sum = recursive_digit_sum(student_id)
    print(f"\nRecursive Digit Sum of Student ID: {digit_sum}")
 
    print("\n" + "=" * 40)
 
 
#  MAIN PROGRAM
# This is where the program starts.
# It collects all inputs from the user, then calls display_summary.
def main():
    print("===== Personal Pattern Toolkit =====\n")
    # Get all inputs from the user
    student_id = input("Enter Student ID: ")
    name       = input("Enter Full Name: ")
    keyword    = input("Enter Keyword: ")
    number     = get_valid_number()               # Uses Task 1 validation
    expression = input("Enter bracket expression: ")
 
    # Pass all inputs to display_summary which calls all other functions
    display_summary(student_id, name, keyword, number, expression)
 
 
# This line means: only run main() if we run this file directly
# (not if it's imported by another file)
main()
