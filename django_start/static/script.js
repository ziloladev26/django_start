document.addEventListener("DOMContentLoaded", function () {
    const tugma = document.getElementById("tugma");
    const matn = document.getElementById("matn");

    if (tugma && matn) {
        tugma.addEventListener("click", function () {
            matn.textContent = "JavaScript muvaffaqiyatli ulandi va ishladi!";
        });
    }
});