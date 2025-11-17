"""
SKILLS CHECK 4 PRACTICE GUIDE
Topics: APIs, JSON, Error Handling, Safe Dictionary Access
Every line is explained with WHAT it does and WHY
"""

# =============================================================================
# SECTION 1: JSON BASICS
# =============================================================================
# WHY: JSON is how APIs send data to your program
# WHAT: JSON looks like Python dictionaries but it's text that needs conversion

import json  # Import the json module - WHY: Needed to convert JSON text to Python objects

# Example 1: Converting JSON string to Python dictionary
json_text = '{"name": "Taylor", "age": 22, "hobbies": ["reading", "gaming"]}'
# WHAT: This is a STRING (notice the quotes around everything)
# WHY: This is what you receive from an API - it's text, not a dictionary yet

data = json.loads(json_text)
# WHAT: json.loads() converts JSON text into a Python dictionary
# WHY: We need a dictionary to access the data easily with keys
# RESULT: data is now {"name": "Taylor", "age": 22, "hobbies": ["reading", "gaming"]}

print(data["name"])  # Prints: Taylor
# WHAT: Access the "name" key from the dictionary
# WHY: Now that it's a dictionary, we can use square bracket notation

print(data["hobbies"][0])  # Prints: reading
# WHAT: Access the "hobbies" key (which is a list), then get index 0
# WHY: We can chain operations - first get the list, then get the first item


# =============================================================================
# SECTION 2: SAFE DICTIONARY ACCESS WITH .get()
# =============================================================================
# WHY: Using square brackets crashes if the key doesn't exist
# WHAT: .get() is a safer alternative that returns None (or a default) instead

# Example 2a: THE PROBLEM - What happens when a key doesn't exist?
person = {"name": "Sam", "age": 25}
# WHAT: A dictionary with only "name" and "age" keys
# WHY: Simulating real-world data that might be incomplete

# age = person["height"]  # DON'T RUN THIS - Would crash with KeyError!
# WHAT: Trying to access a key that doesn't exist
# WHY: This CRASHES the program because "height" is not in the dictionary

# Example 2b: THE SOLUTION - Using .get() for safe access
height = person.get("height")
# WHAT: Use .get() method instead of square brackets
# WHY: .get() returns None if the key doesn't exist (NO CRASH!)
# RESULT: height = None

print(f"Height: {height}")  # Prints: Height: None
# WHAT: Print the value (which is None)
# WHY: Shows that we got None instead of crashing

# Example 2c: Using .get() with a default value
height = person.get("height", "Unknown")
# WHAT: .get() with TWO parameters - the key AND a default value
# WHY: If "height" doesn't exist, return "Unknown" instead of None
# RESULT: height = "Unknown"

print(f"Height: {height}")  # Prints: Height: Unknown

# Example 2d: When the key DOES exist
age = person.get("age", 0)
# WHAT: Try to get "age" with default value 0
# WHY: Same pattern, but "age" exists in the dictionary
# RESULT: age = 25 (the actual value, not the default)

print(f"Age: {age}")  # Prints: Age: 25


# =============================================================================
# SECTION 3: ERROR HANDLING WITH TRY/EXCEPT
# =============================================================================
# WHY: Some operations might fail - we want to handle errors gracefully
# WHAT: try/except lets us attempt risky code and recover from errors

# Example 3a: Handling ZeroDivisionError
def safe_divide(a, b):
    """Safely divide two numbers, handling division by zero"""

    try:
        # WHAT: The try block contains code that might cause an error
        # WHY: Division by zero will crash, so we put it in try

        result = a / b
        # WHAT: Attempt to divide a by b
        # WHY: This works fine unless b is 0

        return result
        # WHAT: Return the result if division succeeded
        # WHY: Only reaches here if no error occurred

    except ZeroDivisionError:
        # WHAT: This block runs ONLY if ZeroDivisionError happens
        # WHY: Catches the specific error of dividing by zero

        return "Cannot divide by zero"
        # WHAT: Return an error message instead of crashing
        # WHY: Provides useful feedback to the user

# Test the function
print(safe_divide(10, 2))  # Prints: 5.0 (normal division)
print(safe_divide(10, 0))  # Prints: Cannot divide by zero (error handled)


# Example 3b: Handling IndexError
def get_first_item(items):
    """Get the first item from a list, handling empty lists"""

    try:
        # WHAT: try block - code that might fail
        # WHY: Accessing index 0 fails if list is empty

        first = items[0]
        # WHAT: Access index 0 of the list
        # WHY: Gets the first item if the list has items

        return first
        # WHAT: Return the first item
        # WHY: Only executes if items[0] succeeded

    except IndexError:
        # WHAT: This block runs if IndexError occurs
        # WHY: IndexError happens when we access an invalid index (empty list)

        return "List is empty"
        # WHAT: Return a descriptive message
        # WHY: Better than crashing - tells user what went wrong

# Test the function
print(get_first_item([1, 2, 3]))  # Prints: 1
print(get_first_item([]))  # Prints: List is empty


# Example 3c: Handling KeyError
def get_user_email(user_dict):
    """Get email from user dictionary, handling missing email"""

    try:
        # WHAT: try block for risky dictionary access
        # WHY: "email" key might not exist

        email = user_dict["email"]
        # WHAT: Access "email" key using square brackets
        # WHY: We want to demonstrate try/except (otherwise we'd use .get())

        return email

    except KeyError:
        # WHAT: Catches KeyError when key doesn't exist
        # WHY: Dictionary might not have "email" key

        return "No email provided"
        # WHAT: Return default message
        # WHY: Graceful handling instead of crash

# Test the function
print(get_user_email({"name": "Alex", "email": "alex@email.com"}))  # Prints: alex@email.com
print(get_user_email({"name": "Sam"}))  # Prints: No email provided


# =============================================================================
# SECTION 4: WHEN TO USE .get() VS try/except
# =============================================================================
# WHY: Understanding which tool to use in different situations

# Example 4a: Use .get() for OPTIONAL dictionary keys
def display_user_info(user):
    """Display user info with optional fields"""

    # WHAT: Using .get() for optional fields
    # WHY: .get() is cleaner for simple dictionary access

    name = user.get("name", "Anonymous")
    # WHAT: Get name or use "Anonymous" as default
    # WHY: .get() is perfect for optional keys with defaults

    age = user.get("age", "Not specified")
    # WHAT: Get age or use "Not specified" as default
    # WHY: Simple, readable, one line

    return f"Name: {name}, Age: {age}"

print(display_user_info({"name": "Jordan", "age": 30}))  # Name: Jordan, Age: 30
print(display_user_info({"name": "Taylor"}))  # Name: Taylor, Age: Not specified


# Example 4b: Use try/except for OPERATIONS that might fail
def read_file_safely(filename):
    """Read a file, handling if it doesn't exist"""

    try:
        # WHAT: try block for file operation
        # WHY: File operations can fail (file not found, permission errors, etc.)

        with open(filename, 'r') as file:
            # WHAT: Try to open and read the file
            # WHY: This is an OPERATION, not just getting a value

            content = file.read()
            return content

    except FileNotFoundError:
        # WHAT: Catch the specific error for missing files
        # WHY: Different errors need different handling

        return "File not found"


# =============================================================================
# SECTION 5: COMPLETE PRACTICAL EXAMPLES
# =============================================================================

# Example 5a: Processing API-like data with both .get() and try/except
def process_weather_data(weather_json):
    """
    Process weather data from an API
    Demonstrates: JSON parsing, .get() for optional fields, error handling
    """

    try:
        # WHAT: Try to parse the JSON string
        # WHY: json.loads() might fail if the JSON is malformed

        weather = json.loads(weather_json)
        # WHAT: Convert JSON string to Python dictionary
        # WHY: We need a dictionary to access the weather data

    except json.JSONDecodeError:
        # WHAT: Catch errors when JSON is invalid
        # WHY: API might send bad data or connection might corrupt it

        return "Invalid weather data"
        # WHAT: Return error message
        # WHY: Better than crashing - tells user the data is bad

    # WHAT: Now safely extract values using .get()
    # WHY: Not all fields might be present in the API response

    city = weather.get("city", "Unknown location")
    # WHAT: Get city name or default to "Unknown location"
    # WHY: API might not always include city

    temp = weather.get("temperature", "N/A")
    # WHAT: Get temperature or "N/A"
    # WHY: Temperature might be missing

    humidity = weather.get("humidity", "N/A")
    # WHAT: Get humidity or "N/A"
    # WHY: Optional field in API response

    # WHAT: Format and return the results
    # WHY: Present the data in a readable format
    return f"Weather in {city}: {temp}°F, Humidity: {humidity}%"

# Test with valid JSON
good_json = '{"city": "Seattle", "temperature": 65, "humidity": 80}'
print(process_weather_data(good_json))
# Prints: Weather in Seattle: 65°F, Humidity: 80%

# Test with incomplete JSON (missing humidity)
incomplete_json = '{"city": "Portland", "temperature": 70}'
print(process_weather_data(incomplete_json))
# Prints: Weather in Portland: 70°F, Humidity: N/A%

# Test with invalid JSON
bad_json = '{"city": "Boston", "temperature": }'  # Missing value - invalid JSON
print(process_weather_data(bad_json))
# Prints: Invalid weather data


# Example 5b: Working with nested dictionaries
def get_user_address(user_data):
    """
    Extract address from nested user data
    Demonstrates: Nested .get() calls for safety
    """

    # WHAT: user_data might look like: {"name": "Alex", "address": {"street": "123 Main", "city": "NYC"}}
    # WHY: Real API data is often nested (dictionaries inside dictionaries)

    address = user_data.get("address", {})
    # WHAT: Get the "address" dictionary, or empty dict {} if missing
    # WHY: If "address" doesn't exist, we get {} instead of None
    #      This prevents errors on the next line

    street = address.get("street", "No street")
    # WHAT: Get "street" from the address dictionary
    # WHY: Even if address was {}, this won't crash - just returns "No street"

    city = address.get("city", "No city")
    # WHAT: Get "city" from the address dictionary
    # WHY: Same safe pattern

    return f"{street}, {city}"

# Test with complete data
full_user = {"name": "Alex", "address": {"street": "123 Main St", "city": "NYC"}}
print(get_user_address(full_user))
# Prints: 123 Main St, NYC

# Test with missing address
no_address = {"name": "Sam"}
print(get_user_address(no_address))
# Prints: No street, No city


# =============================================================================
# SECTION 6: CODE TRACING PRACTICE
# =============================================================================

print("\n=== CODE TRACING EXAMPLES ===\n")

# Example 6a: Trace this code
print("Example 6a:")
data = {"name": "Alex", "score": 85}
print(data["name"])  # Line 1: Prints "Alex" - key exists
print(data.get("age"))  # Line 2: Prints None - key doesn't exist but .get() is safe
# print(data["level"])  # Line 3: Would crash with KeyError - "level" doesn't exist
print("Lines 1 and 2 executed successfully")
print("Line 3 would crash if uncommented\n")


# Example 6b: Trace this code
print("Example 6b:")
numbers = [10, 20, 30]

try:
    print(numbers[0])  # Prints: 10 - index exists
    print(numbers[5])  # Tries to access index 5 - ERROR! Goes to except
    print("This line never runs")  # Never reached because error occurred above
except IndexError:
    print("Index out of range")  # This runs instead

# Explanation:
# Line 1: Prints 10 (index 0 exists)
# Line 2: Crashes - index 5 doesn't exist in list of 3 items
# Line 3: Never executes because we jumped to except block
# Line 4: Executes - handles the IndexError


# Example 6c: Multiple operations
print("\nExample 6c:")
user = {"username": "coder123"}

# WHAT: Get username - exists, so returns "coder123"
username = user.get("username", "guest")
print(f"Username: {username}")  # Prints: Username: coder123

# WHAT: Get email - doesn't exist, so returns default "no-email@example.com"
email = user.get("email", "no-email@example.com")
print(f"Email: {email}")  # Prints: Email: no-email@example.com

# WHAT: Get age - doesn't exist, no default given, so returns None
age = user.get("age")
print(f"Age: {age}")  # Prints: Age: None


# =============================================================================
# SECTION 7: COMMON MISTAKES AND HOW TO AVOID THEM
# =============================================================================

print("\n=== COMMON MISTAKES ===\n")

# Mistake 1: Using wrong error type
print("Mistake 1: Wrong error type")

def wrong_error_handling():
    """INCORRECT - catching wrong error type"""
    items = [1, 2, 3]
    try:
        return items[10]  # IndexError will occur
    except KeyError:  # WRONG! This catches KeyError, not IndexError
        return "Error"
    # RESULT: Program crashes because we're catching the wrong error

def correct_error_handling():
    """CORRECT - catching right error type"""
    items = [1, 2, 3]
    try:
        return items[10]  # IndexError will occur
    except IndexError:  # CORRECT! This catches IndexError
        return "Index out of range"
    # RESULT: Returns "Index out of range"

# Test them
try:
    wrong_error_handling()
except IndexError:
    print("wrong_error_handling crashed (as expected)")

print(f"correct_error_handling: {correct_error_handling()}")


# Mistake 2: Forgetting to return in except block
print("\nMistake 2: Forgetting to return")

def forgot_return(data, key):
    """INCORRECT - forgot to return in except"""
    try:
        return data[key]
    except KeyError:
        print("Key not found")  # Prints but doesn't return anything
        # RESULT: Function returns None instead of useful value

def correct_return(data, key):
    """CORRECT - returns value in except"""
    try:
        return data[key]
    except KeyError:
        return "Key not found"  # Returns useful value
        # RESULT: Function returns meaningful error message

# Test them
test_dict = {"name": "Test"}
print(f"forgot_return result: {forgot_return(test_dict, 'age')}")  # Prints None
print(f"correct_return result: {correct_return(test_dict, 'age')}")  # Prints "Key not found"


# Mistake 3: Using square brackets when .get() is safer
print("\nMistake 3: Risky square brackets vs safe .get()")

def risky_access(user):
    """RISKY - might crash"""
    # WHAT: Using square brackets for optional field
    # WHY: BAD - if "phone" doesn't exist, program crashes
    return user["phone"]  # KeyError if "phone" missing

def safe_access(user):
    """SAFE - won't crash"""
    # WHAT: Using .get() for optional field
    # WHY: GOOD - if "phone" doesn't exist, returns "No phone"
    return user.get("phone", "No phone")

# Test them
test_user = {"name": "Alice"}

# risky_access(test_user)  # Would crash - uncomment to see
print(f"safe_access result: {safe_access(test_user)}")  # Prints: No phone


# =============================================================================
# SECTION 8: PRACTICE PROBLEMS WITH SOLUTIONS
# =============================================================================

print("\n=== PRACTICE PROBLEMS ===\n")

# Practice Problem 1: Safe dictionary access
print("Problem 1: Get student's grade")

def get_student_grade(student):
    """
    Get a student's grade, return "No grade" if not found
    Use .get() for safety
    """
    # WHAT: Try to get "grade" key, use "No grade" as default
    # WHY: Grade might not be assigned yet
    grade = student.get("grade", "No grade")
    return grade

# Test
student1 = {"name": "Emma", "grade": "A"}
student2 = {"name": "Noah"}
print(f"Emma's grade: {get_student_grade(student1)}")  # A
print(f"Noah's grade: {get_student_grade(student2)}")  # No grade


# Practice Problem 2: Error handling with lists
print("\nProblem 2: Get last item from list")

def get_last_item(items):
    """
    Get the last item from a list, handle empty list
    Use try/except for IndexError
    """
    try:
        # WHAT: Access last item using index -1
        # WHY: -1 gets the last item in Python
        last = items[-1]
        return last
    except IndexError:
        # WHAT: Catch IndexError (empty list)
        # WHY: items[-1] fails on empty list
        return "Empty list"

# Test
print(f"Last of [1,2,3]: {get_last_item([1, 2, 3])}")  # 3
print(f"Last of []: {get_last_item([])}")  # Empty list


# Practice Problem 3: JSON and safe access combined
print("\nProblem 3: Process product data")

def process_product(product_json):
    """
    Process product JSON, handle missing fields
    Demonstrates: JSON parsing + .get() + try/except
    """
    try:
        # WHAT: Parse JSON string
        # WHY: Convert text to dictionary
        product = json.loads(product_json)
    except json.JSONDecodeError:
        # WHAT: Handle invalid JSON
        # WHY: Data might be corrupted
        return "Invalid product data"

    # WHAT: Extract fields with defaults using .get()
    # WHY: Not all fields might be present
    name = product.get("name", "Unknown product")
    price = product.get("price", 0.0)
    stock = product.get("stock", "Out of stock")

    return f"{name}: ${price} ({stock} in stock)"

# Test
good_product = '{"name": "Laptop", "price": 999.99, "stock": 5}'
incomplete_product = '{"name": "Mouse", "price": 25.99}'
bad_product = '{"name": "Keyboard", "price": }'  # Invalid JSON

print(process_product(good_product))
print(process_product(incomplete_product))
print(process_product(bad_product))


# =============================================================================
# SECTION 9: QUICK REFERENCE GUIDE
# =============================================================================

print("\n=== QUICK REFERENCE ===\n")

# Dictionary Access Comparison
print("Dictionary Access:")
sample_dict = {"existing_key": "value"}

# Square brackets - crashes if key missing
# result = sample_dict["missing_key"]  # KeyError!

# .get() with no default - returns None
result = sample_dict.get("missing_key")
print(f".get() with no default: {result}")  # None

# .get() with default - returns default value
result = sample_dict.get("missing_key", "default")
print(f".get() with default: {result}")  # default


# Try/Except Pattern
print("\nTry/Except Pattern:")
try:
    # Risky code here
    risky_result = 10 / 2  # Example: might divide by zero
    print(f"Success: {risky_result}")
except ZeroDivisionError:
    # Handle the error
    print("Cannot divide by zero")


# JSON Conversion
print("\nJSON Conversion:")
json_string = '{"key": "value"}'
python_dict = json.loads(json_string)
print(f"JSON string: {json_string}")
print(f"Python dict: {python_dict}")


print("\n=== END OF PRACTICE GUIDE ===")
print("\nKey Takeaways:")
print("1. Use .get() for safe dictionary access with optional keys")
print("2. Use try/except for operations that might fail")
print("3. json.loads() converts JSON text to Python dictionaries")
print("4. Always match the correct error type in except blocks")
print("5. Remember to return values in except blocks")
print("6. Think about what could go wrong and code defensively")
