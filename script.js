const fileInput = document.getElementById("fileInput");
const fileName = document.getElementById("fileName");

fileInput.addEventListener("change", function(){
    fileName.textContent = fileInput.files[0].name;
})


