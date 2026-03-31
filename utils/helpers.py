import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_results(cm, feature_importances, feature_names):
    # Візуалізація матриці помилок та важливості ознак
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Матриця помилок
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Не склав', 'Склав'], 
                yticklabels=['Не склав', 'Склав'], ax=axes[0])
    axes[0].set_xlabel('Спрогнозовано')
    axes[0].set_ylabel('Фактично')
    axes[0].set_title('Матриця помилок')

    # Важливість ознак
    sns.barplot(x=feature_importances, y=feature_names, ax=axes[1], palette='viridis')
    axes[1].set_title('Важливість ознак')
    axes[1].set_xlabel('Вага в моделі (абсолютне значення)')

    plt.tight_layout()
    plt.show()

def generate_text_report(accuracy, report, filepath="project_report.txt"):
    # Формування текстового звіту
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("ЗВІТ ПРО РОБОТУ СИСТЕМИ ПРОГНОЗУВАННЯ\n")
        f.write("="*40 + "\n\n")
        f.write(f"Загальна точність (Accuracy): {accuracy:.4f}\n\n")
        f.write("Детальний звіт класифікації:\n")
        f.write(report)
        f.write("\n" + "="*40 + "\n")
