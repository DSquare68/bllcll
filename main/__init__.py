import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import numpy as np

def simulate_motion(px, py, vx, vy, steps=50, dt=0.1):
    x_vals = [px]
    y_vals = [py]

    for _ in range(steps):
        px += vx * dt
        py += vy * dt
        x_vals.append(px)
        y_vals.append(py)

    return x_vals, y_vals

def generate_plot(px, py, vx, vy, steps, dt):
    x_vals, y_vals = simulate_motion(px, py, vx, vy, steps, dt)

    plt.plot(x_vals, y_vals, marker="o")
    plt.xlabel("X Position")
    plt.ylabel("Y Position")
    plt.title("2D Motion Simulation")
    plt.grid(True)
    plt.savefig("motion_plot.png")
    plt.close()
    messagebox.showinfo("Success", "Plot saved as motion_plot.png")

def run_app():
    def on_submit():
        try:
            px = float(entry_px.get())
            py = float(entry_py.get())
            vx = float(entry_vx.get())
            vy = float(entry_vy.get())
            steps = int(entry_steps.get())
            dt = float(entry_dt.get())

            generate_plot(px, py, vx, vy, steps, dt)
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")

    root = tk.Tk()
    root.title("2D Motion Simulator")

    tk.Label(root, text="Initial X Position").grid(row=0, column=0)
    entry_px = tk.Entry(root)
    entry_px.grid(row=0, column=1)

    tk.Label(root, text="Initial Y Position").grid(row=1, column=0)
    entry_py = tk.Entry(root)
    entry_py.grid(row=1, column=1)

    tk.Label(root, text="Velocity X").grid(row=2, column=0)
    entry_vx = tk.Entry(root)
    entry_vx.grid(row=2, column=1)

    tk.Label(root, text="Velocity Y").grid(row=3, column=0)
    entry_vy = tk.Entry(root)
    entry_vy.grid(row=3, column=1)

    tk.Label(root, text="Steps").grid(row=4, column=0)
    entry_steps = tk.Entry(root)
    entry_steps.insert(0, "50")
    entry_steps.grid(row=4, column=1)

    tk.Label(root, text="Time Step dt").grid(row=5, column=0)
    entry_dt = tk.Entry(root)
    entry_dt.insert(0, "0.1")
    entry_dt.grid(row=5, column=1)

    submit_btn = tk.Button(root, text="Generate Plot", command=on_submit)
    submit_btn.grid(row=6, column=0, columnspan=2)

    root.mainloop()

if __name__ == "__main__":
    run_app()
