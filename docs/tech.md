# Технічні схеми та блок-схеми

## 1. Призначення документа

Документ містить технічні схеми для програмного засобу прогнозування успішності студентів:

- схему структури даних;
- схему зв'язків між файлами та класами;
- блок-схеми основних алгоритмів;
- відображення ключових гілок і типових помилок.

У поточному проєкті повноцінна реляційна база даних відсутня. Зберігання даних реалізовано через CSV-файл, файл навченої моделі та текстовий звіт. Тому замість схеми БД наведено схему файлової структури даних.

## 2. Схема структури даних

### 2.1 Основні джерела та результати даних

- `data/students.csv` — вхідний набір даних для навчання моделі.
- `models/logistic_model.pkl` — серіалізована навчена модель логістичної регресії.
- `project_report.txt` — текстовий звіт з метриками моделі.

### 2.2 Схема файлової структури даних

```mermaid
flowchart TD
    CSV[/data/students.csv/]
    MODEL[(models/logistic_model.pkl)]
    METRICS[[Метрики моделі]]
    REPORT[/project_report.txt/]
    CHARTS[/Вікно графіків/]

    TRAIN[ml/model.py\ntrain_and_evaluate()]
    PREDICT[ml/model.py\npredict_student()]
    HELPERS[utils/helpers.py]

    CSV --> TRAIN
    TRAIN --> MODEL
    TRAIN --> METRICS
    MODEL --> PREDICT
    METRICS --> HELPERS
    HELPERS --> REPORT
    HELPERS --> CHARTS
```

### 2.3 Логічна структура вхідного CSV-файлу

Файл `data/students.csv` повинен містити такі поля:

| Поле | Тип | Призначення |
|---|---|---|
| `Attendance` | `float` | Відвідуваність студента у відсотках |
| `Grades` | `float` | Поточні бали студента |
| `Activity` | `float` | Рівень активності |
| `Passed` | `int` (`0` або `1`) | Цільова ознака: склав / не склав |

```mermaid
erDiagram
    STUDENTS_DATA {
        float Attendance
        float Grades
        float Activity
        int Passed
    }
```

### 2.4 Пояснення до структури даних

- `Attendance`, `Grades`, `Activity` використовуються як вхідні ознаки моделі.
- `Passed` є цільовою змінною для навчання класифікатора.
- Після навчання модель записується у `models/logistic_model.pkl`.
- Результати оцінювання використовуються для побудови графіків та формування текстового звіту.

## 3. Схема зв'язків між файлами

### 3.1 Загальна схема модулів і файлів

```mermaid
flowchart LR
    MAIN[main.py]
    UI[ui/modern_app.py]
    ML[ml/model.py]
    HELP[utils/helpers.py]
    DATA[/data/students.csv/]
    MODEL[(models/logistic_model.pkl)]
    REPORT[/project_report.txt/]

    MAIN --> UI
    UI --> ML
    UI --> HELP
    ML --> DATA
    ML --> MODEL
    HELP --> REPORT
```

### 3.2 Пояснення

- `main.py` є точкою входу та запускає GUI.
- `ui/modern_app.py` реалізує інтерфейс користувача і керує сценаріями роботи.
- `ml/model.py` виконує навчання моделі та прогнозування.
- `utils/helpers.py` відповідає за побудову графіків і формування звіту.

## 4. Схема зв'язків між класами та функціями

У програмі головним керуючим компонентом є клас `App`, який взаємодіє з функціями модулів `ml.model` і `utils.helpers`.

```mermaid
classDiagram
    class App {
        +load_data()
        +train()
        +show_graphs()
        +save_report()
        +predict()
    }

    class model_py {
        +train_and_evaluate(csv_path)
        +predict_student(attendance, grades, activity)
    }

    class helpers_py {
        +plot_results(cm, feature_importances, feature_names)
        +generate_text_report(accuracy, report, filepath)
    }

    App --> model_py : викликає
    App --> helpers_py : викликає
```

### 4.1 Потік викликів

```mermaid
flowchart TD
    START([Початок програми])
    RUN[main.py\nrun_app()]
    APP[Створення App]
    TRAIN[App.train()]
    PREDICT[App.predict()]
    GRAPHS[App.show_graphs()]
    SAVE[App.save_report()]
    MLTRAIN[ml.model.train_and_evaluate()]
    MLPRED[ml.model.predict_student()]
    PLOT[utils.helpers.plot_results()]
    TXT[utils.helpers.generate_text_report()]

    START --> RUN --> APP
    APP --> TRAIN --> MLTRAIN
    APP --> PREDICT --> MLPRED
    APP --> GRAPHS --> PLOT
    APP --> SAVE --> TXT
```

## 5. Блок-схема алгоритму навчання моделі

Нижче подано блок-схему основного процесу навчання з урахуванням ключових перевірок та обробки помилок. За змістом вона відповідає вимогам ДСТУ ISO 5807:2016: використано термінатор, процеси, рішення, введення-виведення та документ/результат.

```mermaid
flowchart TD
    A([Початок])
    B[/Отримати шлях до CSV-файлу/]
    C[Зчитати CSV через pandas.read_csv()]
    D{Файл успішно зчитано?}
    E[Вибрати ознаки Attendance, Grades, Activity\nі ціль Passed]
    F[Поділити дані на train/test]
    G[Створити LogisticRegression]
    H[Навчити модель]
    I[Обчислити accuracy,\nclassification report,\nconfusion matrix]
    J[(Зберегти модель у\nmodels/logistic_model.pkl)]
    K[[Повернути метрики в UI]]
    L[/Показати повідомлення про успішне навчання/]
    M[/Помилка зчитування або формату CSV/]
    N([Кінець])

    A --> B --> C --> D
    D -- Так --> E --> F --> G --> H --> I --> J --> K --> L --> N
    D -- Ні --> M --> N
```

### Типові причини помилки на етапі навчання

- файл не існує або недоступний;
- CSV не містить колонок `Attendance`, `Grades`, `Activity`, `Passed`;
- дані мають некоректний формат для побудови моделі.

## 6. Блок-схема алгоритму прогнозування для одного студента

```mermaid
flowchart TD
    A([Початок])
    B[/Ввести Attendance, Grades, Activity/]
    C[Перетворити значення у float]
    D{Перетворення успішне?}
    E{Attendance у межах 0..100?}
    F{Grades у межах 0..100?}
    G{Activity у межах 0..10?}
    H{Файл моделі існує?}
    I[Завантажити модель з\nmodels/logistic_model.pkl]
    J[Виконати model.predict()]
    K{Результат = 1?}
    L[/Показати позитивний прогноз/]
    M[/Показати ризиковий прогноз/]
    N[/Показати повідомлення про помилку введення/]
    O[/Показати повідомлення,\nщо модель відсутня/]
    P([Кінець])

    A --> B --> C --> D
    D -- Так --> E
    D -- Ні --> N --> P
    E -- Так --> F
    E -- Ні --> N --> P
    F -- Так --> G
    F -- Ні --> N --> P
    G -- Так --> H
    G -- Ні --> N --> P
    H -- Так --> I --> J --> K
    H -- Ні --> O --> P
    K -- Так --> L --> P
    K -- Ні --> M --> P
```

## 7. Блок-схема алгоритму побудови графіків і збереження звіту

Оскільки обидві дії використовують результати останнього навчання, у програмі спочатку перевіряється наявність `self.metrics`.

```mermaid
flowchart TD
    A([Початок])
    B{Метрики поточного\nсеансу наявні?}
    C[/Показати попередження:\nспочатку навчіть модель/]
    D{Обрана дія}
    E[Побудувати heatmap\nматриці помилок]
    F[Побудувати діаграму\nважливості ознак]
    G[/Відкрити вікно графіків/]
    H[Сформувати текст звіту]
    I[/Записати project_report.txt/]
    J[/Показати статус успішного збереження/]
    K[/Показати повідомлення\nпро помилку запису/]
    L([Кінець])

    A --> B
    B -- Ні --> C --> L
    B -- Так --> D
    D -- Показати графіки --> E --> F --> G --> L
    D -- Зберегти звіт --> H --> I --> J --> L
    I -. помилка .-> K --> L
```

## 8. Висновок

Технічна структура проєкту є модульною:

- `main.py` виконує запуск;
- `ui/modern_app.py` координує сценарії інтерфейсу;
- `ml/model.py` реалізує навчання і прогнозування;
- `utils/helpers.py` формує графічні та текстові результати;
- дані та результати зберігаються у файловій формі без окремої БД.

Подані `mermaid`-діаграми можна безпосередньо використовувати в Markdown-документації та включати до пакета технічних матеріалів проєкту.
