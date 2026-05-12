# Схеми структур даних

## 1. Схема структури БД

У проєкті `Student Insight Studio 2.0` повноцінна реляційна база даних відсутня. Дані зберігаються у файловій формі, тому замість схеми БД використовується схема файлової структури даних.

### 1.1 Основні файли даних

- `data/students.csv` — вхідний набір даних.
- `models/logistic_model.pkl` — навчена модель.
- `project_report.txt` — текстовий звіт.
- `project_report.json` — структурований JSON-звіт.

### 1.2 Схема файлової структури даних

```mermaid
flowchart TD
    CSV[/data/students.csv/]
    TRAIN[train_and_evaluate()]
    MODEL[(models/logistic_model.pkl)]
    METRICS[[Метрики моделі]]
    TXT[/project_report.txt/]
    JSON[/project_report.json/]

    CSV --> TRAIN
    TRAIN --> MODEL
    TRAIN --> METRICS
    METRICS --> TXT
    METRICS --> JSON
```

## 2. Логічна структура CSV-файлу

| Поле | Тип даних | Призначення |
|---|---|---|
| `Attendance` | `float` | Відвідуваність студента у відсотках |
| `Grades` | `float` | Поточні бали |
| `Activity` | `float` | Активність на заняттях |
| `Passed` | `int` | Результат: `1` або `0` |

```mermaid
erDiagram
    STUDENTS_DATA {
        float Attendance
        float Grades
        float Activity
        int Passed
    }
```

## 3. Структура JSON-звіту

Файл `project_report.json` містить:

- відомості про застосунок;
- версію;
- дату й час генерації;
- джерело вхідних даних;
- точність;
- звіт класифікації;
- матрицю помилок;
- важливість ознак.

```mermaid
erDiagram
    JSON_REPORT {
        string application
        string version
        string generated_at
        string source_csv
        float accuracy
        float accuracy_percent
        string classification_report
    }

    FEATURE_IMPORTANCE {
        string feature
        float weight
    }

    JSON_REPORT ||--o{ FEATURE_IMPORTANCE : contains
```

## 4. Схема зв'язків між файлами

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
