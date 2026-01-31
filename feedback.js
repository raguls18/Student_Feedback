document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("feedbackForm");

    if (!form) {
        console.log("Form not found");
        return;
    }

    form.addEventListener("submit", function (e) {
        e.preventDefault();

        const formData = new FormData(form);

        fetch("/student", {
            method: "POST",
            body: formData
        })
        .then(res => res.json())
        .then(data => {
            console.log(data);
            if (data.success) {
                window.location.href = "/thankyou";
            } else {
                alert("Submit failed");
            }
        })
        .catch(err => console.error(err));
    });
});



// Filter form auto-submit removed to allow manual application via button
// document.addEventListener("DOMContentLoaded", function () {
//     const deptSelect = document.getElementById("deptSelect");
//
//     if (deptSelect) {
//         deptSelect.addEventListener("change", function () {
//             document.getElementById("filterForm").submit();
//         });
//     }
// });

