// 1) طبّق الثيم قبل لا نفحص الأيقونة
if (localStorage.getItem("theme") === "dark") {
    document.body.classList.add("dark-theme");
}

// 2) بعد تحميل الصفحة بالكامل نعدل الأيقونة إذا موجودة
document.addEventListener("DOMContentLoaded", function () {
    const toggle = document.getElementById("themeToggle");
    if (toggle) {
        if (document.body.classList.contains("dark-theme")) {
            toggle.classList.remove("fa-moon");
            toggle.classList.add("fa-sun");
        }

        toggle.addEventListener("click", () => {
            document.body.classList.toggle("dark-theme");

            if (document.body.classList.contains("dark-theme")) {
                toggle.classList.remove("fa-moon");
                toggle.classList.add("fa-sun");
                localStorage.setItem("theme", "dark");
            } else {
                toggle.classList.remove("fa-sun");
                toggle.classList.add("fa-moon");
                localStorage.setItem("theme", "light");
            }
        });
    }
});
