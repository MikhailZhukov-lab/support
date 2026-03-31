import tkinter as tk
from tkinter import messagebox, filedialog
import os
from ml.model import train_and_evaluate, predict_student
from utils.helpers import plot_results, generate_text_report

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Система прогнозування успішності студентів")
        self.root.geometry("450x550")
        
        self.data_path = "data/students.csv"
        self.metrics = None
        
        self.setup_ui()

    def setup_ui(self):
        title = tk.Label(self.root, text="ML Прогнозування", font=("Helvetica", 16, "bold"))
        title.pack(pady=10)
        
        # Секція навчання
        frame_train = tk.LabelFrame(self.root, text="Навчання моделі", padx=10, pady=10)
        frame_train.pack(fill="x", padx=20, pady=5)
        
        tk.Button(frame_train, text="Вибрати інший CSV (Опціонально)", command=self.load_data).pack(fill="x", pady=2)
        tk.Button(frame_train, text="Навчити модель", command=self.train, bg="lightblue").pack(fill="x", pady=2)
        
        # Секція звітності
        frame_reports = tk.LabelFrame(self.root, text="Звіти та Візуалізація", padx=10, pady=10)
        frame_reports.pack(fill="x", padx=20, pady=5)
        
        tk.Button(frame_reports, text="Показати графіки (Матриця та Ознаки)", command=self.show_graphs).pack(fill="x", pady=2)
        tk.Button(frame_reports, text="Згенерувати текстовий звіт", command=self.save_report).pack(fill="x", pady=2)

        # Секція прогнозування
        frame_pred = tk.LabelFrame(self.root, text="Прогноз для студента", padx=10, pady=10)
        frame_pred.pack(fill="x", padx=20, pady=5)
        
        tk.Label(frame_pred, text="Відвідуваність (%):").grid(row=0, column=0, sticky="w")
        self.ent_att = tk.Entry(frame_pred, width=15)
        self.ent_att.grid(row=0, column=1, pady=2)
        
        tk.Label(frame_pred, text="Поточні бали (0-100):").grid(row=1, column=0, sticky="w")
        self.ent_grd = tk.Entry(frame_pred, width=15)
        self.ent_grd.grid(row=1, column=1, pady=2)
        
        tk.Label(frame_pred, text="Активність (0-10):").grid(row=2, column=0, sticky="w")
        self.ent_act = tk.Entry(frame_pred, width=15)
        self.ent_act.grid(row=2, column=1, pady=2)
        
        tk.Button(frame_pred, text="Прогнозувати", command=self.predict, bg="lightgreen").grid(row=3, columnspan=2, pady=10, sticky="ew")

    def load_data(self):
        filepath = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if filepath:
            self.data_path = filepath
            messagebox.showinfo("Інфо", f"Дані завантажено з:\n{filepath}")

    def train(self):
        try:
            acc, report, cm, f_imp, f_names = train_and_evaluate(self.data_path)
            self.metrics = (acc, report, cm, f_imp, f_names)
            messagebox.showinfo("Успіх!", f"Модель навчено успішно!\nТочність: {acc*100:.2f}%")
        except Exception as e:
            messagebox.showerror("Помилка навчання", str(e))

    def show_graphs(self):
        if not self.metrics:
            messagebox.showwarning("Увага", "Спочатку навчіть модель!")
            return
        _, _, cm, f_imp, f_names = self.metrics
        plot_results(cm, f_imp, f_names)

    def save_report(self):
        if not self.metrics:
            messagebox.showwarning("Увага", "Спочатку навчіть модель!")
            return
        acc, report, _, _, _ = self.metrics
        try:
            generate_text_report(acc, report)
            messagebox.showinfo("Успіх", "Звіт успішно збережено у файлі 'project_report.txt'")
        except Exception as e:
            messagebox.showerror("Помилка", f"Не вдалося зберегти звіт:\n{e}")

    def predict(self):
        try:
            att = float(self.ent_att.get())
            grd = float(self.ent_grd.get())
            act = float(self.ent_act.get())
            
            res = predict_student(att, grd, act)
            
            if res == 1:
                msg = "ПРОГНОЗ: Студент СКЛАДЕ іспит!"
                messagebox.showinfo("Результат прогнозу", msg)
            else:
                msg = "ПРОГНОЗ: Студент НЕ СКЛАДЕ іспит!"
                messagebox.showwarning("Результат прогнозу", msg)
                
        except ValueError:
            messagebox.showerror("Помилка вводу", "Будь ласка, введіть коректні числові значення.")
        except Exception as e:
            messagebox.showerror("Помилка", str(e))

def run_app():
    root = tk.Tk()
    app = App(root)
    root.mainloop()
