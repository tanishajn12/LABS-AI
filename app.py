from flask import Flask, request, jsonify, render_template
from flask_cors import CORS  # To handle CORS issues between frontend and backend

app = Flask(__name__)
CORS(app)  

# Our inventory of  fashion pieces
FASHION_INVENTORY = [
    # Tops
    "White Cotton T-shirt",
    "Blue Denim Jeans",
    "Black Leather Jacket",
    "Grey Knit Sweater",
    "Striped Button-up Shirt",
    "Blue Polo Shirt",
    "Red Graphic Hoodie",
    "Green Linen Shirt",
    "Black Maxi Dress",
    "Yellow Crop Top",

    # Bottoms
    "Brown Chinos",
    "Navy Blue Skirt",
    "White Pleated Skirt",
    "Khaki Cargo Pants",
    "Black Leggings",

    # Outerwear
    "Beige Trench Coat",
    "Green Parka",
    "Denim Jacket",

    # Footwear
    "Black Ankle Boots",
    "White Sneakers",
    "Brown Leather Loafers",

    # Accessories
    "Red Scarf",
    "Brown Leather Belt",
    "Grey Beanie"
]



@app.route('/')
def index():
    """Renders the main frontend page."""
    return render_template('index.html')


@app.route('/predict-outfit', methods=['POST'])
def predict_outfit():
    """
    API endpoint to receive student predictions, correct them, and evaluate accuracy.
    """
    data = request.get_json()
    student_prediction_str = data.get('student_prediction', '')

    if not student_prediction_str:
        return jsonify({"error": "No student prediction provided."}), 400

    # 1. Parse Student Prediction
    predicted_items = [item.strip().lower() for item in student_prediction_str.split(',') if item.strip()]

    # 2. Correct Prediction (Find best matches from inventory)
    corrected_outfit = []
    matched_indices = set()  # Keep track of items already used

    for s_pred_item in predicted_items:
        best_match = None
        best_match_score = -1
        matched_item_index = -1

        for i, inv_item in enumerate(FASHION_INVENTORY):
            if i in matched_indices:
                continue

            inv_item_lower = inv_item.lower()

            # Exact or partial word match
            if any(word in inv_item_lower for word in s_pred_item.split()):
                if s_pred_item in inv_item_lower:
                    if s_pred_item == inv_item_lower and best_match_score < 2:
                        best_match = inv_item
                        best_match_score = 2
                        matched_item_index = i
                    elif best_match_score < 1:
                        best_match = inv_item
                        best_match_score = 1
                        matched_item_index = i
                elif best_match_score < 1:
                    best_match = inv_item
                    best_match_score = 1
                    matched_item_index = i

        if best_match:
            corrected_outfit.append(best_match)
            matched_indices.add(matched_item_index)

    # If no specific matches, suggest a fallback outfit
    accuracy_explanation = ""
    if not corrected_outfit and predicted_items:
        corrected_outfit = [FASHION_INVENTORY[0], FASHION_INVENTORY[1], FASHION_INVENTORY[2]]
        accuracy_explanation = (
            "Original prediction was too vague or didn't match inventory. "
            "Showing a diverse corrected outfit."
        )
        accuracy_score = 0.0
    else:
        # 3. Evaluate Accuracy
        accuracy_score = 0.0
        if predicted_items:
            matched_count = 0
            for s_pred_item in predicted_items:
                if any(
                    s_pred_item in c_item.lower() or
                    any(word in c_item.lower() for word in s_pred_item.split())
                    for c_item in corrected_outfit
                ):
                    matched_count += 1
            accuracy_score = matched_count / len(predicted_items)

        if accuracy_score == 1.0:
            accuracy_explanation = "Excellent! Your prediction was highly accurate and matched well with our inventory."
        elif accuracy_score >= 0.5:
            accuracy_explanation = "Good prediction! Most of your items found a match, but there were some differences."
        else:
            accuracy_explanation = "Your prediction had limited matches with our inventory. Consider reviewing available items."

    return jsonify({
        "original_prediction": student_prediction_str,
        "corrected_outfit": corrected_outfit,
        "accuracy_score": round(accuracy_score, 2),
        "accuracy_explanation": accuracy_explanation,
        "inventory": FASHION_INVENTORY
    })


if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)  # Avoid watchdog issue
