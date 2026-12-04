let draftItems = [];

async function loadProducts() {
  const category = document.getElementById("category-select").value;
  const keyword = document.getElementById("keyword-input").value.trim();

  const params = new URLSearchParams();
  params.set("active_only", "true");
  if (category && category !== "全部") {
    params.set("category", category);
  }
  if (keyword) {
    params.set("keyword", keyword);
  }

  const grid = document.getElementById("product-grid");
  grid.textContent = "載入中...";

  try {
    const res = await fetch(`${API_BASE}/api/products?${params.toString()}`);
    const products = await res.json();

    if (!products.length) {
      grid.innerHTML = "<p>找不到符合條件的產品。</p>";
      return;
    }

    grid.innerHTML = products
      .map(
        (p) => `
        <article class="product-card">
          <img src="${p.image_url}" alt="${escapeHtml(p.name)}" />
          <h3>${escapeHtml(p.name)}</h3>
          <div class="muted">編號：${p.id} ｜ 分類：${escapeHtml(p.category)}</div>
          <p>${escapeHtml(p.specs)}</p>
          <div class="price-text">NT$ ${p.price.toLocaleString()}</div>
          <div class="product-actions">
            <button type="button" class="button-secondary" data-add-product="${escapeHtml(p.id)}">加入暫存清單</button>
            <a class="button-link" href="#inquiry?product=${encodeURIComponent(p.id)}">立即詢價 <span aria-hidden="true">→</span></a>
          </div>
        </article>
      `
      )
      .join("");
    grid.querySelectorAll("[data-add-product]").forEach(button => button.addEventListener("click", () => {
      const item = products.find(product => product.id === button.dataset.addProduct);
      if (item) addToDraft(item.id, item.name, item.price);
    }));
  } catch (err) {
    grid.innerHTML = `<p style="color:red;">載入產品失敗：${err.message}</p>`;
  }
}

function addToDraft(id, name, price) {
  draftItems.push({ id, name, price });
  renderDraftList();
}

function renderDraftList() {
  const ul = document.getElementById("draft-list");
  if (!draftItems.length) {
    ul.innerHTML = '<li class="muted">尚未加入任何產品</li>';
    return;
  }
  ul.innerHTML = draftItems
    .map((item, idx) => `<li>#${idx + 1} [${escapeHtml(item.id)}] ${escapeHtml(item.name)} - NT$ ${item.price.toLocaleString()}</li>`)
    .join("");
}

document.addEventListener("DOMContentLoaded", () => {
  renderUserPanel();
  loadProducts();

  document.getElementById("btn-search").addEventListener("click", loadProducts);
  document.getElementById("category-select").addEventListener("change", loadProducts);
});
