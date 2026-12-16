# employee_gui.py
# Only the window (frontend). All work is done by calling backend.py.

import tkinter as tk
from tkinter import ttk, messagebox
import backend


def refresh_table():
    for row in table.get_children():
        table.delete(row)
    all_emp = backend.get_all_employees()
    for emp_id in all_emp:
        name, dates, skills = all_emp[emp_id]
        table.insert("", "end", iid=emp_id,
                     values=(emp_id, name, dates[0], dates[1], ", ".join(skills)))


def clear_fields():
    id_entry.config(state="normal")
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    birth_entry.delete(0, tk.END)
    join_entry.delete(0, tk.END)
    skills_entry.delete(0, tk.END)


def get_form_data():
    """Read all the input boxes."""
    emp_id = id_entry.get().strip()
    name = name_entry.get().strip()
    birthdate = birth_entry.get().strip()
    joining_date = join_entry.get().strip()
    skills = [s.strip() for s in skills_entry.get().split(",") if s.strip()]
    return emp_id, name, birthdate, joining_date, skills


def add_employee():
    emp_id, name, birthdate, joining_date, skills = get_form_data()
    ok, message = backend.add_employee(emp_id, name, birthdate, joining_date, skills)
    if ok:
        refresh_table()
        clear_fields()
        messagebox.showinfo("Success", message)
    else:
        messagebox.showerror("Error", message)


def select_employee(event):
    emp_id = table.focus()
    emp = backend.get_employee(emp_id)
    if emp is None:
        return
    name, dates, skills = emp

    clear_fields()
    id_entry.insert(0, emp_id)
    id_entry.config(state="disabled")   # ID cannot be changed during update
    name_entry.insert(0, name)
    birth_entry.insert(0, dates[0])
    join_entry.insert(0, dates[1])
    skills_entry.insert(0, ", ".join(skills))


def update_employee():
    emp_id, name, birthdate, joining_date, skills = get_form_data()
    ok, message = backend.update_employee(emp_id, name, birthdate, joining_date, skills)
    if ok:
        refresh_table()
        clear_fields()
        messagebox.showinfo("Success", message)
    else:
        messagebox.showwarning("Select employee", "Click an employee in the table first.")


def delete_employee():
    emp_id = id_entry.get().strip()
    if emp_id == "":
        messagebox.showwarning("Select employee", "Click an employee in the table first.")
        return
    if messagebox.askyesno("Confirm", "Delete this employee?"):
        ok, message = backend.delete_employee(emp_id)
        if ok:
            refresh_table()
            clear_fields()
        else:
            messagebox.showerror("Error", message)


# ---------------- Window ----------------
root = tk.Tk()
root.title("Employee Directory Manager")
root.geometry("750x500")

form = tk.Frame(root, padx=10, pady=10)
form.pack(fill="x")

tk.Label(form, text="Employee ID:").grid(row=0, column=0, sticky="w", pady=3)
id_entry = tk.Entry(form, width=25)
id_entry.grid(row=0, column=1, padx=5)

tk.Label(form, text="Name:").grid(row=0, column=2, sticky="w")
name_entry = tk.Entry(form, width=25)
name_entry.grid(row=0, column=3, padx=5)

tk.Label(form, text="Birthdate (DD-MM-YYYY):").grid(row=1, column=0, sticky="w", pady=3)
birth_entry = tk.Entry(form, width=25)
birth_entry.grid(row=1, column=1, padx=5)

tk.Label(form, text="Joining Date (DD-MM-YYYY):").grid(row=1, column=2, sticky="w")
join_entry = tk.Entry(form, width=25)
join_entry.grid(row=1, column=3, padx=5)

tk.Label(form, text="Skills (comma separated):").grid(row=2, column=0, sticky="w", pady=3)
skills_entry = tk.Entry(form, width=62)
skills_entry.grid(row=2, column=1, columnspan=3, sticky="w", padx=5)

buttons = tk.Frame(root, pady=5)
buttons.pack()

tk.Button(buttons, text="Add", width=10, bg="#4CAF50", fg="white", command=add_employee).grid(row=0, column=0, padx=5)
tk.Button(buttons, text="Update", width=10, bg="#2196F3", fg="white", command=update_employee).grid(row=0, column=1, padx=5)
tk.Button(buttons, text="Delete", width=10, bg="#f44336", fg="white", command=delete_employee).grid(row=0, column=2, padx=5)
tk.Button(buttons, text="Clear", width=10, command=clear_fields).grid(row=0, column=3, padx=5)

columns = ("ID", "Name", "Birthdate", "Joining Date", "Skills")
table = ttk.Treeview(root, columns=columns, show="headings", height=10)
for col in columns:
    table.heading(col, text=col)
    table.column(col, width=130)
table.pack(fill="both", expand=True, padx=10, pady=10)
table.bind("<<TreeviewSelect>>", select_employee)

# ---------------- Start ----------------
backend.load_data()   # load saved data
refresh_table()
root.mainloop()