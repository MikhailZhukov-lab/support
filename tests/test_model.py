import json
import os

from ml.model import predict_student, train_and_evaluate
from utils.helpers import generate_json_report, generate_text_report


def test_train_model():
    csv_path = "data/students.csv"
    acc, report, cm, f_imp, f_names = train_and_evaluate(csv_path)

    assert 0.0 < acc <= 1.0
    assert "precision" in report
    assert cm.shape == (2, 2)
    assert len(f_imp) == len(f_names) == 3
    assert os.path.exists("models/logistic_model.pkl")


def test_predict_student():
    result = predict_student(100, 100, 10)
    assert result in [0, 1]


def test_generate_text_report(tmp_path):
    target = tmp_path / "report.txt"
    report_path = generate_text_report(0.7778, "classification body", filepath=str(target), app_version="2.0")

    assert report_path == str(target)
    content = target.read_text(encoding="utf-8")
    assert "Версія: 2.0" in content
    assert "classification body" in content


def test_generate_json_report(tmp_path):
    target = tmp_path / "report.json"
    report_path = generate_json_report(
        0.8888,
        "classification body",
        confusion_matrix=[[4, 1], [0, 5]],
        feature_importances=[0.12, 0.87, 0.44],
        feature_names=["Attendance", "Grades", "Activity"],
        source_csv="data/students.csv",
        filepath=str(target),
        app_version="2.0",
    )

    assert report_path == str(target)
    payload = json.loads(target.read_text(encoding="utf-8"))
    assert payload["version"] == "2.0"
    assert payload["source_csv"] == "data/students.csv"
    assert payload["accuracy_percent"] == 88.88
    assert payload["confusion_matrix"] == [[4, 1], [0, 5]]
    assert payload["feature_importances"][0]["feature"] == "Attendance"
