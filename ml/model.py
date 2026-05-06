import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os

MODEL_PATH = "models/logistic_model.pkl"

def train_and_evaluate(csv_path):
    # Завантаження даних
    df = pd.read_csv(csv_path)
    X = df[['Attendance', 'Grades', 'Activity']]
    y = df['Passed']
    
    # Розбиття на навчальну та тестову вибірки
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # Навчання моделі логістичної регресії
    model = LogisticRegression()
    model.fit(X_train, y_train)
    
    # Прогнозування та оцінка
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    
    # Збереження моделі
    joblib.dump(model, MODEL_PATH)
    
    # Отримання важливості ознак (коефіцієнтів)
    feature_importances = np.abs(model.coef_[0])
    feature_names = X.columns.tolist()
    
    return acc, report, cm, feature_importances, feature_names

def predict_student(attendance, grades, activity):
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Модель не знайдено. Спочатку навчіть модель.")
    
    model = joblib.load(MODEL_PATH)
    # Здійснення прогнозу
    prediction = model.predict([[attendance, grades, activity]])[0]
    return int(prediction)
