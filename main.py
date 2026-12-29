from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, EmailStr, Field

import database


BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"


class UserCreate(BaseModel):
    firstname: str = Field(min_length=1, max_length=100)
    lastname: str = Field(min_length=1, max_length=100)
    emailid: EmailStr = Field(max_length=255)
    password: str = Field(min_length=6, max_length=255)


class UserUpdate(BaseModel):
    firstname: str = Field(min_length=1, max_length=100)
    lastname: str = Field(min_length=1, max_length=100)
    emailid: EmailStr = Field(max_length=255)
    password: str = Field(min_length=6, max_length=255)


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.initialize_database()
    yield


app = FastAPI(
    title="CRUD Users API",
    description="A simple single-page user CRUD application.",
    lifespan=lifespan,
)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/users")
def get_users(
    search: str | None = Query(default=None, max_length=255),
):
    return database.get_users(search)


@app.get("/api/users/{user_id}")
def get_user(user_id: int):
    user = database.get_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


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


@app.put("/api/users/{user_id}")
def update_user(user_id: int, user: UserUpdate):
    try:
        updated = database.update_user(
            user_id,
            user.firstname.strip(),
            user.lastname.strip(),
            str(user.emailid).strip(),
            user.password,
        )
    except database.DatabaseError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    if updated is None:
        raise HTTPException(status_code=404, detail="User not found")
    return updated


@app.delete("/api/users/{user_id}")
def delete_user(user_id: int):
    deleted = database.delete_user(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return {"deleted": True, "id": user_id}
