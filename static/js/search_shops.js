document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("shopSearch");
    const searchBtn = document.getElementById("searchBtn");
    const checkboxes = document.querySelectorAll(".search-box-filter input[type='checkbox']");
    const container = document.getElementById("shops-list");
    const allShopsSection = document.getElementById("all-shops");

    const filterBtn = document.getElementById("filter-btn");
    const filterMenu = document.getElementById("filter-menu");

    filterBtn.addEventListener("click", () => {
        filterMenu.classList.toggle("active");
    });

    function fetchShops() {
        const search = searchInput.value.trim();
        const filters = [...checkboxes]
            .filter(cb => cb.checked)
            .map(cb => cb.value);

        // If search is empty -> show original list
        if (search === "" && filters.length === 0) {
            console.log("Showing all shops");
            container.innerHTML = "";
            allShopsSection.style.display = "block";
            return;
        }

        allShopsSection.style.display = "none";

        const params = new URLSearchParams();
        params.append("search", search);
        filters.forEach(f => params.append("filters[]", f));

        fetch("/shops/search?" + params.toString())
            .then(res => res.json())
            .then(data => renderShops(data));
    }

    searchBtn.addEventListener("click", fetchShops);

    searchInput.addEventListener("keyup", (e) => {
        if (e.key === "Enter") {
            fetchShops();
        }
    });

    checkboxes.forEach(cb => cb.addEventListener("change", fetchShops));

    function renderShops(shops) {
        container.innerHTML = "";

        if (!shops || shops.length === 0) {
            container.innerHTML = "<p>No shops found.</p>";
            return;
        }

        shops.forEach(shop => {

            container.innerHTML += `
                <div class="featured-ric">
                    <div class="featured-card">
                        <a href="/shop_page/${shop.shop_id}">
                            <img src="${shop.image_url}" alt="${shop.name}">
                            <span class="discount-badge">${shop.badge || ''}</span>
                            <h3>${shop.name}</h3>
                            <p>${shop.category}</p>
                            <p2><i class="fa-solid fa-location-dot"></i> ${shop.address}</p2>
                        </a>
                        <p3><i class="fa-solid fa-star"></i> 4.9</p3>
                    </div>
                </div>
            `;
        });
    }

});


