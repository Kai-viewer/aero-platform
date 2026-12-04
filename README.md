# Aero 產品平台（Week 13 範例二）

原生 JavaScript SPA、FastAPI 與 PostgreSQL。頁面以 hash 路由切換，重整保留目前路由；詢價紀錄以瀏覽器 cookie 區分，清除 cookie 或更換瀏覽器後無法自動找回。

## 本機啟動

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd backend
uvicorn app.main:app --reload --port 8000
```

開啟 http://127.0.0.1:8000/。未設定 DATABASE_URL 時使用記憶體，重啟後清除。僅限本機教學的帳號：jack / merry：aero123；guest：guest123。

## 資料庫及部署

複製 `.env.example` 為 `.env`，設定 PostgreSQL / Neon 的 `DATABASE_URL`。部署環境必須設定 `DATABASE_URL`、長且隨機的 `SESSION_SECRET` 與非預設 `ADMIN_PASSWORD`，並妥善保存；程式啟動時會建立資料表和產品資料。第一次使用新管理密碼時會更新 jack、merry 的密碼。不要提交或公開 `.env`。

管理 API 要求有效的管理員登入 cookie；詢價單由另一個獨立的隨機 cookie 隔離。密碼以 PBKDF2 雜湊。清除瀏覽器 cookie 將失去對該瀏覽器原有詢價紀錄的存取，這是課堂範例，尚未提供跨裝置取回機制。

## 驗證

```bash
python tests/security_api.py
python -m unittest discover -s tests
```

本機瀏覽器已驗證商品展示、詢價送出及管理員登入；雲端資料庫、Vercel 部署與跨重啟持久化仍需實際環境驗證。
