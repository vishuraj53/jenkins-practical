from flask import Flask, render_template, request, url_for, redirect
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)  

class_names = ["Setosa", "Versicolor", "Virginica"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST","GET"])
def predict():
    if request.method == "POST":
        inp = [
            float(request.form["sepal_length"]),
            float(request.form["sepal_width"]),
            float(request.form["petal_length"]),
            float(request.form["petal_width"]),
        ]
        inp = np.array([inp])

        prediction = model.predict(inp)[0]

        result = class_names[prediction]

        return render_template(
            "prediction.html",
            prediction_text=f"Iris Flower Class: {result}"
        )
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)
    