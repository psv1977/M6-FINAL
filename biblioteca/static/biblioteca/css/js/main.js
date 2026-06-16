const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");
const rubricaBtn = document.getElementById("rubricaBtn");
const rubricaBox = document.getElementById("rubricaBox");

if (menuToggle && navLinks) {
    menuToggle.addEventListener("click", () => {
        navLinks.classList.toggle("active");
    });
}

if (rubricaBtn && rubricaBox) {
    rubricaBtn.addEventListener("click", () => {
        rubricaBox.classList.toggle("hidden");

        if (rubricaBox.classList.contains("hidden")) {
            rubricaBtn.textContent = "Ver criterios de evaluación";
        } else {
            rubricaBtn.textContent = "Ocultar criterios de evaluación";
        }
    });
}