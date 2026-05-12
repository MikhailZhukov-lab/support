# API-документація

## Загальна структура

Програмний засіб версії `2.0` складається з таких основних модулів:

- `main.py` — точка входу.
- `ui/modern_app.py` — графічний інтерфейс користувача.
- `ml/model.py` — навчання моделі та прогнозування.
- `utils/helpers.py` — побудова графіків, формування TXT- і JSON-звітів.

## Модуль `main.py`

### Призначення

Запускає графічний застосунок.

### Використання

```python
from ui.modern_app import run_app

if __name__ == "__main__":
    run_app()
```

## Модуль `ui.modern_app`

### Константа `APP_VERSION`

```python
APP_VERSION = "2.0"
```

Визначає поточну версію застосунку, яка відображається в інтерфейсі та використовується у звітах.

### Клас `App`

Клас відповідає за:

- побудову головного вікна;
- вибір CSV-файлу;
- запуск навчання моделі;
- прогноз для окремого студента;
- показ графіків;
- експорт звітів у `TXT` та `JSON`.

### Основні методи

#### `App.load_data()`

Відкриває діалог вибору CSV-файлу та оновлює шлях до вхідних даних.

#### `App.train()`

Запускає навчання моделі на вибраному наборі даних.

Використовує:

- `ml.model.train_and_evaluate()`

Побічні ефекти:

- зберігає модель у `models/logistic_model.pkl`;
- оновлює метрики, статус та короткий опис результату навчання в UI.

#### `App.predict()`

Зчитує значення `Attendance`, `Grades`, `Activity`, виконує валідацію діапазонів і викликає:

- `ml.model.predict_student(attendance, grades, activity)`

Результат:

- оновлює панель прогнозу;
- змінює статус застосунку.

#### `App.show_graphs()`

Показує:

- матрицю помилок;
- графік важливості ознак.

Використовує:

- `utils.helpers.plot_results()`

#### `App.save_report()`

Формує текстовий звіт у файлі `project_report.txt`.

Використовує:

- `utils.helpers.generate_text_report()`

#### `App.save_json_report()`

Формує структурований JSON-звіт у файлі `project_report.json`.

Використовує:

- `utils.helpers.generate_json_report()`

#### `run_app()`

Створює об'єкт `Tk`, ініціалізує `App` і запускає головний цикл подій.

## Модуль `ml.model`

### Константа `MODEL_PATH`

```python
MODEL_PATH = "models/logistic_model.pkl"
```

### `train_and_evaluate(csv_path)`

Навчає модель логістичної регресії та повертає результати оцінювання.

Параметри:

- `csv_path: str` — шлях до CSV-файлу з колонками `Attendance`, `Grades`, `Activity`, `Passed`.

Повертає:

- `acc: float` — точність моделі;
- `report: str` — звіт класифікації;
- `cm` — матриця помилок;
- `feature_importances` — абсолютні значення коефіцієнтів моделі;
- `feature_names` — назви ознак.

### `predict_student(attendance, grades, activity)`

Виконує прогноз для одного студента.

Параметри:

- `attendance: float`
- `grades: float`
- `activity: float`

Повертає:

- `1`, якщо студент, ймовірно, складе іспит;
- `0`, якщо студент, ймовірно, не складе іспит.

Можливі винятки:

- `FileNotFoundError` — якщо модель ще не збережена.

## Модуль `utils.helpers`

### `plot_results(cm, feature_importances, feature_names)`

Будує два графіки:

- матрицю помилок;
- діаграму важливості ознак.

### `build_report_payload(accuracy, report, confusion_matrix=None, feature_importances=None, feature_names=None, source_csv=None, app_version="2.0")`

Формує Python-структуру для серіалізації звіту.

Повертає словник із полями:

- `application`
- `version`
- `generated_at`
- `source_csv`
- `accuracy`
- `accuracy_percent`
- `classification_report`
- `confusion_matrix`
- `feature_importances`

### `generate_text_report(accuracy, report, filepath="project_report.txt", app_version="2.0")`

Створює або перезаписує текстовий звіт.

Параметри:

- `accuracy: float`
- `report: str`
- `filepath: str`
- `app_version: str`

Повертає:

- шлях до збереженого TXT-файлу.

### `generate_json_report(accuracy, report, confusion_matrix=None, feature_importances=None, feature_names=None, source_csv=None, filepath="project_report.json", app_version="2.0")`

Створює JSON-звіт з детальними метриками.

Параметри:

- `accuracy: float`
- `report: str`
- `confusion_matrix`
- `feature_importances`
- `feature_names`
- `source_csv: str | None`
- `filepath: str`
- `app_version: str`

Повертає:

- шлях до збереженого JSON-файлу.

## Потік викликів

```text
main.py
  -> ui.modern_app.run_app()
      -> App.train()
          -> ml.model.train_and_evaluate()
      -> App.predict()
          -> ml.model.predict_student()
      -> App.show_graphs()
          -> utils.helpers.plot_results()
      -> App.save_report()
          -> utils.helpers.generate_text_report()
      -> App.save_json_report()
          -> utils.helpers.generate_json_report()
```
