# Технічні схеми та блок-схеми версії 2.0

## 1. Структура даних

Окрема БД у проєкті відсутня. Зберігання реалізовано через CSV, файл моделі та два формати звіту.

```mermaid
flowchart TD
    CSV[/data/students.csv/]
    TRAIN[ml/model.py\ntrain_and_evaluate()]
    MODEL[(models/logistic_model.pkl)]
    METRICS[[Accuracy, report,\nconfusion matrix,\nfeature importance]]
    TXT[/project_report.txt/]
    JSON[/project_report.json/]

    CSV --> TRAIN
    TRAIN --> MODEL
    TRAIN --> METRICS
    METRICS --> TXT
    METRICS --> JSON
```

## 2. Зв'язки між файлами та класами

### 2.1 Зв'язки між файлами

```mermaid
flowchart LR
    MAIN[main.py]
    UI[ui/modern_app.py]
    ML[ml/model.py]
    HELP[utils/helpers.py]
    DATA[/data/students.csv/]
    MODEL[(models/logistic_model.pkl)]
    TXT[/project_report.txt/]
    JSON[/project_report.json/]

    MAIN --> UI
    UI --> ML
    UI --> HELP
    ML --> DATA
    ML --> MODEL
    HELP --> TXT
    HELP --> JSON
```

### 2.2 Зв'язки між класами та функціями

```mermaid
classDiagram
    class App {
        +load_data()
        +train()
        +predict()
        +show_graphs()
        +save_report()
        +save_json_report()
    }

    class model_py {
        +train_and_evaluate(csv_path)
        +predict_student(attendance, grades, activity)
    }

    class helpers_py {
        +plot_results(cm, feature_importances, feature_names)
        +generate_text_report(accuracy, report, filepath, app_version)
        +generate_json_report(accuracy, report, confusion_matrix, feature_importances, feature_names, source_csv, filepath, app_version)
    }

    App --> model_py : викликає
    App --> helpers_py : викликає
```

## 3. Блок-схема алгоритму навчання моделі

```mermaid
flowchart TD
    A([Початок])
    B[/Отримати шлях до CSV/]
    C[Зчитати файл через pandas]
    D{CSV коректний?}
    E[Вибрати ознаки і ціль]
    F[Поділити дані на train/test]
    G[Створити LogisticRegression]
    H[Навчити модель]
    I[Обчислити метрики]
    J[(Зберегти logistic_model.pkl)]
    K[[Передати метрики в UI]]
    L[/Показати успіх/]
    M[/Показати помилку CSV/]
    N([Кінець])

    A --> B --> C --> D
    D -- Так --> E --> F --> G --> H --> I --> J --> K --> L --> N
    D -- Ні --> M --> N
```

## 4. Блок-схема алгоритму прогнозування

```mermaid
flowchart TD
    A([Початок])
    B[/Ввести Attendance, Grades, Activity/]
    C[Перетворити значення у float]
    D{Перетворення успішне?}
    E{Діапазони коректні?}
    F{Файл моделі існує?}
    G[Завантажити модель]
    H[Виконати predict()]
    I{Результат = 1?}
    J[/Показати позитивний прогноз/]
    K[/Показати ризиковий прогноз/]
    L[/Показати помилку введення/]
    M[/Показати помилку відсутності моделі/]
    N([Кінець])

    A --> B --> C --> D
    D -- Так --> E
    D -- Ні --> L --> N
    E -- Так --> F
    E -- Ні --> L --> N
    F -- Так --> G --> H --> I
    F -- Ні --> M --> N
    I -- Так --> J --> N
    I -- Ні --> K --> N
```

## 5. Блок-схема експорту звітів

```mermaid
flowchart TD
    A([Початок])
    B{Метрики наявні?}
    C[/Показати попередження:\nспочатку навчіть модель/]
    D{Обраний формат}
    E[Сформувати текстовий звіт]
    F[/Записати project_report.txt/]
    G[Сформувати JSON-структуру]
    H[/Записати project_report.json/]
    I[/Показати статус успіху/]
    J[/Показати помилку запису/]
    K([Кінець])

    A --> B
    B -- Ні --> C --> K
    B -- Так --> D
    D -- TXT --> E --> F --> I --> K
    D -- JSON --> G --> H --> I --> K
    F -. помилка .-> J --> K
    H -. помилка .-> J --> K
```

## 6. Примітка щодо ДСТУ ISO 5807:2016

У блок-схемах використано типові елементи, що відповідають логіці стандарту:

- термінатор для початку і завершення;
- процес для обчислювальних кроків;
- рішення для розгалужень;
- введення-виведення для читання файлів і запису результатів.
