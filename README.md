# FastAPI User CRUD Full-Stack Project

A complete single-page user management application built with HTML, CSS, JavaScript, Python, FastAPI, Pydantic, and MySQL.

The project demonstrates a traditional full-stack request flow:

```text
Browser (HTML/CSS/JavaScript)
        |
        | HTTP request
        v
FastAPI REST API
        |
        | MySQL Connector
        v
MySQL database
```

## Features

- Create, view, search, update, and delete users
- Responsive single-page interface
- REST API with Swagger documentation
- Automatic database and table creation
- Search by first name, last name, or email
- Server-side and browser-side validation
- Duplicate-email validation
- Clear HTTP status codes and JSON error responses
- Parameterized SQL statements to reduce SQL injection risk

## Technology Stack

| Area | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python 3.10+, FastAPI |
| API validation | Pydantic and EmailStr |
| Database | MySQL |
| Database driver | mysql-connector-python |
| Configuration | python-dotenv |
| API server | Uvicorn |
| API documentation | Swagger UI and ReDoc |

## Project Structure

```text
CRUD-tasking-using-HTML-js-Python-MySQL-without-AI/
|-- main.py               # FastAPI application and REST routes
|-- database.py           # MySQL connection and CRUD operations
|-- schema.sql            # Manual database and table setup
|-- requirements.txt      # Python dependencies
|-- .env                  # Local database configuration
|-- static/
|   |-- index.html        # Application layout
|   |-- app.js            # Browser-side API calls and CRUD behavior
|   `-- styles.css        # Responsive UI styles
|-- README.md             # Installation and implementation guide
|-- FULLSTACK_PROJECT_INTERVIEW.md
`-- PYTHON_FULLSTACK_INTERVIEW.md
```

## Database Design

Database name:

```text
CRUD python
```

Table name:

```text
users
```

| Column | MySQL Type | Rules |
|---|---|---|
| `id` | `INT` | Primary key, auto increment |
| `firstname` | `VARCHAR(100)` | Required |
| `lastname` | `VARCHAR(100)` | Required |
| `emailid` | `VARCHAR(255)` | Required, unique |
| `password` | `VARCHAR(255)` | Required |

The table contains:

- An auto-incrementing primary key
- A unique key on `emailid`
- `NOT NULL` constraints
- A searchable and orderable user list

## Prerequisites

Install the following tools:

1. Python 3.10 or newer
2. MySQL Server
3. MySQL Command Line Client or MySQL Workbench
4. Git
5. VS Code or another code editor

Verify Python:

```powershell
py --version
```

Verify MySQL:

```powershell
mysql --version
```

The MySQL service must be running and listening on port `3306`. The default project configuration is:

```text
Host: 127.0.0.1
Port: 3306
User: root
Password: local MySQL password
Database: CRUD python
```

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/roopagasti22/CRUD-tasking-using-HTML-js-Python-MySQL-without-AI.git
cd CRUD-tasking-using-HTML-js-Python-MySQL-without-AI
```

### 2. Create a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell does not allow activation, allow scripts only for the current user:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Command Prompt alternative:

```bat
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Installed packages:

```text
fastapi
uvicorn
mysql-connector-python
email-validator
python-dotenv
```

### 4. Configure MySQL

Create a `.env` file in the project root:

```powershell
New-Item .env -ItemType File
```

Add:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=CRUD python
```

Replace `your_mysql_password` with your actual MySQL password. Do not commit `.env` to source control.

Example MySQL account setup:

```sql
CREATE USER 'crud_user'@'localhost' IDENTIFIED BY 'strong_password';
GRANT ALL PRIVILEGES ON `CRUD python`.* TO 'crud_user'@'localhost';
FLUSH PRIVILEGES;
```

You can run this account with:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=crud_user
DB_PASSWORD=strong_password
DB_NAME=CRUD python
```

### 5. Create the database manually, if required

```powershell
mysql -u root -p < schema.sql
```

The application also creates the database and table automatically during startup. The MySQL login must have permission to create databases and tables.

## Running the Application

Start Uvicorn from the project root:

```powershell
py -m uvicorn main:app --reload
```

Or use the module name:

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Open:

| Page | URL |
|---|---|
| Application | http://127.0.0.1:8000/ |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| Health check | http://127.0.0.1:8000/api/health |

Stop the server with `Ctrl+C`.

## How It Works

### 1. Frontend loads

`static/index.html` defines the form and user table.

`static/app.js` sends HTTP requests to the FastAPI backend using `fetch()`:

```javascript
async function apiRequest(url, options = {}) {
    const response = await fetch(url, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...(options.headers || {}),
        },
    });

    const body = await response.json();
    if (!response.ok) {
        throw new Error(body.detail);
    }
    return body;
}
```

### 2. API receives a request

Example create route in `main.py`:

```python
@app.post("/api/users", status_code=201)
def create_user(user: UserCreate):
    try:
        return database.create_user(
            user.firstname.strip(),
            user.lastname.strip(),
            str(user.emailid).strip(),
            user.password,
        )
    except database.DatabaseError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
```

Pydantic validates request data before the route executes:

```python
class UserCreate(BaseModel):
    firstname: str = Field(min_length=1, max_length=100)
    lastname: str = Field(min_length=1, max_length=100)
    emailid: EmailStr = Field(max_length=255)
    password: str = Field(min_length=6, max_length=255)
```

### 3. Database function executes

Example parameterized insert in `database.py`:

```python
cursor.execute(
    "INSERT INTO users (firstname, lastname, emailid, password) "
    "VALUES (%s, %s, %s, %s)",
    (firstname, lastname, emailid, password),
)
connection.commit()
```

Using placeholders and parameters prevents values from being directly merged into SQL text.

### 4. Frontend updates

After a successful operation, JavaScript reloads the user list:

```javascript
resetForm();
await loadUsers(searchInput.value.trim());
```

## REST API

| Method | Route | Status | Purpose |
|---|---|---:|---|
| `GET` | `/api/health` | 200 | Check application health |
| `GET` | `/api/users` | 200 | List all users |
| `GET` | `/api/users?search=roopa` | 200 | Search users |
| `GET` | `/api/users/{id}` | 200 or 404 | Get one user |
| `POST` | `/api/users` | 201 or 400 | Create a user |
| `PUT` | `/api/users/{id}` | 200, 400, or 404 | Update a user |
| `DELETE` | `/api/users/{id}` | 200 or 404 | Delete a user |

### Create user

Request:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/api/users" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"firstname":"Roopa","lastname":"Gasti","emailid":"roopa@example.com","password":"secret123"}'
```

Response:

```json
{
  "id": 1,
  "firstname": "Roopa",
  "lastname": "Gasti",
  "emailid": "roopa@example.com"
}
```

### List users

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/api/users"
```

### Search users

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/api/users?search=Roopa"
```

### Get one user

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/api/users/1"
```

### Update a user

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/api/users/1" `
  -Method PUT `
  -ContentType "application/json" `
  -Body '{"firstname":"Roopa","lastname":"Gasti","emailid":"roopa.updated@example.com","password":"newsecret123"}'
```

### Delete a user

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/api/users/1" `
  -Method DELETE
```

Response:

```json
{
  "deleted": true,
  "id": 1
}
```

## Frontend Implementation

The interface is divided into:

- A header and new-user button
- A create/edit form
- A search input
- A user count badge
- A responsive table
- Edit and delete actions

The count badge is updated from the number of users returned by the API:

```javascript
userCount.textContent = String(users.length);
```

The search input waits 250 milliseconds after the user stops typing before making a request:

```javascript
window.clearTimeout(searchInput.searchTimer);
searchInput.searchTimer = window.setTimeout(
    () => loadUsers(searchInput.value.trim()),
    250,
);
```

This is a simple debounce pattern that avoids sending an API request for every key press.

## SQL Examples

Search users:

```sql
SELECT id, firstname, lastname, emailid
FROM users
WHERE firstname LIKE '%Roopa%'
   OR lastname LIKE '%Roopa%'
   OR emailid LIKE '%Roopa%'
ORDER BY id DESC;
```

Update a user:

```sql
UPDATE users
SET firstname = 'Roopa',
    lastname = 'Gasti',
    emailid = 'new@example.com',
    password = 'new_password'
WHERE id = 1;
```

Delete a user:

```sql
DELETE FROM users WHERE id = 1;
```

## Testing the Application

1. Start MySQL.
2. Start Uvicorn.
3. Open http://127.0.0.1:8000/.
4. Create a user.
5. Confirm that the count increases.
6. Search by name or email.
7. Edit the user.
8. Confirm the updated values.
9. Delete the user.
10. Confirm that the row and count update.

Useful API checks:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/api/health"
Invoke-RestMethod "http://127.0.0.1:8000/api/users"
```

## Troubleshooting

### `Could not connect to MySQL`

Check:

- MySQL Server is running
- `.env` values are correct
- The password is correct
- The host and port are correct
- The MySQL user has database privileges

Test MySQL manually:

```powershell
mysql -u root -p
```

### Module not found

Activate the virtual environment and reinstall dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Port 8000 is already in use

Start on another port:

```powershell
py -m uvicorn main:app --reload --port 8001
```

Then open http://127.0.0.1:8001/.

### PowerShell script execution is blocked

Use Command Prompt:

```bat
.venv\Scripts\activate.bat
python -m uvicorn main:app --reload
```

Or update the execution policy for the current user:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

## Security Improvements for Production

The current project is suitable for learning and local development. Before production, add:

- Password hashing with bcrypt or Argon2
- Authentication and authorization
- HTTPS
- CORS configuration
- Environment-specific secrets
- Rate limiting
- Database migrations
- Logging and monitoring
- Automated unit and integration tests
- CSRF protection if cookies are used

Never store or transmit plain-text passwords in a production system.

## Interview Documentation

- [Full-stack project interview questions](FULLSTACK_PROJECT_INTERVIEW.md)
- [Python full-stack interview questions](PYTHON_FULLSTACK_INTERVIEW.md)
