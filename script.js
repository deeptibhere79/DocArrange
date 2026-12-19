
const fileInput = document.getElementById("fileInput");
const fileName = document.getElementById("fileName");

fileInput.addEventListener("change", function() {

    const file = fileInput.files[0];

    if (!file) {
        fileName.textContent = "No file selected";
        return;
    }

    if (file.type === "image/jpeg" || file.type === "image/png") {
        fileName.textContent = file.name;
    } else {
        fileName.textContent = "Unsupported file type";
    }

});
