# FastAPI User CRUD

A single-page CRUD application built with HTML, CSS, JavaScript, FastAPI, and MySQL.

## Features

- Create, view, search, edit, and delete users on one page
- Simple MySQL functions in `database.py`
- Easy-to-read SQL queries
- Automatic database and table creation
- Responsive navigation and layout

## Database

Database name: `CRUD python`

Table name: `users`

| Column | Type |
|---|---|
| id | INT, primary key, auto increment |
| firstname | VARCHAR(100), required |
| lastname | VARCHAR(100), required |
| emailid | VARCHAR(255), required, unique |
| password | VARCHAR(255), required |

## Prerequisites

1. Install Python 3.10 or newer.
2. Install and start MySQL Server.
3. Create a MySQL login that can create databases and tables, or use the `root` account for local development.
4. Confirm MySQL is listening on port `3306`.

## Configure MySQL

Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your MySQL details:

```text
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=CRUD python
```

The application also creates the database and `users` table automatically. To create them manually, run:

```powershell
mysql -u root -p < schema.sql
```

## Install and Run

Open PowerShell in the project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn main:app --reload
```

If PowerShell blocks the virtual environment activation command, use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
pip install -r requirements.txt
uvicorn main:app --reload
```

Open:

- Application: http://127.0.0.1:8000/
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/api/health

These routes always serve a valid page or JSON response for normal use. API requests for an unknown user return a clear JSON `404` response rather than the application page.

## API Routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/api/users` | List or search users |
| GET | `/api/users/{id}` | Get one user |
| POST | `/api/users` | Create a user |
| PUT | `/api/users/{id}` | Update a user |
| DELETE | `/api/users/{id}` | Delete a user |

Example create request:

```json
{
  "firstname": "Roopa",
  "lastname": "Gasti",
  "emailid": "roopa@example.com",
  "password": "secret123"
}
```

## Stop the Server

Press `Ctrl+C` in the terminal.