# DiaPredictAI - Simplified Diabetes Prediction App

DiaPredictAI is an intermediate-level, web-based healthcare application that predicts the likelihood of diabetes and calculates a patient risk percentage. The project has been simplified to run on a single machine learning model (Random Forest Classifier), with a streamlined Flask backend and a clean HTML form-driven frontend.

---

## 🌟 Key Features

1. **Random Forest Classifier**: Uses a single Random Forest model to predict class outcomes (Diabetic / Non-Diabetic) and compute risk probabilities (0-100%).
2. **Simplified Flask Backend**: Standard HTML form POST values directly handle predictions, database storage, and template delivery. 
3. **Relational Database Logging**: Tracks and saves patient record outcomes in an SQLite database.
4. **Personalized Recommendations**: Dynamically renders health suggestions on the results page based on elevated physiological values (Glucose, BMI, Blood Pressure, etc.).
5. **No JavaScript Charts or AJAX**: Clean HTML/CSS form-driven interfaces make the codebase extremely easy to understand, debug, and explain.

---

## 📊 Dataset Features & Clinical Attributes

The application processes eight clinical factors from the **Pima Indians Diabetes Database**:

* **Pregnancies**: Number of times pregnant.
* **Glucose Level**: 2-Hour post-meal oral glucose tolerance test.
* **Blood Pressure**: Diastolic blood pressure reading (mm Hg).
* **Skin Thickness**: Triceps skinfold thickness (mm).
* **Insulin Level**: 2-Hour serum insulin (mu U/ml).
* **BMI (Body Mass Index)**: Weight in kg divided by height in meters squared.
* **Diabetes Pedigree Function (DPF)**: Family history pedigree index.
* **Age**: Patient age in years.

---

## 📁 Directory Structure

```
d:\project\diabetes\
│   app.py                  # Main Flask server application
│   db_setup.py             # Script to initialize SQLite database tables
│   train_models.py         # ML preprocessing, scaling, and Random Forest training
│   requirements.txt        # Python package dependencies
│   README.md               # Project documentation
│   diabetes.csv            # Cached PIMA dataset CSV file
│   diabetes.db             # SQLite database file
│
├───models/
│       model.pkl           # Serialized scaler, imputer, and Random Forest model
│
└───templates/
        base.html           # Shared layout layout with navbar and footer
        login.html          # Authentication login panel
        register.html       # Authentication registration panel
        predict.html        # Diagnostics metrics input form
        result.html         # Diagnostic results and recommendations
```

---

## 🚀 Setup & Launch Instructions

### 1. Install Dependencies
Ensure Python is installed, then run:
```powershell
pip install -r requirements.txt
```

### 2. Train the Model (Generate `model.pkl`)
Run the ML pipeline. This downloads the dataset, handles zero imputation using medians, standardizes the metrics, trains the Random Forest classifier, and saves it:
```powershell
python train_models.py
```

### 3. Initialize SQLite Database
Create tables for logging user sessions and prediction logs:
```powershell
python db_setup.py
```

### 4. Start the Application Server
Run the Flask server:
```powershell
python app.py
```
Open your browser and navigate to: [**http://127.0.0.1:5000/**](http://127.0.0.1:5000/)

---

## 🔑 Default Test Accounts

Use these pre-configured user credentials to evaluate the app:

| Username | Password | Role | Privileges |
| :--- | :--- | :--- | :--- |
| **`user`** | `user123` | Standard User | Run predictions, save logs. |
| **`admin`** | `admin123` | Standard User | Run predictions, save logs. |
