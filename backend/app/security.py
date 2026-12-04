import base64, hashlib, hmac, os, secrets, time
from fastapi import Cookie, HTTPException

if os.getenv("VERCEL") and (not os.getenv("SESSION_SECRET") or not os.getenv("DATABASE_URL") or os.getenv("ADMIN_PASSWORD", "") in ("", "aero123")):
    raise RuntimeError("公開部署需要 DATABASE_URL、SESSION_SECRET 和非預設 ADMIN_PASSWORD")
SESSION_SECRET = os.getenv("SESSION_SECRET") or secrets.token_urlsafe(48)

def hash_password(password):
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 310000).hex()
    return f"pbkdf2_sha256$310000${salt}${digest}"

def verify_password(password, encoded):
    try:
        algorithm, count, salt, digest = encoded.split("$")
        if algorithm != "pbkdf2_sha256": return False
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), int(count)).hex()
        return hmac.compare_digest(actual, digest)
    except (ValueError, TypeError): return False

def sign_session(user):
    payload = f"{user['username']}|{user['role']}|{int(time.time())+28800}"
    data = base64.urlsafe_b64encode(payload.encode()).decode()
    mac = hmac.new(SESSION_SECRET.encode(), data.encode(), hashlib.sha256).hexdigest()
    return data + "." + mac

def session_user(aero_session: str | None = Cookie(default=None)):
    try:
        data, signature = aero_session.rsplit(".", 1)
        expected = hmac.new(SESSION_SECRET.encode(), data.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(signature, expected): raise ValueError()
        name, role, expiry = base64.urlsafe_b64decode(data.encode()).decode().split("|")
        if int(expiry) < time.time() or role not in ("admin", "customer"): raise ValueError()
        return {"username": name, "role": role}
    except (ValueError, AttributeError, UnicodeError):
        raise HTTPException(status_code=401, detail="請先登入")

def require_admin(user = __import__("fastapi").Depends(session_user)):
    if user["role"] != "admin": raise HTTPException(status_code=403, detail="需要管理員權限")
    return user
