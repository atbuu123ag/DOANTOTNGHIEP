const form = document.getElementById('uploadForm');
const imageInput = document.getElementById('imageInput');
const imagePreview = document.getElementById('imagePreview');
const previewImg = document.getElementById('previewImg');
const removeBtn = document.getElementById('removeBtn');
const submitBtn = document.getElementById('submitBtn');
const loadingSpinner = document.getElementById('loadingSpinner');
const resultSection = document.getElementById('resultSection');
const errorSection = document.getElementById('errorSection');
const resultLabel = document.getElementById('resultLabel');
const resultConfidence = document.getElementById('resultConfidence');
const errorMsg = document.getElementById('errorMsg');

const API_URL = 'http://localhost:5000/api/predict';

// Handle file input change
imageInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) {
        displayPreview(file);
    }
});

// Display image preview
function displayPreview(file) {
    const reader = new FileReader();
    reader.onload = (e) => {
        previewImg.src = e.target.result;
        imagePreview.classList.remove('hidden');
        errorSection.classList.add('hidden');
        resultSection.classList.add('hidden');
    };
    reader.readAsDataURL(file);
}

// Remove image
removeBtn.addEventListener('click', () => {
    imageInput.value = '';
    imagePreview.classList.add('hidden');
    resultSection.classList.add('hidden');
    errorSection.classList.add('hidden');
});

// Handle form submission
form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const file = imageInput.files[0];
    if (!file) {
        showError('Please select an image');
        return;
    }

    // Validate file size (max 10MB)
    if (file.size > 10 * 1024 * 1024) {
        showError('Image size must be less than 10MB');
        return;
    }

    // Validate file type
    if (!['image/jpeg', 'image/png', 'image/jpg'].includes(file.type)) {
        showError('Please upload a valid image (JPG or PNG)');
        return;
    }

    await analyzeImage(file);
});

// Analyze image
async function analyzeImage(file) {
    const formData = new FormData();
    formData.append('image', file);

    loadingSpinner.classList.remove('hidden');
    resultSection.classList.add('hidden');
    errorSection.classList.add('hidden');
    submitBtn.disabled = true;

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            body: formData,
            headers: {
                'Accept': 'application/json'
            }
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Failed to analyze image');
        }

        const result = await response.json();
        displayResult(result);
    } catch (error) {
        showError(error.message || 'Error connecting to server. Make sure backend is running.');
        console.error('Error:', error);
    } finally {
        loadingSpinner.classList.add('hidden');
        submitBtn.disabled = false;
    }
}

// Display result
function displayResult(result) {
    const label = result.label === 'Deepfake' ? '⚠️ DEEPFAKE' : '✅ REAL';
    const confidence = (result.confidence * 100).toFixed(2);
    
    resultLabel.textContent = label;
    resultConfidence.textContent = `Confidence: ${confidence}%`;
    
    resultSection.classList.remove('hidden');
    errorSection.classList.add('hidden');
}

// Show error
function showError(message) {
    errorMsg.textContent = message;
    errorSection.classList.remove('hidden');
    resultSection.classList.add('hidden');
}

// Drag and drop support
document.addEventListener('dragover', (e) => {
    e.preventDefault();
    document.querySelector('.upload-label').style.borderColor = '#764ba2';
    document.querySelector('.upload-label').style.backgroundColor = '#f0f0f0';
});

document.addEventListener('dragleave', (e) => {
    document.querySelector('.upload-label').style.borderColor = '#667eea';
    document.querySelector('.upload-label').style.backgroundColor = '#f9f9f9';
});

document.addEventListener('drop', (e) => {
    e.preventDefault();
    document.querySelector('.upload-label').style.borderColor = '#667eea';
    document.querySelector('.upload-label').style.backgroundColor = '#f9f9f9';
    
    const file = e.dataTransfer.files[0];
    if (file && file.type.startsWith('image/')) {
        imageInput.files = e.dataTransfer.files;
        displayPreview(file);
    }
});
