from typing import Annotated
from urllib import response

import Response
from fastapi import APIRouter, Depends, HTTPException, status

from app.models.users import UserLogin

router = APIRouter(prefix="/user", tags=["user"])

@router.post("/register", status_code=status.HTTP_201_CREATED, response=UserResponse)
def register_user(payload: UserLogin) -> UserResponse:
    return

@router.post("/login", status_code=status.HTTP_200_OK)
def login_user(payload: UserLogin, response: Response) -> dict:
    pass