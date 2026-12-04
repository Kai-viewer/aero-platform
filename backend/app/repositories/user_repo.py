from typing import Optional
from app.db import USE_POSTGRES, MEMORY_STORE, get_db_connection
from app.security import verify_password

def find_user(username: str, password: str) -> Optional[dict]:
    if USE_POSTGRES:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT username, display_name, role, password_hash FROM users WHERE username = %s", (username,))
                user = cur.fetchone()
    else:
        user = next((u for u in MEMORY_STORE["users"] if u["username"] == username), None)
    if not user or not verify_password(password, user.get("password_hash")): return None
    return {key: user[key] for key in ("username", "display_name", "role")}
