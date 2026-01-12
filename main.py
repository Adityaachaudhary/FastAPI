from fastapi import FastAPI

app = FastAPI()

# Demonstrating different data types in FastAPI path parameters

# 1. INTEGER (int)
# Browser URL: http://127.0.0.1:8000/user/25
@app.get("/user/{user_id}")
def get_user_id(user_id: int):
    return {
        "data_type": "Integer",
        "received_value": user_id,
        "message": f"User ID {user_id} is a whole number."
    }

# 2. STRING (str)
# Browser URL: http://127.0.0.1:8000/greet/coding_pro
@app.get("/greet/{username}")
def greet_user(username: str):
    return {
        "data_type": "String",
        "received_value": username,
        "message": f"Hello {username}, this is a text string!"
    }

# 3. BOOLEAN (bool)
# Browser URL: http://127.0.0.1:8000/verify/true
# (Note: FastAPI also accepts '1', 'yes', or 'on' as True)
@app.get("/verify/{is_valid}")
def check_boolean(is_valid: bool):
    return {
        "data_type": "Boolean",
        "received_value": is_valid,
        "message": "Access Granted" if is_valid else "Access Denied"
    }

# 4. LIST / ARRAY (Using a Query Parameter for the list)
# Browser URL: http://127.0.0.1:8000/tags/?q=python&q=fastapi&q=web
# (Note: Repeating 'q=' in the URL creates the list/array)
@app.get("/tags/")
def get_tags(q: list[str] = None):
    return {
        "data_type": "List (Array)",
        "received_values": q,
        "count": len(q) if q else 0,
        "message": "This is an array of strings collected from the URL!"
    }





# 1. Basic Query Parameters
# Browser URL: http://127.0.0.1:8000/items/?category=tools&limit=5
@app.get("/items/")
def read_items(category: str, limit: int = 10):
    return {
        "category": category, 
        "limit": limit,
        "message": f"Showing {limit} items from the {category} category."
    }

# 2. Optional Query Parameters with Default Values

# 1. Search with Optional Filters
# Browser URL: http://127.0.0.1:8000/search/?q=python&page=1
@app.get("/search/")
def search_items(q: str | None = None, page: int = 1):
    results = {"query": q, "page": page}
    if q:
        results.update({"message": f"Searching for '{q}' on page {page}"})
    else:
        results.update({"message": "Showing all items (no search term provided)"})
    return results