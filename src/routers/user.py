from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/users", tags=["users"])

USERS = {
    1: {"id": 1, "name": "Ivan", "email": "ivan@example.com"},
    2: {"id": 2, "name": "Anna", "email": "anna@example.com"},
}


@router.get("/{user_id}")
def get_user(user_id: int):
    if user_id not in USERS:
        raise HTTPException(status_code=404, detail="User not found")
    return USERS[user_id]


@router.get("/")
def get_users():
    return list(USERS.values())


@router.post("/")
def create_user(user: dict):
    if "id" not in user or "name" not in user or "email" not in user:
        raise HTTPException(status_code=400, detail="Invalid user data")

    user_id = user["id"]

    if user_id in USERS:
        raise HTTPException(status_code=409, detail="User already exists")

    USERS[user_id] = user
    return user


@router.delete("/{user_id}")
def delete_user(user_id: int):
    if user_id not in USERS:
        raise HTTPException(status_code=404, detail="User not found")

    deleted_user = USERS.pop(user_id)
    return deleted_user
