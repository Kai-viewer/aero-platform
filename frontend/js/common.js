const API_BASE = "";

function getCurrentUser() {
  try {
    return JSON.parse(localStorage.getItem("aero_user") || "null");
  } catch {
    return null;
  }
}

function renderUserPanel() {
  const container = document.getElementById("user-panel");
  if (!container) return;

  const user = getCurrentUser();
  if (user) {
    container.innerHTML = `
      <span>登入中：<strong>${escapeHtml(user.display_name)}</strong> (${escapeHtml(user.role)})</span>
      <button type="button" id="btn-logout">登出</button>
    `;
    document.getElementById("btn-logout").addEventListener("click", async () => {
      await fetch("/api/auth/logout", {method:"POST"});
      localStorage.removeItem("aero_user");
      renderUserPanel();
      renderRoute();
    });
  } else {
    container.innerHTML = `
      <input type="text" id="login-user" aria-label="帳號" autocomplete="username" placeholder="帳號" />
      <input type="password" id="login-pass" aria-label="密碼" autocomplete="current-password" placeholder="密碼" />
      <button type="button" id="btn-login">登入</button>
    `;
    document.getElementById("btn-login").addEventListener("click", async () => {
      const username = document.getElementById("login-user").value;
      const password = document.getElementById("login-pass").value;
      const res = await fetch(`${API_BASE}/api/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password }),
      });
      if (!res.ok) {
        const errData = await res.json();
        console.error("登入失敗 (DevTools 報錯):", res.status, errData);
        alert("登入失敗，請確認帳號與密碼。");
        return;
      }
      const userData = await res.json();
      localStorage.setItem("aero_user", JSON.stringify(userData));
      renderUserPanel();
      renderRoute();
    });
  }
}

function escapeHtml(value) {
 return String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;", "'":"&#39;"}[c]));
}
