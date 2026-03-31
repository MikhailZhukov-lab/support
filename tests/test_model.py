import pytest
import os
from ml.model import train_and_evaluate, predict_student

def test_train_model():
    csv_path = "data/students.csv"
    acc, report, cm, f_imp, f_names = train_and_evaluate(csv_path)
    
    assert 0.0 < acc <= 1.0
    assert os.path.exists("models/logistic_model.pkl")

def test_predict_student():
    result = predict_student(100, 100, 10)
    assert result in [0, 1]