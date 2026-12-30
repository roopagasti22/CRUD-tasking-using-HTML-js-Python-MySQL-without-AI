# Python Full-Stack Interview Questions and Answers

This guide covers commonly asked Python full-stack interview questions, with examples related to this FastAPI and MySQL project.

## Python Fundamentals

### 1. What is Python?

Python is an interpreted, high-level, general-purpose programming language. It supports:

- Procedural programming
- Object-oriented programming
- Functional programming
- Large standard and third-party libraries

Example:

```python
firstname = "Roopa"
print(firstname)
```

### 2. What is PEP 8?

PEP 8 is Python's style guide for naming, indentation, line length, imports, and readable code.

```python
def get_user(user_id: int):
    return database.get_user(user_id)
```

### 3. What are Python data types?

Common types include:

```python
name = "Roopa"       # str
age = 25             # int
height = 5.6         # float
active = True        # bool
tags = ["admin"]     # list
options = ("a", "b") # tuple
settings = {"theme": "dark"} # dict
```

### 4. What is the difference between list and tuple?

| List | Tuple |
|---|---|
| Mutable | Immutable |
| Uses square brackets | Uses parentheses |
| Items can change | Items cannot change |

```python
names = ["Roopa", "Sachu"]
names.append("Asha")

roles = ("admin", "user")
```

### 5. What is a dictionary?

A dictionary stores key-value pairs:

```python
user = {
    "id": 1,
    "firstname": "Roopa",
}

print(user["firstname"])
```

### 6. What is `*args`?

`*args` accepts variable positional arguments:

```python
def total(*args):
    return sum(args)

print(total(10, 20, 30))
```

### 7. What is `**kwargs`?

`**kwargs` accepts variable keyword arguments:

```python
def create_user(**kwargs):
    print(kwargs)

create_user(firstname="Roopa", lastname="Gasti")
```

### 8. What is the difference between `==` and `is`?

- `==` compares values
- `is` compares object identity

```python
a = [1, 2]
b = [1, 2]

print(a == b)  # True
print(a is b)  # False
```

### 9. What is a Python function?

A function is reusable block of code:

```python
def full_name(firstname: str, lastname: str) -> str:
    return f"{firstname} {lastname}"
```

### 10. What are lambda functions?

Lambda functions are small anonymous functions:

```python
double = lambda value: value * 2
print(double(5))
```

## OOP, Modules, and Error Handling

### 11. What is a class?

A class is a blueprint for objects:

```python
class User:
    def __init__(self, firstname: str):
        self.firstname = firstname

    def display(self):
        return self.firstname
```

### 12. What is inheritance?

Inheritance allows a class to reuse behavior from another class:

```python
class Person:
    def __init__(self, name):
        self.name = name

class Employee(Person):
    pass
```

### 13. What is a module?

A module is a Python file containing code. This project imports `database` as a module:

```python
import database
```

### 14. What is a package?

A package is a directory of Python modules with an `__init__.py` file in older layouts. Modern Python can also use namespace packages.

### 15. How does exception handling work?

```python
try:
    return database.get_user(user_id)
except database.DatabaseError as error:
    raise HTTPException(status_code=400, detail=str(error)) from error
```

Use `except` for the narrowest relevant exception and `finally` for cleanup.

### 16. What is a context manager?

A context manager executes setup and cleanup around a block:

```python
with open("users.txt", "r") as file:
    content = file.read()
```

This project uses `@contextmanager` to open and close MySQL connections.

### 17. What are generators?

A generator creates values lazily with `yield`:

```python
def numbers():
    for value in range(1, 4):
        yield value
```

Generators can save memory when processing large datasets.

### 18. What is a decorator?

A decorator wraps another function:

```python
def log(func):
    def wrapper(*args, **kwargs):
        print("Calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper
```

FastAPI uses decorators for routes:

```python
@app.get("/api/users")
def get_users():
    return database.get_users()
```

## FastAPI Questions

### 19. What is FastAPI?

FastAPI is a Python web framework for building APIs. It uses ASGI, Python type hints, and Pydantic.

### 20. What is Uvicorn?

Uvicorn is an ASGI server that runs FastAPI applications.

```powershell
py -m uvicorn main:app --reload
```

### 21. What is ASGI?

ASGI is an asynchronous server interface for Python web applications. It supports HTTP and WebSockets.

### 22. What is Pydantic used for in this project?

Pydantic validates API request and response data:

```python
class UserCreate(BaseModel):
    firstname: str = Field(min_length=1, max_length=100)
    lastname: str = Field(min_length=1, max_length=100)
    emailid: EmailStr
    password: str = Field(min_length=6, max_length=255)
```

### 23. What is `BaseModel`?

`BaseModel` is the base Pydantic class for models that validate and serialize data.

### 24. What are path, query, and body parameters?

Examples:

```python
@app.get("/api/users/{user_id}")  # path
def get_user(user_id: int):
    pass

@app.get("/api/users")            # query
def get_users(search: str | None = None):
    pass

@app.post("/api/users")           # body
def create_user(user: UserCreate):
    pass
```

### 25. What is a lifespan event?

A lifespan event runs startup and shutdown logic:

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    database.initialize_database()
    yield
```

### 26. What is the difference between async and sync functions?

Sync functions execute normally and block while waiting:

```python
def get_user(user_id):
    pass
```

Async functions use `await` for cooperative asynchronous operations:

```python
async def get_user(user_id):
    pass
```

This project uses sync FastAPI route handlers because MySQL calls are synchronous.

### 27. What is dependency injection?

Dependency injection provides reusable services or resources to route functions. For example, a future database session could be supplied by a dependency instead of imported directly.

## REST API Questions

### 28. What is REST?

REST is an architectural style for distributed systems. It commonly uses resources and standard HTTP methods.

### 29. What is idempotency?

An idempotent operation produces the same server state when repeated. `PUT` and `DELETE` are normally considered idempotent.

### 30. What is the difference between `PUT` and `PATCH`?

- `PUT` replaces the complete represented resource
- `PATCH` changes only selected fields

This project uses `PUT` for full user updates.

### 31. What is JSON?

JSON is a text format for representing structured data:

```json
{
  "firstname": "Roopa",
  "lastname": "Gasti"
}
```

## MySQL and Database Questions

### 32. What is a primary key?

A primary key uniquely identifies a row. In this project, `id` is the primary key.

### 33. What is a foreign key?

A foreign key connects a column to a primary key in another table. It helps preserve relationships and integrity.

### 34. What is normalization?

Normalization organizes database tables to reduce duplicate data and update anomalies.

### 35. What is an index?

An index improves lookup speed at the cost of storage and slower writes. The primary key and unique email key are indexes.

### 36. What is a transaction?

A transaction groups database operations that must succeed or fail together:

```python
connection.commit()
```

For complex operations, MySQL transactions can use `commit()` or `rollback()`.

### 37. What is SQL injection?

SQL injection occurs when untrusted input changes SQL command structure. Parameterized SQL prevents it:

```python
cursor.execute(
    "SELECT * FROM users WHERE emailid = %s",
    (emailid,),
)
```

### 38. What is a cursor?

A cursor sends SQL statements to the database and reads results.

```python
cursor = connection.cursor(dictionary=True)
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()
```

## Security and Production

### 39. Why should passwords be hashed?

Hashing protects password data if the database is exposed. Plain text allows immediate account compromise.

Use Argon2 or bcrypt with a unique salt.

### 40. What is CORS?

CORS controls which web origins may call an API. It is not a backend authentication mechanism.

Example FastAPI configuration:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://example.com"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 41. What is HTTPS?

HTTPS encrypts communication between browser and server using TLS. It protects credentials and sensitive data during transport.

### 42. What is authentication?

Authentication proves identity.

### 43. What is authorization?

Authorization determines what an authenticated identity may do. Authentication and authorization are separate concerns.

### 44. How would you protect environment variables?

- Add `.env` to `.gitignore`
- Never commit credentials
- Use deployment secrets in production
- Limit database account privileges

### 45. How would you scale this application?

- Deploy multiple API instances
- Use a load balancer
- Add database pooling
- Add caching
- Add pagination
- Add indexes and query monitoring

## Testing and Debugging

### 46. How would you test FastAPI?

Use `TestClient` or an async HTTP test client:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
response = client.get("/api/health")

assert response.status_code == 200
assert response.json() == {"status": "ok"}
```

### 47. What is unit testing?

A unit test verifies one small function or behavior independently.

### 48. What is integration testing?

An integration test verifies that components work together, such as FastAPI and MySQL.

### 49. What is a virtual environment?

A virtual environment isolates project dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 50. How would you debug this application?

- Check Uvicorn startup logs
- Verify `.env`
- Test `/api/health`
- Inspect browser network requests
- Confirm the MySQL service
- Add narrow log messages
- Use VS Code breakpoints

## HR and Project Explanation

### 51. What problem does this project solve?

It provides a simple user management interface and demonstrates a complete flow from browser to API to database.

### 52. What was your contribution?

Explain the areas you personally implemented, such as:

- UI development
- FastAPI routes
- Pydantic validation
- MySQL operations
- Search and CRUD behavior
- Documentation
- Testing

### 53. What was the biggest challenge?

A strong answer should mention a specific challenge and its resolution. Example:

> I needed to keep database errors readable. I added a custom `DatabaseError`, parameterized queries, and mapped duplicate email errors to HTTP 400 responses.

### 54. How would you describe this project in one minute?

> This is a full-stack user CRUD application built with HTML, CSS, JavaScript, Python FastAPI, Pydantic, and MySQL. The frontend sends REST requests to FastAPI. FastAPI validates the payload and calls database functions that execute parameterized SQL. The application supports create, read, search, update, delete, and clear API error responses. I would extend it with password hashing, authentication, migrations, and automated tests before production.
