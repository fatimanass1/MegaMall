document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("productSearch");
    const searchBtn = document.getElementById("searchBtn");
    const checkboxes = document.querySelectorAll(".search-box-filter input[type='checkbox']");
    const container = document.getElementById("products-list");
    const allproductsSection = document.getElementById("all-products");

    const filterBtn = document.getElementById("filter-btn");
    const filterMenu = document.getElementById("filter-menu");

    filterBtn.addEventListener("click", () => {
        filterMenu.classList.toggle("active");
    });

    function fetchproducts() {
        const search = searchInput.value.trim();
        const filters = [...checkboxes]
            .filter(cb => cb.checked)
            .map(cb => cb.value);

        // If search is empty -> show original list
        if (search === "" && filters.length === 0) {
            console.log("Showing all products");
            container.innerHTML = "";
            allproductsSection.style.display = "block";
            return;
        }

        allproductsSection.style.display = "none";

        const params = new URLSearchParams();
        params.append("search", search);
        filters.forEach(f => params.append("filters[]", f));

        fetch("/products/search?" + params.toString())
            .then(res => res.json())
            .then(data => renderproducts(data));
    }

    searchBtn.addEventListener("click", fetchproducts);

    searchInput.addEventListener("keyup", (e) => {
        if (e.key === "Enter") {
            fetchproducts();
        }
    });

    checkboxes.forEach(cb => cb.addEventListener("change", fetchproducts));

    function renderproducts(products) {
        container.innerHTML = "";

        if (!products || products.length === 0) {
            container.innerHTML = "<p>No products found.</p>";
            return;
        }

        products.forEach(product => {

            container.innerHTML += `
                <div class="products-card">
      <div class="content-wrapper">
        <a href="/product_page/${product.product_id}">
          <img src="${product.image_url}" alt="${product.name}">
          <h3>${product.name}</h3>
          <p>${product.description}</p>

          <div class="price-rating">
            <p class="pric" id="price">$${product.price}</p>
            <p class="rates"><i class="fa-solid fa-star"></i> 4.4</p>
          </div>
        </a>
      </div>

      <div class="card-btn">
        <button
          class="add"
          data-product-id="${product.product_id}"
          data-i18n="btn_add_to_cart"
        >
          Add To Cart
        </button>
      </div>
    </div>
            `;
        });
    }
    if (searchInput && searchInput.value.trim() !== "") {
        // user came from navbar with ?search=...
        fetchproducts();
    }

});


