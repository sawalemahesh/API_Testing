response = {
    "status": "success",
    "data": {
        "user": {
            "id": 42,
            "name": "Priya"
        }
    }
}

# Access nested value
name = response["data"]["user"]["name"]   # "Priya"
print(name)
# Safe way
name = response.get("data", {}).get("user", {}).get("name")
print(name)