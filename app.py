from flask import Flask, request, render_template, jsonify

# Create Flask App
app = Flask(__name__)


# ---------------- HOME PAGE ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- RISK PAGE ----------------
@app.route("/risk")
def risk():
    return render_template("risk.html")


# ---------------- ABOUT PAGE ----------------
@app.route("/about")
def about():
    return render_template("about.html")


# ---------------- DIABETES PREDICTION API ----------------
@app.route("/predict_chat", methods=["POST"])
def predict_chat():

    try:
        # Get JSON data from frontend
        data = request.get_json()

        glucose = float(data.get("glucose", 0))
        bloodpressure = float(data.get("bloodpressure", 0))
        bmi = float(data.get("bmi", 0))
        age = float(data.get("age", 0))
        familyhistory = float(data.get("familyhistory", 0))

        # Risk scoring logic
        risk_score = 0

        if glucose > 140:
            risk_score += 2

        if bmi > 30:
            risk_score += 1

        if age > 45:
            risk_score += 1

        if bloodpressure > 130:
            risk_score += 1

        if familyhistory == 1:
            risk_score += 1


        # Risk classification
        if risk_score >= 4:
            result = "⚠ High Risk of Diabetes"
            tips = "Consult a doctor immediately, maintain strict diet, and exercise regularly."

        elif risk_score >= 2:
            result = "⚠ Moderate Risk"
            tips = "Reduce sugar intake, exercise daily, and monitor glucose levels."

        else:
            result = "✅ Low Risk"
            tips = "Maintain a healthy lifestyle and balanced diet."


        # Return response to frontend
        return jsonify({
            "result": result,
            "tips": tips,
            "risk_score": risk_score
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })


# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)