import tkinter as tk
from tkinter import messagebox, ttk
import requests

SERVER_URL = "http://127.0.0.1:5050"

class SchoolJournalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Школьный журнал - Администратор")
        self.root.geometry("900x600")
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.current_user = None
        self.setup_login_ui()

    def setup_login_ui(self):
        self.login_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        inner = tk.Frame(self.login_frame, padx=20, pady=20, bd=1, relief="solid")
        inner.pack()
        
        tk.Label(inner, text="Добро пожаловать в журнал", font=("Arial", 12, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
        
        tk.Label(inner, text="Логин:").grid(row=1, column=0, sticky="e", pady=5)
        self.user_ent = tk.Entry(inner)
        self.user_ent.grid(row=1, column=1, pady=5, padx=5)
        self.user_ent.insert(0, "admin")
        
        tk.Label(inner, text="Пароль:").grid(row=2, column=0, sticky="e", pady=5)
        self.pass_ent = tk.Entry(inner, show="*")
        self.pass_ent.grid(row=2, column=1, pady=5, padx=5)
        self.pass_ent.insert(0, "admin")
        
        btn_frame = tk.Frame(inner)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=15)
        
        tk.Button(btn_frame, text="Войти", width=10, command=self.login).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Выход", width=10, command=self.root.quit).pack(side="left", padx=5)

    def login(self):
        u = self.user_ent.get()
        p = self.pass_ent.get()
        try:
            resp = requests.post(f"{SERVER_URL}/login", json={"username": u, "password": p})
            if resp.status_code == 200:
                self.current_user = resp.json()
                self.login_frame.destroy()
                self.setup_main_ui()
            else:
                messagebox.showerror("Ошибка", "Неверный логин или пароль")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Сервер не отвечает: {e}")

    def setup_main_ui(self):
        # Top Menu / Tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True)
        
        # Tab 1: Students
        self.tab_students = tk.Frame(self.notebook)
        self.notebook.add(self.tab_students, text="  Ученики  ")
        self.setup_crud_tab(self.tab_students, ["ID", "ФИО", "Класс"], "students")
        
        # Tab 2: Grades
        self.tab_grades = tk.Frame(self.notebook)
        self.notebook.add(self.tab_grades, text="  Оценки  ")
        self.setup_grades_tab(self.tab_grades)

        # Tab 3: Users
        self.tab_users = tk.Frame(self.notebook)
        self.notebook.add(self.tab_users, text="  Пользователи  ")
        tk.Label(self.tab_users, text="Управление пользователями системы").pack(pady=20)
        
        # При переключении на вкладку "Оценки" — обновляем списки учеников
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_change)

    def on_tab_change(self, event):
        selected_tab = self.notebook.index(self.notebook.select())
        if selected_tab == 1: # Вкладка "Оценки"
            self.refresh_grades_data()

    def setup_crud_tab(self, frame, columns, entity_type):
        # Toolbar
        toolbar = tk.Frame(frame, height=40, bg="#e1e1e1", bd=1, relief="raised")
        toolbar.pack(side="top", fill="x")
        
        tk.Button(toolbar, text="+", width=3, command=lambda: self.add_record(entity_type)).pack(side="left", padx=2, pady=2)
        tk.Button(toolbar, text="✎", width=3).pack(side="left", padx=2, pady=2)
        tk.Button(toolbar, text="✘ Удалить", command=lambda: self.delete_record(entity_type)).pack(side="left", padx=2, pady=2)
        tk.Button(toolbar, text="⟳ Обновить", command=lambda: self.refresh_table(entity_type)).pack(side="left", padx=5, pady=2)
        
        # Filter
        filter_frame = tk.Frame(frame, pady=5)
        filter_frame.pack(fill="x")
        tk.Label(filter_frame, text="Поиск:").pack(side="left", padx=5)
        ent_search = tk.Entry(filter_frame)
        ent_search.pack(side="left", fill="x", expand=True, padx=5)
        tk.Button(filter_frame, text="Найти", command=lambda: self.refresh_table(entity_type, ent_search.get())).pack(side="left", padx=5)

        # Table
        tree = ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=100)
        tree.pack(fill="both", expand=True)
        
        if entity_type == "students": self.tree_students = tree
        self.refresh_table(entity_type)

    def setup_grades_tab(self, frame):
        ctrl_frame = tk.LabelFrame(frame, text=" Управление оценками ", padx=10, pady=10)
        ctrl_frame.pack(fill="x", padx=10, pady=5)
        
        tk.Label(ctrl_frame, text="Ученик:").grid(row=0, column=0, padx=5)
        self.grade_student_cb = ttk.Combobox(ctrl_frame, state="readonly", width=30)
        self.grade_student_cb.grid(row=0, column=1, padx=5)
        
        tk.Label(ctrl_frame, text="Предмет:").grid(row=0, column=2, padx=5)
        self.grade_subject_cb = ttk.Combobox(ctrl_frame, state="readonly")
        self.grade_subject_cb.grid(row=0, column=3, padx=5)

        tk.Label(ctrl_frame, text="Оценка:").grid(row=0, column=4, padx=5)
        self.grade_val_ent = tk.Entry(ctrl_frame, width=5)
        self.grade_val_ent.grid(row=0, column=5, padx=5)
        
        tk.Button(ctrl_frame, text="▶ Поставить", bg="#90ee90", command=self.submit_grade).grid(row=0, column=6, padx=10)
        
        self.tree_grades = ttk.Treeview(frame, columns=("ID", "Ученик", "Предмет", "Оценка"), show="headings")
        for col in ("ID", "Ученик", "Предмет", "Оценка"):
            self.tree_grades.heading(col, text=col)
        self.tree_grades.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Загрузка данных для списков
        self.refresh_grades_data()

    def refresh_grades_data(self):
        try:
            # Студенты
            ss = requests.get(f"{SERVER_URL}/students").json()
            self.student_map = {s['full_name']: s['id'] for s in ss}
            self.grade_student_cb['values'] = list(self.student_map.keys())
            
            # Предметы
            subs = requests.get(f"{SERVER_URL}/subjects").json()
            self.subject_map = {s['name']: s['id'] for s in subs}
            self.grade_subject_cb['values'] = list(self.subject_map.keys())

            # Оценки в таблице
            gs = requests.get(f"{SERVER_URL}/grades").json()
            for i in self.tree_grades.get_children(): self.tree_grades.delete(i)
            for g in gs:
                self.tree_grades.insert("", "end", values=(g['id'], g['student'], g['subject'], g['value']))
        except Exception as e: print(f"Error refreshing grades: {e}")

    def submit_grade(self):
        s_name = self.grade_student_cb.get()
        sub_name = self.grade_subject_cb.get()
        val = self.grade_val_ent.get()
        
        if not s_name or not sub_name or not val:
            messagebox.showwarning("Внимание", "Заполните все поля")
            return
            
        try:
            requests.post(f"{SERVER_URL}/grades", json={
                "student_id": self.student_map[s_name],
                "subject_id": self.subject_map[sub_name],
                "value": int(val)
            })
            self.refresh_grades_data()
            self.grade_val_ent.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить оценку: {e}")

    def refresh_table(self, entity, filt=""):
        if entity == "students":
            try:
                resp = requests.get(f"{SERVER_URL}/students", params={"filter": filt})
                if resp.status_code == 200:
                    for i in self.tree_students.get_children(): self.tree_students.delete(i)
                    for s in resp.json():
                        self.tree_students.insert("", "end", values=(s['id'], s['full_name'], s['class_name']))
            except: pass

    def add_record(self, entity):
        if entity == "students":
            win = tk.Toplevel(self.root)
            win.title("Добавить ученика")
            win.geometry("300x200")
            
            tk.Label(win, text="ФИО:").pack(pady=5)
            name_ent = tk.Entry(win)
            name_ent.pack()
            
            tk.Label(win, text="Класс:").pack(pady=5)
            cls_ent = tk.Entry(win)
            cls_ent.pack()
            
            def save():
                requests.post(f"{SERVER_URL}/students", json={
                    "full_name": name_ent.get(),
                    "class_name": cls_ent.get()
                })
                self.refresh_table("students")
                self.refresh_grades_data() # Обновляем данные для вкладок оценок
                win.destroy()
                
            tk.Button(win, text="Сохранить", command=save).pack(pady=10)

    def delete_record(self, entity):
        if entity == "students":
            sel = self.tree_students.selection()
            if not sel: return
            sid = self.tree_students.item(sel[0])['values'][0]
            if messagebox.askyesno("Удаление", f"Удалить запись ID {sid}?"):
                requests.delete(f"{SERVER_URL}/students/{sid}")
                self.refresh_table("students")

if __name__ == "__main__":
    root = tk.Tk()
    app = SchoolJournalApp(root)
    root.mainloop()
