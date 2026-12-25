const fileInput = document.getElementById("fileInput");
const fileName = document.getElementById("fileName");
const status = document.getElementById("status");
const downloadBtn = document.getElementById("downloadBtn");

let selectedFile = null;
let pdfBlob = null;

// Backend URL
const API_URL = "http://127.0.0.1:8000/convert";

// File selection
fileInput.addEventListener("change", function () {

    selectedFile = fileInput.files[0];

    pdfBlob = null;
    downloadBtn.disabled = true;

    if (!selectedFile) {
        fileName.textContent = "No file selected";
        status.textContent = "";
        return;
    }

    const allowedTypes = [
        "image/jpeg",
        "image/png"
    ];

    if (!allowedTypes.includes(selectedFile.type)) {

        fileName.textContent = "Unsupported file type";
        status.textContent = "Please select JPG, JPEG or PNG.";

        selectedFile = null;
        fileInput.value = "";

        return;
    }

    fileName.textContent = selectedFile.name;
    status.textContent = "File selected successfully.";

});


// Convert image into PDF
downloadBtn.addEventListener("click", async function () {

    if (!selectedFile) {
        status.textContent = "Please select an image first.";
        return;
    }

    const formData = new FormData();

    formData.append("file", selectedFile);

    try {

        downloadBtn.disabled = true;
        downloadBtn.textContent = "Converting...";
        status.textContent = "Please wait. Converting your image...";

        const response = await fetch(API_URL, {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("PDF conversion failed.");
        }

        const contentType = response.headers.get("content-type");

        if (!contentType || !contentType.includes("application/pdf")) {
            throw new Error("Backend did not return a PDF.");
        }

        pdfBlob = await response.blob();

        status.textContent = "PDF generated successfully!";
        downloadBtn.textContent = "Download PDF";
        downloadBtn.disabled = false;
        

        

    } catch (error) {

        console.error(error);

        status.textContent = error.message;

    } finally {

        if (!pdfBlob) {
            downloadBtn.disabled = false;
            downloadBtn.textContent = "Download PDF";
        }

    }

});


// Download generated PDF
downloadBtn.addEventListener("click", function () {

    if (!pdfBlob) return;

    const pdfURL = URL.createObjectURL(pdfBlob);

    const link = document.createElement("a");

    link.href = pdfURL;
    link.download = "DocArrange.pdf";

    link.click();

    URL.revokeObjectURL(pdfURL);

});