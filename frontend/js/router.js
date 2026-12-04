function renderRoute() {
 const name = location.hash.slice(1).split("?")[0] || "products";
 const page = ["products", "inquiry", "admin"].includes(name) ? name : "products";
 document.querySelectorAll(".app-page").forEach(el => el.hidden = el.id !== `page-${page}`);
 document.querySelectorAll("[data-page]").forEach(el => { el.classList.toggle("active", el.dataset.page === page); if(el.dataset.page === page) el.setAttribute("aria-current", "page"); else el.removeAttribute("aria-current"); });
 if (page === "products") loadProducts();
 if (page === "inquiry") { loadProductOptions(); loadInquiries(); }
 if (page === "admin") {
  const user = getCurrentUser();
  if (user && user.role === "admin") { loadAdminProducts(); loadAdminInquiries(); }
  else {
   document.getElementById("admin-products-tbody").innerHTML = '<tr><td colspan="6">請先以管理員帳號登入。</td></tr>';
   document.getElementById("admin-inquiries-tbody").innerHTML = '<tr><td colspan="7">請先以管理員帳號登入。</td></tr>';
  }
 }
}
window.addEventListener("hashchange", renderRoute);
document.addEventListener("DOMContentLoaded", renderRoute);
