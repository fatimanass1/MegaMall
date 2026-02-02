
const filterBtn = document.getElementById('filter-btn');
const filterMenu = document.getElementById('filter-menu');
if (filterBtn && filterMenu) {
  filterBtn.addEventListener('click', () => filterMenu.classList.toggle('active'));
  document.addEventListener('click', (e) => {
    if (!filterBtn.contains(e.target) && !filterMenu.contains(e.target)) {
      filterMenu.classList.remove('active');
    }
  });
}

//  تلوين خيارات الفلتر إذا تم اختيارها
const options = document.querySelectorAll('.option');
options.forEach(option => {
  const checkbox = option.querySelector('input[type="checkbox"]');
  if (checkbox) {
    checkbox.addEventListener('change', () => {
      if (checkbox.checked) option.classList.add('selected');
      else option.classList.remove('selected');
    });
  }
});

//  حركة تسجيل الدخول / التسجيل 
const signUpBtn = document.getElementById('signUpBtn');
const signInBtn = document.getElementById('signInBtn');
const container = document.querySelector('.sign-ric');

if (signUpBtn && signInBtn && container) {
  signUpBtn.addEventListener('click', () => container.classList.add('active'));
  signInBtn.addEventListener('click', () => container.classList.remove('active'));
}

// //  التحكم بزر إضافة للعربة
// const buttons = document.querySelectorAll('.add');
// if (buttons.length) {
//   buttons.forEach(button => {
//     button.addEventListener('click', (e) => {
//       e.preventDefault();
//       const productId = button.dataset.id;
//       checkLogin(productId);
//     });
//   });
// }

//  التحقق من تسجيل الدخول 
function checkLogin(productId) {
  fetch('/check_login')
    .then(response => response.json())
    .then(data => {
      if (data.logged_in) addToCart(productId);
      else {
        const popup = document.querySelector('.sign-ric');
        if (popup) popup.style.display = 'flex';
      }
    })
    .catch(error => console.error('حدث خطأ:', error));
}

// // المفروض هنا يتعامل وياه الباك بعدين
// function addToCart(productId) {
//   fetch(`/add_to_cart/${productId}`, { method: 'POST' })
//     .catch(err => console.error('addToCart error:', err));
// }

//  /// add to cart
// document.addEventListener("DOMContentLoaded", () => {
//     const buttons = document.querySelectorAll(".add");

//     buttons.forEach(btn => {
//         btn.addEventListener("click", async () => {
//             const productId = btn.dataset.productId;

//             try {
//                 const response = await fetch("/cart/add_item", {
//                     method: "POST",
//                     headers: {
//                         "Content-Type": "application/json"
//                     },
//                     body: JSON.stringify({
//                         product_id: productId,
//                         quantity: 1
//                     })
//                 });

//                 // Detect Flask-Login redirect (status == 200 BUT returns HTML instead of JSON)
//                 const contentType = response.headers.get("content-type");

//                 // If HTML returned instead of JSON → user was redirected to login
//                 if (contentType && contentType.includes("text/html")) {
//                     window.location.href = "/auth/?next=" + encodeURIComponent(window.location.pathname);
//                     return;
//                 }

//                 // Now safely parse JSON
//                 const result = await response.json();

//                 if (result.login_required) {
//                     window.location.href = "/auth/?next=" + encodeURIComponent(window.location.pathname);
//                     return;
//                 }

//                 if (result.success) {
//                     alert("Added to cart!");
//                 } else {
//                     alert(result.error || "Error adding item");
//                 }

//             } catch (error) {
//                 console.error("Add to cart error:", error);
//             }
//         });
//     });
// });
document.addEventListener("DOMContentLoaded", function () {
  const avatarBtn = document.getElementById("userAvatarBtn");
  const dropdown = document.getElementById("userDropdown");

  if (avatarBtn && dropdown) {
    // فتح/غلق القائمة عند الضغط على الأفاتار
    avatarBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      dropdown.classList.toggle("show");
    });

    // إغلاق القائمة عند الضغط خارجها
    document.addEventListener("click", function () {
      dropdown.classList.remove("show");
    });
  }
});

