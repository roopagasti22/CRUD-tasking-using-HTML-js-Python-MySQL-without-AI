# Full-Stack Project Interview Questions and Answers

## Project Overview

### 1. What does this project do?

This is a single-page user management application. Users can be created, listed, searched, updated, and deleted. It uses:

- HTML, CSS, and JavaScript for the frontend
- FastAPI for the backend REST API
- Pydantic for request validation
- MySQL for persistent storage

### 2. Explain the architecture of the project.

The browser sends an HTTP request to a FastAPI route. The route validates the request, calls a function in `database.py`, and the database function uses MySQL Connector to execute parameterized SQL. FastAPI returns JSON, and `app.js` updates the table or form.

```text
HTML/JavaScript -> FastAPI route -> database.py -> MySQL
       ^                                      |
       |----------- JSON response ------------|
```

### 3. What is CRUD?

CRUD means:

- Create: insert a user
- Read: list or retrieve users
- Update: edit a user
- Delete: remove a user

In this project, the operations use HTTP `POST`, `GET`, `PUT`, and `DELETE`.

### 4. How does the frontend communicate with the backend?

The frontend uses JavaScript `fetch()` in `static/app.js`:

```javascript
const users = await apiRequest("/api/users");
```

`apiRequest()` sends the HTTP request, parses the JSON response, and throws an error when the status is not successful.

### 5. Why is FastAPI suitable for this project?

FastAPI provides:

- Built-in support for JSON APIs
- Automatic request validation
- Automatic Swagger documentation
- Clear route and status-code definitions
- Good performance and modern Python type hints

## Frontend Questions

### 6. What is the purpose of `index.html`?

It provides the page structure: header, form, search field, count badge, table, and buttons.

### 7. What is the purpose of `styles.css`?

It defines layout, colors, spacing, table appearance, form controls, responsive behavior, and status messages.

### 8. What is the purpose of `app.js`?

`app.js` handles:

- Loading users
- Debounced search
- Form submission
- Edit mode
- Delete confirmation
- API error handling
- Updating the table and count badge

### 9. What is event delegation?

Event delegation places one listener on a parent element instead of one listener on every child. This project attaches a click listener to `usersTable` and detects buttons using `data-action`:

```javascript
usersTable.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-action]");
    if (!button) return;
});
```

This works for newly loaded table rows too.

### 10. What is debouncing?

Debouncing delays execution until a user stops triggering an event. Here, search waits 250 milliseconds:

```javascript
window.clearTimeout(searchInput.searchTimer);
searchInput.searchTimer = window.setTimeout(
    () => loadUsers(searchInput.value.trim()),
    250,
);
```

This reduces unnecessary API requests.

### 11. How does the frontend prevent HTML injection?

Before inserting API values into `innerHTML`, JavaScript uses:

```javascript
function escapeHtml(value) {
    const element = document.createElement("div");
    element.textContent = value;
    return element.innerHTML;
}
```

This converts dangerous characters into safe HTML entities.

## FastAPI and Python Questions

### 12. What is the role of `main.py`?

`main.py` creates the FastAPI application and defines:

- The root HTML route
- Static file mounting
- Health route
- User CRUD routes
- Pydantic request models
- HTTP exceptions

### 13. What happens during application startup?

The lifespan context manager calls `database.initialize_database()`:

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    database.initialize_database()
    yield
```

This creates the database and `users` table if they do not exist.

### 14. What are Pydantic models used for?

The `UserCreate` and `UserUpdate` models validate the request body:

- Names must have 1 to 100 characters
- Email must be valid
- Password must have 6 to 255 characters

Invalid data is rejected before the database is called.

### 15. What is `HTTPException`?

It is FastAPI's way of returning an HTTP error response. The project uses it for missing users and database errors:

```python
raise HTTPException(status_code=404, detail="User not found")
```

### 16. What HTTP status codes does the project use?

| Code | Meaning |
|---:|---|
| 200 | Successful read, update, or delete |
| 201 | User successfully created |
| 400 | Validation or database request error |
| 404 | Requested user not found |

### 17. Why use asynccontextmanager?

It defines startup and shutdown application lifecycle behavior. In this project, startup initializes MySQL and shutdown runs after `yield`.

## Database Questions

### 18. What is `database.py` responsible for?

It contains:

- Environment configuration
- Database connection contexts
- Database initialization
- CRUD operations
- Duplicate-email handling

### 19. Why use parameterized SQL?

Parameterized SQL keeps values separate from SQL command text:

```python
cursor.execute(
    "SELECT * FROM users WHERE id = %s",
    (user_id,),
)
```

It helps prevent SQL injection and improves consistency.

### 20. What is a context manager in this project?

The `server_connection()` and `database_connection()` functions use `@contextmanager`. They open a connection and guarantee that it is closed with `finally`:

```python
finally:
    if connection is not None and connection.is_connected():
        connection.close()
```

### 21. Why use `commit()`?

`commit()` saves insert, update, or delete changes in MySQL. Read operations do not normally require a commit.

### 22. What is the duplicate-email error?

The table has a unique key on `emailid`. If MySQL returns error number `1062`, `database.py` converts it into a clear application error:

```python
raise DatabaseError("This email address is already registered.")
```

### 23. How is search implemented?

The backend receives an optional search parameter and uses `LIKE` for all three text fields:

```python
WHERE firstname LIKE %s
   OR lastname LIKE %s
   OR emailid LIKE %s
```

The query is searched case-insensitively depending on MySQL collation. It is ordered by `id DESC`.

### 24. Which fields are returned in the user list?

Password is excluded:

```sql
SELECT id, firstname, lastname, emailid FROM users
```

This demonstrates basic data exposure control.

### 25. Why are cursors closed?

Cursors hold execution state. Closing them releases database resources and makes connection reuse safer.

## Error Handling and Security

### 26. How are API errors handled?

The backend raises `HTTPException` or `DatabaseError`. The frontend catches JavaScript errors and displays the message in an accessible status element.

### 27. What security improvement is most important?

Passwords are currently stored as plain text. For production, passwords should be hashed using Argon2 or bcrypt and never returned by a read API.

Example:

```python
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()
hashed_password = password_hash.hash("secret123")
```

### 28. How would you add authentication?

Options include:

- JWT access tokens
- Session cookies
- OAuth2
- FastAPI OAuth2 password flow

Protected routes would verify the token or session and enforce user roles.

### 29. How would you prevent SQL injection?

Continue using parameterized SQL and never use unescaped user input to build SQL text.

Not recommended:

```python
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
```

Recommended:

```python
cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
```

### 30. How would you improve this project for production?

- Add password hashing
- Add authentication and authorization
- Add migrations with Alembic
- Add tests
- Add structured logging
- Add HTTPS and CORS policies
- Move secrets to a secret manager
- Add pagination
- Add rate limiting
- Use an ASGI server process manager

## Scenario-Based Questions

### 31. A user submits a duplicate email. What happens?

FastAPI accepts the payload, MySQL attempts the insert, and the unique key rejects it with error `1062`. `database.py` raises `DatabaseError`, and `main.py` converts it to HTTP 400 with a clear JSON detail.

### 32. A user searches for a name.

JavaScript debounces and sends `/api/users?search=value`. FastAPI passes the value to `database.get_users()`, which executes a parameterized `LIKE` query and returns matching rows.

### 33. A user edits a row.

The frontend fetches the existing user, fills the form, and adds the ID to the hidden `userId` input. Submitting sends `PUT /api/users/{id}`. The backend updates the row and reloads the table.

### 34. A user deletes a row and an unknown ID is used.

The delete route checks the affected row count. If no row is deleted, FastAPI returns HTTP 404.

### 35. How would you test this project?

Use:

- Pydantic/FastAPI request tests
- Database integration tests
- Browser interaction tests
- API tests with Swagger or Postman
- Manual create/search/edit/delete tests

Example health test:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/api/health"
```
