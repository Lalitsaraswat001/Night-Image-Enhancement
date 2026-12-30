
const imageInput = document.getElementById("imageInput");
const dropArea = document.getElementById("dropArea");
const selectedFile = document.getElementById("selectedFile");
const enhanceBtn = document.getElementById("enhanceBtn");
const loader = document.getElementById("loader");

const emptyState = document.getElementById("emptyState");
const comparison = document.getElementById("comparison");

const originalImage = document.getElementById("originalImage");
const enhancedImage = document.getElementById("enhancedImage");

const enhancedLayer = document.getElementById("enhancedLayer");
const comparisonSlider = document.getElementById("comparisonSlider");
const comparisonLine = document.getElementById("comparisonLine");

const downloadBtn = document.getElementById("downloadBtn");

const uploadPreview = document.getElementById("uploadPreview");
const previewImage = document.getElementById("previewImage");
const previewName = document.getElementById("previewName");

let selectedImage = null;
let previewURL = null;

const allowedTypes = [
    "image/jpeg",
    "image/png",
    "image/webp"
];

function selectImage(file) {
    if (!file) return;

    if (!allowedTypes.includes(file.type)) {
        alert("Please select a JPG, PNG or WEBP image.");
        return;
    }

    if (file.size > 10 * 1024 * 1024) {
        alert("Image size must be below 10 MB.");
        return;
    }

    selectedImage = file;

    if (previewURL) {
        URL.revokeObjectURL(previewURL);
    }

    previewURL = URL.createObjectURL(file);

    previewImage.src = previewURL;
    previewName.textContent = file.name;

    uploadPreview.hidden = false;

    selectedFile.textContent =
        `${file.name} (${(file.size / 1024 / 1024).toFixed(2)} MB)`;

    enhanceBtn.disabled = false;
    enhanceBtn.innerHTML = "<span>✦</span> Enhance Image";

    emptyState.hidden = false;
    comparison.hidden = true;
}

imageInput.addEventListener("change", (event) => {
    selectImage(event.target.files[0]);
});

dropArea.addEventListener("dragover", (event) => {
    event.preventDefault();
    dropArea.classList.add("dragging");
});

dropArea.addEventListener("dragleave", () => {
    dropArea.classList.remove("dragging");
});

dropArea.addEventListener("drop", (event) => {
    event.preventDefault();

    dropArea.classList.remove("dragging");

    const file = event.dataTransfer.files[0];

    selectImage(file);
});

enhanceBtn.addEventListener("click", async () => {
    if (!selectedImage) {
        alert("Please select an image first.");
        return;
    }

    const formData = new FormData();
    formData.append("image", selectedImage);

    enhanceBtn.disabled = true;
    enhanceBtn.textContent = "Processing...";

    loader.hidden = false;
    emptyState.hidden = false;
    comparison.hidden = true;

    try {
        const response = await fetch("/api/enhance", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.message || "Enhancement failed");
        }

        originalImage.src = data.original_image;
        enhancedImage.src = data.enhanced_image;

        await Promise.all([
            originalImage.decode(),
            enhancedImage.decode()
        ]);

        emptyState.hidden = true;
        comparison.hidden = false;

        comparisonSlider.value = 50;
        updateComparison(50);

        downloadBtn.href = data.enhanced_image;

    } catch (error) {
        console.error(error);
        alert(error.message || "Something went wrong.");

    } finally {
        loader.hidden = true;

        enhanceBtn.disabled = !selectedImage;
        enhanceBtn.innerHTML = "<span>✦</span> Enhance Image";
    }
});

function updateComparison(value) {
    const percentage = Number(value);

    enhancedLayer.style.clipPath =
        `inset(0 ${100 - percentage}% 0 0)`;

    comparisonLine.style.left = `${percentage}%`;
}

comparisonSlider.addEventListener("input", (event) => {
    updateComparison(event.target.value);
});
