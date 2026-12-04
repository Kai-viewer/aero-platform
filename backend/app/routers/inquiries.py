import hashlib, secrets
from typing import List
from fastapi import APIRouter, HTTPException, Depends, Cookie, Response, Request
from app.models import InquiryCreate, InquiryOut, InquiryReplyUpdate
from app.services import inquiry_service
from app.security import require_admin
router = APIRouter(prefix="/api/inquiries", tags=["inquiries"])
def owner_digest(token): return hashlib.sha256(token.encode()).hexdigest()
@router.get("", response_model=List[InquiryOut])
def get_inquiries(_admin = Depends(require_admin)):
    return inquiry_service.list_inquiries()
@router.get("/mine", response_model=List[InquiryOut])
def mine(aero_owner: str | None = Cookie(default=None)):
    return inquiry_service.list_inquiries(owner_digest(aero_owner)) if aero_owner else []
@router.post("", response_model=InquiryOut, status_code=201)
def post_inquiry(payload: InquiryCreate, response: Response, request: Request, aero_owner: str | None = Cookie(default=None)):
    token = aero_owner if aero_owner and len(aero_owner) >= 40 else secrets.token_urlsafe(32)
    try:
        result = inquiry_service.create_inquiry({**payload.model_dump(), "owner_hash": owner_digest(token)})
        response.set_cookie("aero_owner", token, httponly=True, secure=request.url.scheme == "https" or bool(__import__("os").environ.get("VERCEL")), samesite="lax", max_age=31536000)
        return result
    except ValueError as exc: raise HTTPException(status_code=400, detail=str(exc))
@router.patch("/{inquiry_id}", response_model=InquiryOut)
def patch_inquiry(inquiry_id: int, payload: InquiryReplyUpdate, _admin = Depends(require_admin)):
    updated = inquiry_service.reply_inquiry(inquiry_id, status=payload.status, admin_reply=payload.admin_reply)
    if not updated: raise HTTPException(status_code=404, detail="找不到該筆詢價單")
    return updated
