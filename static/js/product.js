// Tabs interaction
const tabButtons = document.querySelectorAll(".tab-btn");
const tabContents = document.querySelectorAll(".tab-content");

tabButtons.forEach(btn => {
    btn.addEventListener("click", () => {

        // Remove active class from all buttons
        tabButtons.forEach(b => b.classList.remove("active"));

        // Add to clicked button
        btn.classList.add("active");

        // Hide all contents
        tabContents.forEach(tab => tab.classList.remove("active"));

        // Show selected content
        document.getElementById(btn.dataset.tab).classList.add("active");
    });
});