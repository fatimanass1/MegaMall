document.addEventListener("DOMContentLoaded", () => {
    const navbarSearch = document.getElementById("navbarSearch");
    const navbarSearchBtn = document.getElementById("navbarSearchBtn");

    if (navbarSearch && navbarSearchBtn) {
        function goToProductsSearch() {
            const term = navbarSearch.value.trim();
            // go to /products?search=TERM
            window.location.href = `/products?search=${encodeURIComponent(term)}`;
        }

        navbarSearchBtn.addEventListener("click", goToProductsSearch);

        navbarSearch.addEventListener("keyup", (e) => {
            if (e.key === "Enter") {
                goToProductsSearch();
            }
        });
    }
});