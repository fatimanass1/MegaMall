
////////////////////////dashboard product page
  const modal = document.getElementById("addProductModal");
  const openBtn = document.getElementById("openModalBtn");
  const closeBtn = document.getElementById("closeModalBtn");
  const form = document.getElementById("addProductForm");
  const tableBody = document.querySelector(".mm-table tbody");
  let editingRow = null; 

  openBtn.onclick = () => {
    editingRow = null;
    form.reset();
    modal.classList.add("active");
  };

  closeBtn.onclick = () => modal.classList.remove("active");
  window.onclick = (e) => { if (e.target === modal) modal.classList.remove("active"); };

  document.addEventListener("click", (e) => {
    if (e.target.closest(".delete")) {
      const row = e.target.closest("tr");
      const productName = row.children[1].innerText;
      if (confirm(`Are you sure you want to delete "${productName}"?`)) {
        row.remove();
      }
    }
  });

  document.addEventListener("click", (e) => {
    if (e.target.closest(".edit")) {
      editingRow = e.target.closest("tr");
      const cells = editingRow.children;

      form.querySelector("input[type='text']").value = cells[1].innerText;
      form.querySelector("select").value = cells[2].innerText.toLowerCase();
      form.querySelector("input[type='number']").value = parseFloat(cells[3].innerText.replace("$",""));
      form.querySelectorAll("input[type='number']")[1].value = cells[4].innerText;

      modal.classList.add("active");
    }
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const name = form.querySelector("input[type='text']").value;
    const category = form.querySelector("select").value;
    const price = form.querySelector("input[type='number']").value;
    const stock = form.querySelectorAll("input[type='number']")[1].value;

    let statusClass = "available";
    let statusText = "In Stock";
    if (stock == 0) { statusClass = "out"; statusText = "Out of Stock"; }
    else if (stock < 6) { statusClass = "low"; statusText = "Low Stock"; }

    try {
      const response = await fetch("/add_product", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, category, price, stock })
      });

      const result = await response.json();
      console.log(result);
    } catch (err) {
      console.error("Connection to backend failed:", err);
    }

   if (editingRow) {

      editingRow.children[1].innerText = name;
      editingRow.children[2].innerText = category;
      editingRow.children[3].innerText = `$${price}`;
      editingRow.children[4].innerText = stock;
      editingRow.children[5].innerHTML = `<span class="status ${statusClass}">${statusText}</span>`;
    } else {
      const newRow = `
        <tr>
          <td><img src="{{ url_for('static', filename='images/products/default.jpg') }}" class="prod-img"></td>
          <td>${name}</td>
          <td>${category}</td>
          <td>$${price}</td>
          <td>${stock}</td>
          <td><span class="status ${statusClass}">${statusText}</span></td>
          <td>
            <button class="mini-btn edit"><i class="fa-solid fa-pen"></i></button>
            <button class="mini-btn delete"><i class="fa-solid fa-trash"></i></button>
          </td>
        </tr>
      `;
      tableBody.insertAdjacentHTML("beforeend", newRow);
    }

    modal.classList.remove("active");
    form.reset();
    editingRow = null;
  });


