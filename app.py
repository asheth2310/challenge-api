from flask import Flask, request, jsonify

app = Flask(__name__)

def is_relevant(current, prior):
    current = current.lower()
    prior = prior.lower()

    keywords = ["brain", "chest", "abdomen", "mri", "ct", "x-ray", "spine"]

    score = 0

    for word in keywords:
        if word in current and word in prior:
            score += 1

    return score >= 1

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    predictions = []

    for case in data["cases"]:
        current_desc = case["current_study"]["study_description"]

        for prior in case["prior_studies"]:
            prior_desc = prior["study_description"]

            pred = is_relevant(current_desc, prior_desc)

            predictions.append({
                "case_id": case["case_id"],
                "study_id": prior["study_id"],
                "predicted_is_relevant": pred
            })

    return jsonify({"predictions": predictions})

if __name__ == "__main__":
    app.run(port=8000)