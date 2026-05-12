import json
from datetime import datetime

import matplotlib.pyplot as plt
import seaborn as sns


def plot_results(cm, feature_importances, feature_names):
    # Visualize confusion matrix and feature importance on one canvas.
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Не склав", "Склав"],
        yticklabels=["Не склав", "Склав"],
        ax=axes[0],
    )
    axes[0].set_xlabel("Спрогнозовано")
    axes[0].set_ylabel("Фактично")
    axes[0].set_title("Матриця помилок")

    sns.barplot(x=feature_importances, y=feature_names, ax=axes[1], palette="viridis")
    axes[1].set_title("Важливість ознак")
    axes[1].set_xlabel("Вага в моделі (абсолютне значення)")

    plt.tight_layout()
    plt.show()


def build_report_payload(
    accuracy,
    report,
    confusion_matrix=None,
    feature_importances=None,
    feature_names=None,
    source_csv=None,
    app_version="2.0",
):
    payload = {
        "application": "Student Insight Studio",
        "version": app_version,
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "source_csv": source_csv,
        "accuracy": round(float(accuracy), 4),
        "accuracy_percent": round(float(accuracy) * 100, 2),
        "classification_report": report,
    }

    if confusion_matrix is not None:
        payload["confusion_matrix"] = (
            confusion_matrix.tolist() if hasattr(confusion_matrix, "tolist") else confusion_matrix
        )

    if feature_importances is not None:
        feature_values = (
            feature_importances.tolist()
            if hasattr(feature_importances, "tolist")
            else feature_importances
        )
        payload["feature_importances"] = [
            {"feature": feature_name, "weight": round(float(feature_value), 6)}
            for feature_name, feature_value in zip(feature_names or [], feature_values)
        ]

    return payload


def generate_text_report(
    accuracy,
    report,
    filepath="project_report.txt",
    app_version="2.0",
):
    with open(filepath, "w", encoding="utf-8") as file_obj:
        file_obj.write("ЗВІТ ПРО РОБОТУ СИСТЕМИ ПРОГНОЗУВАННЯ\n")
        file_obj.write(f"Версія: {app_version}\n")
        file_obj.write("=" * 40 + "\n\n")
        file_obj.write(f"Загальна точність (Accuracy): {accuracy:.4f}\n\n")
        file_obj.write("Детальний звіт класифікації:\n")
        file_obj.write(report)
        file_obj.write("\n" + "=" * 40 + "\n")

    return filepath


def generate_json_report(
    accuracy,
    report,
    confusion_matrix=None,
    feature_importances=None,
    feature_names=None,
    source_csv=None,
    filepath="project_report.json",
    app_version="2.0",
):
    payload = build_report_payload(
        accuracy,
        report,
        confusion_matrix=confusion_matrix,
        feature_importances=feature_importances,
        feature_names=feature_names,
        source_csv=source_csv,
        app_version=app_version,
    )

    with open(filepath, "w", encoding="utf-8") as file_obj:
        json.dump(payload, file_obj, ensure_ascii=False, indent=2)

    return filepath
