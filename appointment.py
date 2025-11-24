import tkinter as tk
from tkinter import ttk, messagebox

appointments = []

def add_appointment():
    name = entry_name.get()
    age = entry_age.get()
    doctor = entry_doctor.get()
    date = entry_date.get()
    time = entry_time.get()

    if not (name and age and doctor and date and time):
        messagebox.showerror("Error", "All fields are required")
        return

    appointments.append([name, age, doctor, date, time])
    update_table()

    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_doctor.delete(0, tk.END)
    entry_date.delete(0, tk.END)
    entry_time.delete(0, tk.END)

    messagebox.showinfo("Success", "Appointment added successfully")

def update_table():
    for row in table.get_children():
        table.delete(row)

    for i, appt in enumerate(appointments, start=1):
        table.insert("", "end", values=[i] + appt)

def delete_appointment():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Warning", "Please select an appointment to delete")
        return

    index = int(table.item(selected)["values"][0]) - 1
    del appointments[index]
    update_table()

root = tk.Tk()
root.title("Hospital Appointment Scheduler")
root.geometry("800x500")

frame_form = tk.Frame(root)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Patient Name:").grid(row=0, column=0, padx=5, pady=5)
entry_name = tk.Entry(frame_form)
entry_name.grid(row=0, column=1)

tk.Label(frame_form, text="Age:").grid(row=1, column=0, padx=5, pady=5)
entry_age = tk.Entry(frame_form)
entry_age.grid(row=1, column=1)

tk.Label(frame_form, text="Doctor Name:").grid(row=2, column=0, padx=5, pady=5)
entry_doctor = tk.Entry(frame_form)
entry_doctor.grid(row=2, column=1)

tk.Label(frame_form, text="Date (DD-MM-YYYY):").grid(row=3, column=0, padx=5, pady=5)
entry_date = tk.Entry(frame_form)
entry_date.grid(row=3, column=1)

tk.Label(frame_form, text="Time (HH:MM):").grid(row=4, column=0, padx=5, pady=5)
entry_time = tk.Entry(frame_form)
entry_time.grid(row=4, column=1)

btn_add = tk.Button(frame_form, text="Add Appointment", command=add_appointment)
btn_add.grid(row=5, column=0, columnspan=2, pady=10)

table_frame = tk.Frame(root)
table_frame.pack()

columns = ("No.", "Name", "Age", "Doctor", "Date", "Time")
table = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=120)

table.pack()

btn_delete = tk.Button(root, text="Delete Selected Appointment", command=delete_appointment)
btn_delete.pack(pady=10)

root.mainloop()
