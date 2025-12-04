import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd

def load_csv():
    path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
    if path:
        try:
            df = pd.read_csv(path)
            messagebox.showinfo("Success", f"Data loaded successfully!\nRows: {len(df)}")
        except Exception as e:
            messagebox.showerror("Error", f"Cannot read file:\n{e}")

def analyze_composite():
    try:
        E_f = float(entry_fiber.get())
        E_m = float(entry_matrix.get())
        Vf = float(entry_volume.get())

        Vm = 1 - Vf
        E_c = E_f * Vf + E_m * Vm
        result_label.config(text=f"Effective Young's Modulus of Composite:\n{E_c:.2f} GPa")
    except:
        messagebox.showerror("Error", "Please check your input values!")

root = tk.Tk()
root.title("Composite Material Analyzer")
root.geometry("450x350")

tk.Label(root, text="Fiber Young's Modulus (GPa)").pack()
entry_fiber = tk.Entry(root); entry_fiber.pack()

tk.Label(root, text="Matrix Young's Modulus (GPa)").pack()
entry_matrix = tk.Entry(root); entry_matrix.pack()

tk.Label(root, text="Fiber Volume Fraction Vf (0–1)").pack()
entry_volume = tk.Entry(root); entry_volume.pack()

tk.Button(root, text="Calculate Composite Properties", command=analyze_composite).pack(pady=10)
tk.Button(root, text="Load CSV File", command=load_csv).pack(pady=5)

result_label = tk.Label(root, text="", fg="blue")
result_label.pack()

root.mainloop()

