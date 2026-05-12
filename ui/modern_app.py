import os
import tkinter as tk
from tkinter import filedialog, messagebox

from ml.model import predict_student, train_and_evaluate
from utils.helpers import generate_json_report, generate_text_report, plot_results

APP_VERSION = "2.0"


class App:
    def __init__(self, root):
        self.root = root
        self.root.title(f"Система прогнозування успішності студентів v{APP_VERSION}")
        self.root.geometry("1024x720")
        self.root.minsize(940, 680)
        self.root.configure(bg="#f4efe7")

        self.colors = {
            "bg": "#f4efe7",
            "surface": "#fffaf2",
            "surface_alt": "#efe4d3",
            "primary": "#17313e",
            "secondary": "#41644a",
            "accent": "#cf6a32",
            "text": "#1f2527",
            "muted": "#6b6f70",
            "line": "#d7c8b4",
            "success_bg": "#dcefdc",
            "success_fg": "#214b29",
            "warning_bg": "#fde3bf",
            "warning_fg": "#7c4b08",
            "error_bg": "#f8d7d2",
            "error_fg": "#7a1d1d",
            "info_bg": "#e2edf2",
            "info_fg": "#17313e",
        }

        self.fonts = {
            "hero": ("Bahnschrift SemiBold", 28),
            "heading": ("Bahnschrift SemiBold", 17),
            "subheading": ("Segoe UI Semibold", 12),
            "body": ("Segoe UI", 11),
            "small": ("Segoe UI", 10),
            "stat": ("Bahnschrift SemiBold", 22),
            "button": ("Segoe UI Semibold", 11),
        }

        self.data_path = "data/students.csv"
        self.metrics = None

        self.data_var = tk.StringVar(value=self.data_path)
        self.status_var = tk.StringVar(
            value="Готово до навчання моделі. Можна використати стандартний CSV або вибрати інший."
        )
        self.model_state_var = tk.StringVar(value="Модель ще не навчена")
        self.accuracy_var = tk.StringVar(value="--")
        self.report_var = tk.StringVar(
            value="Навчіть модель, щоб побачити якість і сформувати TXT або JSON-звіт."
        )
        self.prediction_var = tk.StringVar(
            value="Заповніть показники студента, щоб отримати прогноз."
        )

        self._build_layout()
        self._set_status(
            "Готово до роботи. Оберіть дані або одразу запускайте навчання.",
            "info",
        )

    def _build_layout(self):
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        header = tk.Frame(self.root, bg=self.colors["primary"], padx=32, pady=28)
        header.grid(row=0, column=0, sticky="nsew", padx=24, pady=(24, 16))
        header.grid_columnconfigure(0, weight=3)
        header.grid_columnconfigure(1, weight=2)

        tk.Label(
            header,
            text=f"Student Insight Studio {APP_VERSION}",
            bg=self.colors["primary"],
            fg="#f7efe4",
            font=self.fonts["hero"],
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            header,
            text="Навчайте модель, аналізуйте її якість і швидко оцінюйте шанси студента скласти іспит.",
            bg=self.colors["primary"],
            fg="#dce7ea",
            font=self.fonts["body"],
            wraplength=520,
            justify="left",
        ).grid(row=1, column=0, sticky="w", pady=(10, 0))

        status_frame = tk.Frame(
            header,
            bg="#f7efe4",
            highlightbackground="#e6d7c5",
            highlightthickness=1,
            padx=18,
            pady=16,
        )
        status_frame.grid(row=0, column=1, rowspan=2, sticky="nsew", padx=(28, 0))
        status_frame.grid_columnconfigure(0, weight=1)

        tk.Label(
            status_frame,
            text="Статус системи",
            bg="#f7efe4",
            fg=self.colors["primary"],
            font=self.fonts["subheading"],
        ).grid(row=0, column=0, sticky="w")

        self.status_badge = tk.Label(
            status_frame,
            text="INFO",
            bg=self.colors["info_bg"],
            fg=self.colors["info_fg"],
            font=("Segoe UI Semibold", 9),
            padx=10,
            pady=4,
        )
        self.status_badge.grid(row=0, column=1, sticky="e")

        tk.Label(
            status_frame,
            textvariable=self.status_var,
            bg="#f7efe4",
            fg=self.colors["text"],
            font=self.fonts["body"],
            justify="left",
            wraplength=290,
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(12, 0))

        content = tk.Frame(self.root, bg=self.colors["bg"])
        content.grid(row=1, column=0, sticky="nsew", padx=24, pady=(0, 24))
        content.grid_columnconfigure(0, weight=3)
        content.grid_columnconfigure(1, weight=2)
        content.grid_rowconfigure(0, weight=1)

        left_column = tk.Frame(content, bg=self.colors["bg"])
        left_column.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        left_column.grid_columnconfigure(0, weight=1)

        right_column = tk.Frame(content, bg=self.colors["bg"])
        right_column.grid(row=0, column=1, sticky="nsew", padx=(14, 0))
        right_column.grid_columnconfigure(0, weight=1)

        self._build_data_card(left_column)
        self._build_prediction_card(left_column)
        self._build_summary_card(right_column)
        self._build_report_card(right_column)

    def _create_card(self, parent, row, title, subtitle):
        card = tk.Frame(
            parent,
            bg=self.colors["surface"],
            highlightbackground=self.colors["line"],
            highlightthickness=1,
            padx=24,
            pady=22,
        )
        card.grid(row=row, column=0, sticky="ew", pady=(0, 16))
        card.grid_columnconfigure(0, weight=1)

        tk.Label(
            card,
            text=title,
            bg=self.colors["surface"],
            fg=self.colors["primary"],
            font=self.fonts["heading"],
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            card,
            text=subtitle,
            bg=self.colors["surface"],
            fg=self.colors["muted"],
            font=self.fonts["small"],
            justify="left",
            wraplength=520,
        ).grid(row=1, column=0, sticky="w", pady=(4, 18))
        return card

    def _create_button(self, parent, text, command, bg, fg, row, column=0, pady=(0, 10)):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=bg,
            activeforeground=fg,
            relief="flat",
            bd=0,
            cursor="hand2",
            font=self.fonts["button"],
            padx=16,
            pady=12,
        )
        button.grid(row=row, column=column, sticky="ew", pady=pady)
        return button

    def _create_input(self, parent, row, label, hint):
        wrapper = tk.Frame(parent, bg=self.colors["surface"])
        wrapper.grid(row=row, column=0, sticky="ew", pady=(0, 12))
        wrapper.grid_columnconfigure(0, weight=1)

        tk.Label(
            wrapper,
            text=label,
            bg=self.colors["surface"],
            fg=self.colors["text"],
            font=self.fonts["subheading"],
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            wrapper,
            text=hint,
            bg=self.colors["surface"],
            fg=self.colors["muted"],
            font=self.fonts["small"],
        ).grid(row=1, column=0, sticky="w", pady=(2, 6))

        entry = tk.Entry(
            wrapper,
            relief="flat",
            bg="#fbf7f0",
            fg=self.colors["text"],
            insertbackground=self.colors["primary"],
            highlightthickness=1,
            highlightbackground=self.colors["line"],
            highlightcolor=self.colors["accent"],
            font=self.fonts["body"],
        )
        entry.grid(row=2, column=0, sticky="ew", ipady=8)
        return entry

    def _build_data_card(self, parent):
        card = self._create_card(
            parent,
            0,
            "Керування навчанням",
            "Оберіть набір даних, натисніть навчання та збережіть метрики моделі без зайвих діалогових вікон.",
        )

        dataset_box = tk.Frame(card, bg=self.colors["surface_alt"], padx=16, pady=14)
        dataset_box.grid(row=2, column=0, sticky="ew", pady=(0, 16))
        dataset_box.grid_columnconfigure(0, weight=1)

        tk.Label(
            dataset_box,
            text="Активний файл даних",
            bg=self.colors["surface_alt"],
            fg=self.colors["primary"],
            font=self.fonts["subheading"],
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            dataset_box,
            textvariable=self.data_var,
            bg=self.colors["surface_alt"],
            fg=self.colors["text"],
            font=self.fonts["small"],
            wraplength=520,
            justify="left",
        ).grid(row=1, column=0, sticky="w", pady=(6, 0))

        actions = tk.Frame(card, bg=self.colors["surface"])
        actions.grid(row=3, column=0, sticky="ew")
        actions.grid_columnconfigure(0, weight=1)
        actions.grid_columnconfigure(1, weight=1)

        self._create_button(
            actions,
            "Обрати CSV",
            self.load_data,
            self.colors["surface_alt"],
            self.colors["primary"],
            row=0,
            column=0,
            pady=(0, 0),
        ).grid_configure(padx=(0, 8))

        self._create_button(
            actions,
            "Навчити модель",
            self.train,
            self.colors["accent"],
            "#fff7f0",
            row=0,
            column=1,
            pady=(0, 0),
        ).grid_configure(padx=(8, 0))

    def _build_prediction_card(self, parent):
        card = self._create_card(
            parent,
            1,
            "Прогноз для студента",
            "Введіть основні показники й отримайте швидкий висновок від моделі прямо в інтерфейсі.",
        )

        self.ent_att = self._create_input(
            card, 2, "Відвідуваність", "Частка відвіданих занять у відсотках, від 0 до 100."
        )
        self.ent_grd = self._create_input(
            card, 3, "Поточні бали", "Середній бал студента в діапазоні від 0 до 100."
        )
        self.ent_act = self._create_input(
            card, 4, "Активність", "Оцінка активності на заняттях від 0 до 10."
        )

        self._create_button(
            card,
            "Побудувати прогноз",
            self.predict,
            self.colors["secondary"],
            "#f7f4ed",
            row=5,
            pady=(6, 16),
        )

        self.prediction_panel = tk.Frame(card, bg=self.colors["info_bg"], padx=16, pady=14)
        self.prediction_panel.grid(row=6, column=0, sticky="ew")
        self.prediction_panel.grid_columnconfigure(0, weight=1)

        self.prediction_title = tk.Label(
            self.prediction_panel,
            text="Результат",
            bg=self.colors["info_bg"],
            fg=self.colors["info_fg"],
            font=self.fonts["subheading"],
        )
        self.prediction_title.grid(row=0, column=0, sticky="w")

        self.prediction_label = tk.Label(
            self.prediction_panel,
            textvariable=self.prediction_var,
            bg=self.colors["info_bg"],
            fg=self.colors["text"],
            font=self.fonts["body"],
            justify="left",
            wraplength=520,
        )
        self.prediction_label.grid(row=1, column=0, sticky="w", pady=(8, 0))

    def _build_summary_card(self, parent):
        card = self._create_card(
            parent,
            0,
            "Огляд моделі",
            "Ключові показники видно одразу: стан моделі, точність та готовність до звітів і графіків.",
        )

        stats = tk.Frame(card, bg=self.colors["surface"])
        stats.grid(row=2, column=0, sticky="ew")
        stats.grid_columnconfigure(0, weight=1)
        stats.grid_columnconfigure(1, weight=1)

        model_tile = tk.Frame(stats, bg=self.colors["surface_alt"], padx=16, pady=18)
        model_tile.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        acc_tile = tk.Frame(stats, bg=self.colors["primary"], padx=16, pady=18)
        acc_tile.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        tk.Label(
            model_tile,
            text="Стан",
            bg=self.colors["surface_alt"],
            fg=self.colors["muted"],
            font=self.fonts["small"],
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            model_tile,
            textvariable=self.model_state_var,
            bg=self.colors["surface_alt"],
            fg=self.colors["primary"],
            font=self.fonts["subheading"],
            wraplength=180,
            justify="left",
        ).grid(row=1, column=0, sticky="w", pady=(8, 0))

        tk.Label(
            acc_tile,
            text="Точність",
            bg=self.colors["primary"],
            fg="#c8d9de",
            font=self.fonts["small"],
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            acc_tile,
            textvariable=self.accuracy_var,
            bg=self.colors["primary"],
            fg="#fff4e8",
            font=self.fonts["stat"],
        ).grid(row=1, column=0, sticky="w", pady=(8, 0))

        report_box = tk.Frame(card, bg="#fbf7f0", padx=16, pady=16)
        report_box.grid(row=3, column=0, sticky="ew", pady=(16, 0))

        tk.Label(
            report_box,
            text="Останній результат навчання",
            bg="#fbf7f0",
            fg=self.colors["primary"],
            font=self.fonts["subheading"],
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            report_box,
            textvariable=self.report_var,
            bg="#fbf7f0",
            fg=self.colors["text"],
            font=self.fonts["body"],
            justify="left",
            wraplength=320,
        ).grid(row=1, column=0, sticky="w", pady=(8, 0))

    def _build_report_card(self, parent):
        card = self._create_card(
            parent,
            1,
            "Звіти та візуалізації",
            "Після навчання можна побачити матрицю помилок, важливість ознак і експортувати звіт у TXT або JSON.",
        )

        self._create_button(
            card,
            "Показати графіки",
            self.show_graphs,
            self.colors["surface_alt"],
            self.colors["primary"],
            row=2,
        )
        self._create_button(
            card,
            "Зберегти текстовий звіт",
            self.save_report,
            self.colors["primary"],
            "#f7efe4",
            row=3,
            pady=(0, 10),
        )
        self._create_button(
            card,
            "Зберегти JSON-звіт",
            self.save_json_report,
            self.colors["secondary"],
            "#f7f4ed",
            row=4,
            pady=(0, 0),
        )

    def _set_status(self, text, tone="info"):
        palette = {
            "info": (self.colors["info_bg"], self.colors["info_fg"], "INFO"),
            "success": (self.colors["success_bg"], self.colors["success_fg"], "ГОТОВО"),
            "warning": (self.colors["warning_bg"], self.colors["warning_fg"], "УВАГА"),
            "error": (self.colors["error_bg"], self.colors["error_fg"], "ПОМИЛКА"),
        }
        bg, fg, badge_text = palette.get(tone, palette["info"])
        self.status_var.set(text)
        self.status_badge.configure(text=badge_text, bg=bg, fg=fg)

    def _set_prediction_state(self, text, tone="info"):
        palette = {
            "info": (self.colors["info_bg"], self.colors["text"], self.colors["info_fg"]),
            "success": (self.colors["success_bg"], self.colors["success_fg"], self.colors["success_fg"]),
            "warning": (self.colors["warning_bg"], self.colors["warning_fg"], self.colors["warning_fg"]),
            "error": (self.colors["error_bg"], self.colors["error_fg"], self.colors["error_fg"]),
        }
        bg, text_fg, title_fg = palette.get(tone, palette["info"])
        self.prediction_var.set(text)
        self.prediction_panel.configure(bg=bg)
        self.prediction_title.configure(bg=bg, fg=title_fg)
        self.prediction_label.configure(bg=bg, fg=text_fg)

    def load_data(self):
        filepath = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if not filepath:
            return

        self.data_path = filepath
        self.data_var.set(filepath)
        self.model_state_var.set("Дані оновлено")
        self._set_status(f"Новий CSV обрано: {filepath}", "info")

    def train(self):
        try:
            acc, report, cm, f_imp, f_names = train_and_evaluate(self.data_path)
            self.metrics = (acc, report, cm, f_imp, f_names)
            self.model_state_var.set("Модель навчена")
            self.accuracy_var.set(f"{acc * 100:.2f}%")
            self.report_var.set(
                "Модель успішно натреновано. Доступні графіки, TXT-звіт та JSON-звіт."
            )
            self._set_status(
                f"Навчання завершено. Поточна точність моделі: {acc * 100:.2f}%.",
                "success",
            )
        except Exception as error:
            self._set_status(f"Не вдалося навчити модель: {error}", "error")
            messagebox.showerror("Помилка навчання", str(error))

    def show_graphs(self):
        if not self.metrics:
            self._set_status("Спершу навчіть модель, щоб побачити графіки.", "warning")
            messagebox.showwarning("Увага", "Спершу навчіть модель.")
            return

        _, _, cm, f_imp, f_names = self.metrics
        self._set_status("Відкриваю вікно з візуалізаціями моделі.", "info")
        plot_results(cm, f_imp, f_names)

    def save_report(self):
        if not self.metrics:
            self._set_status("Немає метрик для звіту. Спершу навчіть модель.", "warning")
            messagebox.showwarning("Увага", "Спершу навчіть модель.")
            return

        acc, report, _, _, _ = self.metrics
        try:
            generate_text_report(acc, report, app_version=APP_VERSION)
            self._set_status(
                f"Текстовий звіт збережено у файл: {os.path.abspath('project_report.txt')}",
                "success",
            )
        except Exception as error:
            self._set_status(f"Не вдалося зберегти звіт: {error}", "error")
            messagebox.showerror("Помилка", f"Не вдалося зберегти звіт:\n{error}")

    def save_json_report(self):
        if not self.metrics:
            self._set_status("Немає метрик для JSON-звіту. Спершу навчіть модель.", "warning")
            messagebox.showwarning("Увага", "Спершу навчіть модель.")
            return

        acc, report, cm, f_imp, f_names = self.metrics
        try:
            generate_json_report(
                acc,
                report,
                confusion_matrix=cm,
                feature_importances=f_imp,
                feature_names=f_names,
                source_csv=self.data_path,
                app_version=APP_VERSION,
            )
            self._set_status(
                f"JSON-звіт збережено у файл: {os.path.abspath('project_report.json')}",
                "success",
            )
        except Exception as error:
            self._set_status(f"Не вдалося зберегти JSON-звіт: {error}", "error")
            messagebox.showerror("Помилка", f"Не вдалося зберегти JSON-звіт:\n{error}")

    def predict(self):
        try:
            att = float(self.ent_att.get())
            grd = float(self.ent_grd.get())
            act = float(self.ent_act.get())

            if not 0 <= att <= 100:
                raise ValueError("Відвідуваність має бути в межах від 0 до 100.")
            if not 0 <= grd <= 100:
                raise ValueError("Поточні бали мають бути в межах від 0 до 100.")
            if not 0 <= act <= 10:
                raise ValueError("Активність має бути в межах від 0 до 10.")

            res = predict_student(att, grd, act)

            if res == 1:
                self._set_prediction_state(
                    "Прогноз позитивний: студент, ймовірно, складе іспит. Показники виглядають достатньо сильними.",
                    "success",
                )
                self._set_status(
                    "Прогноз побудовано: студент, ймовірно, складе іспит.",
                    "success",
                )
            else:
                self._set_prediction_state(
                    "Прогноз ризиковий: студент, ймовірно, не складе іспит. Варто звернути увагу на відвідуваність, оцінки або активність.",
                    "warning",
                )
                self._set_status(
                    "Прогноз побудовано: є ризик, що студент не складе іспит.",
                    "warning",
                )

        except ValueError as error:
            self._set_prediction_state(str(error), "error")
            self._set_status(f"Помилка у введених даних: {error}", "error")
        except Exception as error:
            self._set_prediction_state(str(error), "error")
            self._set_status(f"Не вдалося побудувати прогноз: {error}", "error")
            messagebox.showerror("Помилка", str(error))


def run_app():
    root = tk.Tk()
    App(root)
    root.mainloop()
