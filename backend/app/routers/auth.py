from fastapi import APIRouter, HTTPException, Response, Request
from app.models import LoginRequest, UserOut
from app.repositories import user_repo
from app.security import sign_session
router = APIRouter(prefix="/api/auth", tags=["auth"])
@router.post("/login", response_model=UserOut)
def login(payload: LoginRequest, response: Response, request: Request):
    user = user_repo.find_user(payload.username.strip(), payload.password)
    if not user: raise HTTPException(status_code=401, detail="帳號或密碼錯誤")
    response.set_cookie("aero_session", sign_session(user), httponly=True, secure=request.url.scheme == "https" or bool(__import__("os").environ.get("VERCEL")), samesite="lax", max_age=28800)
    return user
@router.post("/logout")
def logout(response: Response):
    response.delete_cookie("aero_session")
    return {"ok": True}
