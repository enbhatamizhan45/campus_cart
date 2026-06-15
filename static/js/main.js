document.addEventListener("DOMContentLoaded", function () {
    console.log("CampusCart frontend loaded ✅");

    // Confirm before dangerous actions (delete, remove, etc.)
    const dangerLinks = document.querySelectorAll("a.danger, .btn.danger");
    dangerLinks.forEach(function (link) {
        link.addEventListener("click", function (e) {
            const ok = confirm("Are you sure you want to perform this action?");
            if (!ok) {
                e.preventDefault();
            }
        });
    });
});
