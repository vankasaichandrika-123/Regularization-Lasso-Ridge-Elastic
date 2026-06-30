# Regularization-Lasso-Ridge-Elastic
# 🏠 House Price Prediction using Regularization (Ridge, Lasso & ElasticNet)

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-green)
![License](https://img.shields.io/badge/License-MIT-red)

---

# 📖 Project Overview

This project demonstrates **Regularization Techniques** in Machine Learning using the **KC House Price Dataset**.

The objective is to predict house prices using three popular regularization algorithms:

- Ridge Regression (L2 Regularization)
- Lasso Regression (L1 Regularization)
- ElasticNet Regression (Combination of L1 & L2)

The project also includes a Flask web application for predicting house prices using the trained model.

---

# 🎯 Problem Statement

Predict the selling price of a house based on its features such as:

- Bedrooms
- Bathrooms
- Living Area
- Lot Area
- Floors
- Waterfront
- View
- Condition
- Grade
- Year Built
- Location
- Other House Features

Since the dataset contains many features, regularization techniques are used to reduce overfitting and improve model generalization.

---

# 📊 Dataset Information

**Dataset Name**

KC House Price Dataset

### Target Variable

```
Price
```

### Input Features

- Bedrooms
- Bathrooms
- Sqft Living
- Sqft Lot
- Floors
- Waterfront
- View
- Condition
- Grade
- Sqft Above
- Sqft Basement
- Year Built
- Year Renovated
- Zipcode
- Latitude
- Longitude
- Sqft Living15
- Sqft Lot15

---

# 📈 Project Workflow

```
Dataset
      │
      ▼
Data Preprocessing
      │
      ▼
Feature Selection
      │
      ▼
Train Test Split
      │
      ▼
Linear Regression
      │
      ▼
Ridge Regression
      │
      ▼
Lasso Regression
      │
      ▼
ElasticNet Regression
      │
      ▼
Model Evaluation
      │
      ▼
House Price Prediction
      │
      ▼
Save Model (.pkl)
      │
      ▼
Flask Web Application
      │
      ▼
Deployment
```

---

# 🤖 Machine Learning Algorithms

## 1️⃣ Linear Regression

Linear Regression builds a relationship between input variables and output variables using a straight-line equation.

Formula

```
Y = mX + c
```

---

## 2️⃣ Ridge Regression (L2 Regularization)

Ridge Regression reduces model complexity by adding an L2 penalty to the loss function.

Advantages

- Prevents Overfitting
- Reduces Large Coefficients
- Improves Generalization
- Handles Multicollinearity

Formula

```
Loss = RSS + λ Σβ²
```

---

## 3️⃣ Lasso Regression (L1 Regularization)

Lasso Regression performs feature selection by shrinking unnecessary coefficients to zero.

Advantages

- Automatic Feature Selection
- Removes Irrelevant Features
- Prevents Overfitting
- Produces Simpler Models

Formula

```
Loss = RSS + λ Σ|β|
```

---

## 4️⃣ ElasticNet Regression

ElasticNet combines Ridge and Lasso penalties.

Advantages

- Feature Selection
- Handles Multicollinearity
- Stable Predictions
- Better Generalization

Formula

```
Loss = RSS + λ₁Σ|β| + λ₂Σβ²
```

---

# 📊 Model Evaluation

The following evaluation metrics are used:

## R² Score

Measures how well the model fits the data.

```
R² = 1 - (SSres / SStot)
```

Higher values indicate better performance.

---

## Mean Squared Error (MSE)

```
MSE = (1/n) Σ(yactual − ypredicted)²
```

Lower values indicate better predictions.

---

## Root Mean Squared Error (RMSE)

```
RMSE = √MSE
```

RMSE represents prediction error in the same units as the target variable.

---

# 📈 Model Comparison

| Model | Purpose |
|--------|---------|
| Linear Regression | Baseline Model |
| Ridge Regression | Reduce Overfitting |
| Lasso Regression | Feature Selection |
| ElasticNet | Combination of Ridge & Lasso |

---

# 💾 Model Serialization

The trained model is saved using Pickle.

```python
import pickle

with open("Ridge_Model.pkl","wb") as f:
    pickle.dump(reg_ridge,f)
```

Similarly,

```
Lasso_Model.pkl
```

```
ElasticNet_Model.pkl
```

can also be saved.

---

# 🌐 Flask Application

The Flask application performs the following tasks:

- Loads Trained Model
- Accepts House Details
- Validates User Input
- Predicts House Price
- Displays Predicted Price

---

# 📂 Project Structure

```
House-Price-Regularization
│
├── app.py
├── Ridge_Model.pkl
├── requirements.txt
├── Procfile
├── runtime.txt
├── README.md
│
├── templates
│      └── index.html
│
├── static
│      └── css
│             └── style.css
│
└── Regularization.ipynb
```

---

# 🛠 Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-Learn
- Flask
- HTML5
- CSS3
- Bootstrap
- Pickle
- Git
- GitHub
- Render

---

# ⚙ Installation

Clone Repository

```bash
git clone https://github.com/your-username/House-Price-Regularization.git
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Application

```bash
python app.py
```

Open Browser

```
http://127.0.0.1:5000
```

---

# ☁ Deployment

This project is deployment-ready for Render.

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn app:app
```

---

# 🚀 Future Enhancements

- Hyperparameter Tuning
- Cross Validation
- Feature Engineering
- Data Visualization Dashboard
- Docker Deployment
- AWS Deployment
- CI/CD Integration

---

# 👩‍💻 Author

**Sai Chandrika Vanka**

Java Full Stack Developer | Machine Learning Enthusiast

📧 Email: **vankasaichandrika@gmail.com**

---

# ⭐ Support

If you found this project useful,

⭐ Star this Repository

🍴 Fork this Repository

📢 Share with Others

Happy Learning! 🚀
