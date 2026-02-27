import tkinter as tk
from tkinter import ttk, messagebox
import re

class PasswordCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Проверка пароля")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        self.password_var = tk.StringVar()
        self.result_var = tk.StringVar(value="Введите пароль для проверки")

        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        ttk.Label(main_frame, text="Проверка надёжности пароля",
                  font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        ttk.Label(main_frame, text="Пароль:").grid(row=1, column=0, sticky=tk.W, pady=5)
        password_entry = tk.Entry(main_frame, textvariable=self.password_var, width=30, font=("TkDefaultFont", 10))
        password_entry.grid(row=1, column=1, pady=5, padx=(10, 0), sticky=(tk.W, tk.E))

        check_btn = ttk.Button(main_frame, text="Проверить пароль", command=self.check_password)
        check_btn.grid(row=2, column=0, columnspan=2, pady=20)

        self.result_label = ttk.Label(main_frame, textvariable=self.result_var,
                             wraplength=350, justify="center", font=("Arial", 9))
        self.result_label.grid(row=3, column=0, columnspan=2, pady=10)

        requirements_frame = ttk.LabelFrame(main_frame, text="Требования к паролю", padding="10")
        requirements_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)

        requirements = [
            "Минимум 8 символов",
            "Хотя бы одна цифра",
            "Хотя бы одна буква",
            "Хотя бы один специальный символ (!@#$%^&*)"
        ]

        for i, req in enumerate(requirements):
            ttk.Label(requirements_frame, text=f"• {req}").grid(row=i, column=0, sticky=tk.W)

        self.root.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

    def check_password(self):
        """Функция проверки пароля на соответствие требованиям"""
        password = self.password_var.get()

        if not password:
            self.result_var.set("Введите пароль для проверки")
            self.result_label.configure(foreground="black")
            return

        checks = {
            "length": len(password) >= 8,
            "digit": bool(re.search(r"\d", password)),
            "letter": bool(re.search(r"[a-zA-Z]", password)),
            "special": bool(re.search(r"[#@#$%^&*]", password))
        }

        passed_checks = sum(checks.values())
        total_checks = len(checks)

        if passed_checks == total_checks:
            result_text = "✓ Пароль надёжный!"
            color = "green"
        else:
            missing = []
            if not checks["length"]:
                missing.append("минимум 8 символов")
            if not checks["digit"]:
                missing.append("хотя бы одну цифру")
            if not checks["letter"]:
                missing.append("хотя бы одну букву")
            if not checks["special"]:
                missing.append("хотя бы один спецсимвол (!@#$%^&*)")

            result_text = f"✗ Пароль ненадёжный. Добавьте: {', '.join(missing)}"
            color = "red"

        self.result_var.set(result_text)
        self.result_label.configure(foreground=color)

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordCheckerApp(root)
    root.mainloop()
