document.addEventListener("DOMContentLoaded", () => {
  const cartContainer = document.getElementById("cart-items");
  const subtotalEl = document.getElementById("subtotal");
  const totalEl = document.getElementById("total");
  let cartItems = [];

  // --- Fetch Cart Data from Flask ---
  async function fetchCartData() {
    try {
      const response = await fetch("/cart/render");
      if (!response.ok) throw new Error("Failed to load cart data");
      cartItems = await response.json();
      renderCart();
    } catch (error) {
      console.error("Error fetching cart:", error);
    }
  }

  //  Success modal elements (OK button on order success)
  const successModal = document.getElementById("successModal");
  const closeSuccessBtn = document.querySelector(".close-success");

  if (successModal && closeSuccessBtn) {
    closeSuccessBtn.addEventListener("click", () => {
      successModal.style.display = "none";
      window.location.href = "/cart"; // reload cart page
    });
  }


  // --- Render Cart Items ---
  function renderCart() {
    cartContainer.innerHTML = "";
    // --- if cart is empty write that to user
    if (cartItems.length === 0) {
      cartContainer.innerHTML = `
        <div class="empty-cart">
          <p>Your cart is empty 🛒</p>
        </div>
      `;
      subtotalEl.textContent = "$0.00";
      totalEl.textContent = "$0.00";
      return;
    }
    cartItems.forEach(item => {
      const div = document.createElement("div");
      div.classList.add("cart-item");
      div.setAttribute("data-id", item.cart_item_id); // IMPORTANT
      div.setAttribute("data-price", item.price);

      div.innerHTML = `
        <img src="${item.image_url}" alt="${item.name}">
        <div class="item-details">
          <h4>${item.name}</h4>
          <p>Size: M</p>
          <p class="price">$${item.price}</p>
        </div>
        <div class="item-actions">
          <div class="quantity">
            <button class="minus">-</button>
            <span>${item.quantity}</span>
            <button class="plus">+</button>
          </div>
          <button class="remove">Remove</button>
        </div>
      `;
      cartContainer.appendChild(div);
    });
    attachEvents();
    updateTotals();
  }

  // --- Attach Event Listeners ---
  function attachEvents() {
    // PLUS button
    document.querySelectorAll(".plus").forEach(btn => {
      btn.addEventListener("click", async () => {
        const itemEl = btn.closest(".cart-item");
        const cartItemId = itemEl.dataset.id;
        const span = itemEl.querySelector(".quantity span");
        let newQty = parseInt(span.textContent) + 1;

        const success = await updateQuantity(cartItemId, newQty);
        if (success) {
          span.textContent = newQty;
          updateTotals();
        }
      });
    });

    // MINUS button
    document.querySelectorAll(".minus").forEach(btn => {
      btn.addEventListener("click", async () => {
        const itemEl = btn.closest(".cart-item");
        const cartItemId = itemEl.dataset.id;
        const span = itemEl.querySelector(".quantity span");
        let newQty = parseInt(span.textContent) - 1;

        if (newQty < 1) return; // prevent 0 or negative
        const success = await updateQuantity(cartItemId, newQty);
        if (success) {
          span.textContent = newQty;
          updateTotals();
        }
      });
    });

    // REMOVE button
    document.querySelectorAll(".remove").forEach(btn => {
      btn.addEventListener("click", async () => {
        const itemEl = btn.closest(".cart-item");
        const cartItemId = itemEl.dataset.id;

        if (confirm("Remove this item from your cart?")) {
          const response = await fetch("/cart/remove_item", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ cart_item_id: cartItemId }),
          });

          const data = await response.json();
          if (data.success) {
            itemEl.remove();
            updateTotals();
          } else {
            alert(data.error || "Error removing item");
          }
        }
      });
    });

    // DELIVERY cost radios
    const deliveryRadios = document.querySelectorAll("input[name='delivery']");
    deliveryRadios.forEach(radio => {
      radio.addEventListener("change", updateTotals);
    });
  }

  // --- Update Quantity in Flask ---
  async function updateQuantity(cartItemId, newQty) {
    try {
      const response = await fetch("/cart//update_item", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cart_item_id: cartItemId, quantity: newQty }),
      });

      const data = await response.json();
      if (!data.success) {
        alert(data.error || "Could not update item.");
        return false;
      }
      return true;
    } catch (error) {
      console.error("Error updating quantity:", error);
      return false;
    }
  }

  // --- Update Totals ---
  function updateTotals() {
    const checkedRadio = document.querySelector("input[name='delivery']:checked");
    let subtotal = 0;
    document.querySelectorAll(".cart-item").forEach(item => {
      const price = parseFloat(item.getAttribute("data-price"));
      const qty = parseInt(item.querySelector(".quantity span").textContent);
      subtotal += price * qty;
    });

    const deliveryCost = checkedRadio ? parseFloat(checkedRadio.value) : 0;
    const total = subtotal + deliveryCost;

    subtotalEl.textContent = `$${subtotal.toFixed(2)}`;
    totalEl.textContent = `$${total.toFixed(2)}`;
  }

  // --- Initialize ---
  fetchCartData();
});

// add to cart
document.addEventListener("DOMContentLoaded", () => {
  // Select all buttons with class="add"
  const addToCartButtons = document.querySelectorAll(".add");

  addToCartButtons.forEach(button => {
    button.addEventListener("click", async () => {
      // Get product id from data-product-id
      const productId = button.dataset.productId;

      const response = await fetch("/cart/add_item", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ product_id: productId, quantity: 1 })
      });

      // If user is NOT logged in, @login_required redirects to login HTML
      const contentType = response.headers.get("content-type") || "";

      if (!contentType.includes("application/json")) {
        // That means we got HTML (login page), so send user to login
        window.location.href = "/auth"; // change to your real login route if different
        return;
      }

      // If we reach here, it's real JSON from /cart/add_item
      const data = await response.json();

      if (data.success) {
        alert("✅ Added to cart!");
      } else {
        alert("⚠️ " + (data.error || "Something went wrong"));
      }
    });
  });
});
