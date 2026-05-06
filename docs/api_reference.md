# API-документація

## Загальна структура

Програмний засіб складається з таких основних модулів:

- `main.py` - точка входу в застосунок.
- `ui/modern_app.py` - графічний інтерфейс користувача на базі `tkinter`.
- `ml/model.py` - навчання моделі та побудова прогнозу.
- `utils/helpers.py` - побудова графіків і формування текстового звіту.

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

### Клас `App`

Клас відповідає за:

- побудову головного вікна;
- відображення поточного набору даних;
- навчання моделі через UI;
- введення параметрів студента;
- показ статусу, результату прогнозу та коротких метрик.

### Основні методи

#### `App.__init__(root)`

Ініціалізує застосунок, встановлює стилі та збирає макет інтерфейсу.

Параметри:

- `root` - кореневе вікно `tkinter.Tk`.

#### `App.load_data()`

Відкриває діалог вибору CSV-файлу та оновлює активний шлях до даних.

#### `App.train()`

Запускає навчання моделі на вибраному наборі даних.

Використовує:

- `ml.model.train_and_evaluate()`

Побічні ефекти:

- зберігає модель у `models/logistic_model.pkl`;
- оновлює статус, точність і текст у правій частині інтерфейсу.

#### `App.show_graphs()`

Відображає візуалізації:

- матрицю помилок;
- важливість ознак.

Використовує:

- `utils.helpers.plot_results()`

#### `App.save_report()`

Генерує текстовий звіт у файл `project_report.txt`.

Використовує:

- `utils.helpers.generate_text_report()`

#### `App.predict()`

Зчитує значення з полів:

- `Attendance`
- `Grades`
- `Activity`

Після валідації значень викликає:

- `ml.model.predict_student(attendance, grades, activity)`

Результат:

- показує текстовий висновок у блоці "Результат";
- змінює статусний індикатор.

#### `run_app()`

Створює об'єкт `Tk`, ініціалізує `App` і запускає головний цикл подій.

## Модуль `ml.model`

### Константа `MODEL_PATH`

```python
MODEL_PATH = "models/logistic_model.pkl"
```

Визначає шлях до файлу збереженої моделі.

### `train_and_evaluate(csv_path)`

Навчає модель логістичної регресії та повертає метрики.

Параметри:

- `csv_path: str` - шлях до CSV-файлу з колонками `Attendance`, `Grades`, `Activity`, `Passed`.

Повертає:

- `acc: float` - точність моделі;
- `report: str` - текстовий класифікаційний звіт;
- `cm` - матриця помилок;
- `feature_importances` - масив абсолютних значень коефіцієнтів моделі;
- `feature_names` - список назв ознак.

Особливості:

- виконує поділ вибірки через `train_test_split(..., test_size=0.3, random_state=42)`;
- зберігає натреновану модель у `MODEL_PATH`.

### `predict_student(attendance, grades, activity)`

Виконує прогноз для одного студента на основі трьох числових показників.

Параметри:

- `attendance: float`
- `grades: float`
- `activity: float`

Повертає:

- `int`: `1`, якщо студент прогнозовано складе іспит;
- `0`, якщо студент прогнозовано не складе іспит.

Можливі винятки:

- `FileNotFoundError` - якщо модель ще не була навчена або файл моделі відсутній.

## Модуль `utils.helpers`

### `plot_results(cm, feature_importances, feature_names)`

Створює два графіки:

- теплову карту матриці помилок;
- діаграму важливості ознак.

Параметри:

- `cm` - матриця помилок;
- `feature_importances` - значення важливості ознак;
- `feature_names` - назви ознак.

### `generate_text_report(accuracy, report, filepath="project_report.txt")`

Формує текстовий файл звіту.

Параметри:

- `accuracy: float` - точність моделі;
- `report: str` - текст класифікаційного звіту;
- `filepath: str` - шлях до вихідного текстового файлу.

Побічний ефект:

- створює або перезаписує текстовий звіт у вказаному файлі.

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
```

## Формат вхідних даних

Очікуваний CSV повинен містити такі колонки:

- `Attendance` - відвідуваність у відсотках;
- `Grades` - поточні бали;
- `Activity` - активність;
- `Passed` - цільовий клас: `1` або `0`.

Приклад заголовка:

```csv
Attendance,Grades,Activity,Passed
```
