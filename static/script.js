document.addEventListener('DOMContentLoaded', () => {
    // Populate the inventory list when the page loads
    fetchInventory();
});

async function fetchInventory() {
    const inventoryItems = [
      // Tops
      "White Cotton T-shirt",
      "Grey Knit Sweater",
      "Striped Button-up Shirt",
      "Blue Polo Shirt",
      "Red Graphic Hoodie",
      "Green Linen Shirt",
      "Black Maxi Dress",
      "Yellow Crop Top",

      // Bottoms
      "Blue Denim Jeans",
      "Brown Chinos",
      "Navy Blue Skirt",
      "White Pleated Skirt",
      "Khaki Cargo Pants",
      "Black Leggings",

      // Outerwear
      "Black Leather Jacket",
      "Beige Trench Coat",
      "Green Parka",
      "Denim Jacket",

      // Footwear
      "Black Ankle Boots",
      "White Sneakers",
      "Brown Leather Loafers",

      // Accessories
      "Red Scarf",
      "Brown Leather Belt",
      "Grey Beanie"
    ];

    const inventoryList = document.getElementById('inventoryList');
    inventoryItems.forEach(item => {
        const li = document.createElement('li');
        li.textContent = item;
        inventoryList.appendChild(li);
    });
}


async function submitPrediction() {
    const studentPredictionInput = document.getElementById('studentPrediction');
    const studentPrediction = studentPredictionInput.value.trim();

    if (!studentPrediction) {
        alert('Please enter your predicted outfit!');
        return;
    }

    try {
        const response = await fetch('/predict-outfit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ student_prediction: studentPrediction }),
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Something went wrong with the API call.');
        }

        const result = await response.json();

        document.getElementById('originalPredictionDisplay').innerHTML =
            `<strong>Your Prediction:</strong> ${result.original_prediction}`;
        document.getElementById('correctedOutfitDisplay').innerHTML =
            `<strong>Corrected Outfit:</strong> ${result.corrected_outfit.join(', ')}`;
        document.getElementById('accuracyScoreDisplay').innerHTML =
            `<strong>Accuracy Score:</strong> ${result.accuracy_score * 100}%`;
        document.getElementById('accuracyExplanationDisplay').innerHTML =
            `<strong>Explanation:</strong> ${result.accuracy_explanation}`;

    } catch (error) {
        console.error('Error:', error);
        alert('Failed to get prediction results: ' + error.message);
    }
}