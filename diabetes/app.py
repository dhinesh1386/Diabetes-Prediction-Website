import os
import sqlite3
import pickle
import numpy as np
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "simplified_diabetes_risk_prediction_key_123"
DATABASE_PATH = "diabetes.db"
MODEL_PATH = "models/model.pkl"

# Global payload dictionary for ML resources
model_payload = None

def load_ml_resources():
    global model_payload
    if os.path.exists(MODEL_PATH):
        try:
            with open(MODEL_PATH, 'rb') as f:
                model_payload = pickle.load(f)
            print("Random Forest Classifier model loaded successfully!")
            return True
        except Exception as e:
            print(f"Error loading model file: {e}")
            return False
    else:
        print("Model file not found! Please run train_models.py first.")
        return False

# Load model resources on start
load_ml_resources()

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# ----------------- PAGE ROUTING -----------------

@app.route('/')
def index():
    # Landing redirects directly to predict if logged in, otherwise to login
    if 'user_id' in session:
        return redirect(url_for('predict'))
    return redirect(url_for('login'))

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if 'user_id' not in session:
        flash("Please log in to perform predictions.", "warning")
        return redirect(url_for('login'))
        
    if request.method == 'POST':
        if not model_payload:
            flash("Machine learning model is not loaded. Contact administrator.", "danger")
            return redirect(url_for('predict'))
            
        try:
            # Extract clinical values from standard HTML Form POST
            patient_name = request.form.get('patient_name', 'Anonymous Patient').strip() or "Anonymous Patient"
            pregnancies = int(request.form['pregnancies'])
            glucose = float(request.form['glucose'])
            blood_pressure = float(request.form['blood_pressure'])
            skin_thickness = float(request.form['skin_thickness'])
            insulin = float(request.form['insulin'])
            bmi = float(request.form['bmi'])
            dpf = float(request.form['dpf'])
            age = int(request.form['age'])
            
            raw_features = [pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, dpf, age]
            
            # Extract model elements
            imputer = model_payload['imputer']
            scaler = model_payload['scaler']
            model = model_payload['model']
            
            # Preprocess
            imputed = imputer.transform([raw_features])
            scaled = scaler.transform(imputed)
            
            # Run Random Forest Classifier prediction
            prediction_class = int(model.predict(scaled)[0])
            prediction_label = "Diabetic" if prediction_class == 1 else "Non-Diabetic"
            
            # Extract probability (confidence percentage)
            probabilities = model.predict_proba(scaled)[0]
            probability_score = float(probabilities[1]) # Probability of being diabetic
            
            # Compute Risk Percentage (0-100%) and Category
            risk_percentage = round(probability_score * 100)
            
            if risk_percentage < 30:
                risk_category = "Low Risk"
            elif risk_percentage <= 70:
                risk_category = "Moderate Risk"
            else:
                risk_category = "High Risk"
                
            # Log results in SQLite predictions database
            conn = get_db_connection()
            conn.execute("""
                INSERT INTO predictions 
                (user_id, patient_name, pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, dpf, age, 
                 prediction, probability, risk_score, risk_category)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (session['user_id'], patient_name, pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, dpf, age,
                  prediction_label, probability_score, float(risk_percentage), risk_category))
            conn.commit()
            conn.close()
            
            # Render clean result page with final score and advice
            return render_template('result.html', 
                                   patient_name=patient_name,
                                   verdict=prediction_label,
                                   percentage=risk_percentage,
                                   category=risk_category,
                                   glucose=glucose,
                                   bmi=bmi,
                                   bp=blood_pressure,
                                   age=age)
                                   
        except ValueError as e:
            flash(f"Data conversion error: Please input valid numerical details. Details: {e}", "danger")
            return redirect(url_for('predict'))
        except Exception as e:
            flash(f"An unexpected error occurred during analysis: {e}", "danger")
            return redirect(url_for('predict'))
            
    return render_template('predict.html')

# ----------------- AUTHENTICATION -----------------

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        
        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        conn.close()
        
        from werkzeug.security import check_password_hash
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            flash(f"Hello, {user['username']}! Access granted.", "success")
            return redirect(url_for('predict'))
        else:
            flash("Invalid username or password credentials.", "danger")
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        if password != confirm_password:
            flash("Confirmation password does not match.", "danger")
            return render_template('register.html')
            
        from werkzeug.security import generate_password_hash
        hashed_password = generate_password_hash(password)
        
        conn = get_db_connection()
        try:
            conn.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", 
                         (username, hashed_password, "user"))
            conn.commit()
            flash("Registration completed successfully! You can now log in.", "success")
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash("Username already exists. Please choose a different identifier.", "danger")
        finally:
            conn.close()
            
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash("Successfully signed out.", "info")
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
