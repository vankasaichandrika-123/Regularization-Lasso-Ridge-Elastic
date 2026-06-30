from flask import Flask, render_template, request
import pickle
import pandas as pd
import sys

app = Flask(__name__)

# ===========================
# Load Models
# ===========================

try:
    with open("Ridge_Model.pkl", "rb") as f:
        ridge_model = pickle.load(f)

    with open("Lasso_Model.pkl", "rb") as f:
        lasso_model = pickle.load(f)

    with open("ElasticNet_Model.pkl", "rb") as f:
        elastic_model = pickle.load(f)

except FileNotFoundError:

    ridge_model = None
    lasso_model = None
    elastic_model = None

    print("Model file not found.")

except Exception:

    ridge_model = None
    lasso_model = None
    elastic_model = None

    err_type, err_msg, err_line = sys.exc_info()

    print(
        f"Error from line {err_line.tb_lineno} "
        f"due to {err_type.__name__} "
        f"reason was {err_msg}"
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        model_name = request.form["model"]

        # Example only
        feature = float(request.form["feature"])

        sample = pd.DataFrame({
            "feature": [feature]
        })

        if model_name == "ridge":
            prediction = ridge_model.predict(sample)

        elif model_name == "lasso":
            prediction = lasso_model.predict(sample)

        else:
            prediction = elastic_model.predict(sample)

        if prediction.ndim == 2:
            result = float(prediction[0][0])
        else:
            result = float(prediction[0])

        return render_template(
            "index.html",
            prediction_text=f"{result:.2f}"
        )

    except Exception as e:

        return render_template(
            "index.html",
            prediction_text=str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)