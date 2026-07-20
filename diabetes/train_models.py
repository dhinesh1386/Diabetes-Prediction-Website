import os
import urllib.request
import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

# Dataset path configurations
DATASET_URL = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.csv"
DATASET_PATH = "diabetes.csv"
MODELS_DIR = "models"
MODEL_SAVE_PATH = os.path.join(MODELS_DIR, "model.pkl")

def download_dataset():
    if not os.path.exists(DATASET_PATH):
        print(f"Downloading dataset from {DATASET_URL}...")
        try:
            urllib.request.urlretrieve(DATASET_URL, DATASET_PATH)
            print("Download completed successfully!")
        except Exception as e:
            print(f"Error downloading dataset: {e}")
            sys.exit(1)
    else:
        print("Dataset already exists locally.")

def train_and_save():
    download_dataset()
    
    # Load dataset features
    columns = [
        'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 
        'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome'
    ]
    df = pd.read_csv(DATASET_PATH, names=columns)
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns.")
    
    # Replace zeros (biological anomalies) with NaN for imputation
    zero_cols = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    for col in zero_cols:
        df[col] = df[col].replace(0, np.nan)
        
    X = df.drop(columns=['Outcome'])
    y = df['Outcome']
    
    # Stratified Train-Test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Fit simple median imputer
    imputer = SimpleImputer(strategy='median')
    X_train_imputed = imputer.fit_transform(X_train)
    X_test_imputed = imputer.transform(X_test)
    
    # Fit feature scaling standardizer
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train_imputed)
    X_test_scaled = scaler.transform(X_test_imputed)
    
    # Train a single Random Forest Classifier
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    print(f"Model Training complete.")
    print(f"Test Accuracy: {acc * 100:.2f}%")
    print(f"Test F1-Score: {f1:.4f}")
    
    # Ensure models directory exists
    os.makedirs(MODELS_DIR, exist_ok=True)
    
    # Bundle imputer, scaler, and estimator together
    payload = {
        'model': model,
        'imputer': imputer,
        'scaler': scaler,
        'feature_names': list(X.columns)
    }
    
    # Save payload to models/model.pkl
    with open(MODEL_SAVE_PATH, 'wb') as f:
        pickle.dump(payload, f)
        
    print(f"Saved imputer, scaler, and model to {MODEL_SAVE_PATH} successfully!")

if __name__ == "__main__":
    train_and_save()
