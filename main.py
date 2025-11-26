# List of people with name and age
people = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 16},
    {"name": "Charlie", "age": 19},
    {"name": "David", "age": 14},
    {"name": "Eva", "age": 30}
]

# Step 1: Filter out people under 18 using a lambda inside filter()
adults = list(filter(lambda person: person['age'] >= 18, people))

# Step 2: Extract only the names of adults using map() with a lambda
adult_names = list(map(lambda person: person['name'], adults))

print("Adults:", adults)
print("Adult Names:", adult_names)




from functools import reduce

# List of numbers
numbers = [2, 3, 4, 5]

# Using reduce() and lambda to compute product of all numbers
product = reduce(lambda x, y: x * y, numbers)

print("Product:", product)




# List of numbers to work with
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# Lambda function to check if a number is even
is_even = lambda x: x % 2 == 0

# List comprehension: compute squares of even numbers only
squares_of_even = [x**2 for x in numbers if is_even(x)]

print(squares_of_even)




from datetime import datetime

# Creating a datetime object
date_obj = datetime(2025, 10, 22)

# Lambda to extract year, month, and day as a tuple
extract_ymd = lambda d: (d.year, d.month, d.day)

print(extract_ymd(date_obj))




# Lambda function to check if a string is a number (integer or float)
is_number = lambda s: s.replace('.', '', 1).isdigit() or \
                      (s.startswith('-') and s[1:].replace('.', '', 1).isdigit())

# Examples of number validation
print(is_number("123"))      # True
print(is_number("12.5"))     # True
print(is_number("-45.7"))    # True
print(is_number("abc"))      # False
print(is_number("12.3.4"))   # False




from functools import reduce

# Lambda + reduce to generate a Fibonacci sequence of length n
fibonacci = lambda n: [] if n <= 0 else [0] if n == 1 else reduce(
    lambda seq, _: seq + [seq[-1] + seq[-2]],  # Append next Fibonacci number
    range(n - 2),                              # Loop n-2 times for remaining values
    [0, 1]                                     # Initial Fibonacci starting list
)

# Example outputs
print(fibonacci(0))  # []
print(fibonacci(1))  # [0]
print(fibonacci(2))  # [0, 1]
print(fibonacci(7))  # [0, 1, 1, 2, 3, 5, 8]
