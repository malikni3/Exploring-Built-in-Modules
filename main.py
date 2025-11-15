# 1. The json Module

# Description: The json (JavaScript Object Notation) module is used for encoding Python objects into JSON strings and decoding JSON strings back into Python objects.
# This is extremely useful for working with web APIs and configuration files
import json

person_data = {
    "name": "malik",
    "age": 23,
    "isStudent": False,
    "courses": [
        {"title": "History", "credits": 3},
        {"title": "Math", "credits": 4}
    ]
}

# Convert the Python dictionary to a JSON string.
json_string = json.dumps(person_data, indent=4)
print("--- Python Dictionary to JSON String ---")
print(json_string)
print(f"Type of json_string: {type(json_string)}")

# A JSON string (e.g., received from a web API).
user_json = '{"userId": 101, "username": "testuser", "email": "test@example.com"}'

# Convert the JSON string back into a Python dictionary.
python_dict = json.loads(user_json)
print("\n--- JSON String to Python Dictionary ---")
print(python_dict)
print(f"Type of python_dict: {type(python_dict)}")

# You can now access data like a normal dictionary.
print(f"Username from JSON: {python_dict['username']}")