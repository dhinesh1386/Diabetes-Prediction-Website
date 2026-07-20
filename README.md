# 🩺 Diabetes Prediction Website

A Machine Learning-powered web application that predicts whether a person is at risk of diabetes based on medical information. The application provides a simple, user-friendly interface where users can enter their health details and receive an instant prediction.

---

## 📌 Features

- 🔐 User Registration & Login
- 🤖 Machine Learning-based Diabetes Prediction
- 📊 Predicts diabetes risk from health parameters
- 💾 SQLite Database Integration
- 🎨 Clean and Responsive User Interface
- ⚡ Fast and Easy to Use

---

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask

### Machine Learning
- Scikit-learn
- Pandas
- NumPy
- Pickle

### Database
- SQLite

---

## 📂 Project Structure

```
Diabetes-Prediction-Website/
│
├── app.py
├── db_setup.py
├── train_models.py
├── requirements.txt
├── diabetes.csv
├── diabetes.db
│
├── models/
│   ├── model.pkl
│   └── models_and_transformers.pkl
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── predict.html
│   └── result.html
│
├── static/
│   └── css/
│       └── style.css
│
└── README.md
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/dhinesh1386/Diabetes-Prediction-Website.git
```

### 2. Navigate to the Project

```bash
cd Diabetes-Prediction-Website
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

---

## 📋 Input Parameters

The prediction model uses health-related information such as:

- Pregnancies
- Glucose Level
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

---

## 🎯 Future Improvements

- 📈 Improve model accuracy
- ☁️ Deploy on Render or Vercel
- 📊 Add prediction history dashboard
- 📱 Mobile-friendly UI
- 👨‍⚕️ Doctor consultation feature
- 📄 Download prediction reports



## 👨‍💻 Author

**Dhinesh R M**

🎓 B.Tech Artificial Intelligence & Data Science

GitHub: https://github.com/dhinesh1386

LinkedIn:www.linkedin.com/in/dhinesh-rm

---

## 📜 License

This project is developed for educational and learning purposes.
