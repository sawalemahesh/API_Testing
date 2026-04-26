import json

test_result = {
    "test_name": "login_api_test",
    "passed": True,
    "status_code": 200,
    "response_time": 132
}

# Convert to JSON string with indentation
json_string = json.dumps(test_result, indent=4)

# Print the result
print(json_string)