# Worked example
#Running int('five') raises ValueError because the text is not a number. Accessing [10] [2] raises IndexError because the list has only one item. The correction should address the cause, not simply hide the message.

# Practise
# Intentionally trigger a ValueError, IndexError and TypeError. Record each error name, cause and correction.

# ValueError: int() receives text that cannot be converted to an integer.
try:
   user_id = int("five")
except ValueError as error:
    print("Error name: ValueError")
    print(f"Cause: {error}")
    print("Correction: Pass numeric text such as '5', or validate the input first.")

print()

# IndexError: the list has only one item, so index 2 is out of range.
try:
    user_id = [10]
    user_id[2]
except IndexError as error:
    print("Error name: IndexError")
    print(f"Cause: {error}")
    print("Correction: Check the list length or use an existing index.")

print()

# TypeError: len() requires a sized object, not an integer.
try:
    user_id = [10]  
    len(user_id[0])  # This will raise TypeError because user_id[0] is an integer, not a sized object.
except TypeError as error:
    print("Error name: TypeError")
    print(f"Cause: {error}")
    print("Correction: Call len() on a string, list, tuple, or another sized object.")
