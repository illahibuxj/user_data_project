from fastapi import FastAPI
from pydantic import BaseModel
import json
from pathlib import Path

app = FastAPI()

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "users.json"

# create data folder automatically if does not exit
DATA_FILE.parent.mkdir(parents=True, exist_ok=True)


class User(BaseModel):
    name: str
    age: int
    city: str


def load_users():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_users(users):
    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)


@app.post("/add_user")
def add_user(user: User):
    users = load_users()

    users.append(user.model_dump())

    save_users(users)

    return {
        "message": "User added successfully",
        "users": users
    }


@app.get("/users")
def get_users():
    return load_users()