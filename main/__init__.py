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

def generate_plot(pxA, pyA, vxA, vyA,pxB, pyB, vxB, vyB, steps, dt):
    x_valsA, y_valsA = simulate_motion(pxA, pyA, vxA, vyA, steps, dt)
    x_valsB, y_valsB = simulate_motion(pxB, pyB, vxB, vyB, steps, dt)
    plt.plot(x_valsA, y_valsA, marker="o", label="Object A")
    plt.plot(x_valsB, y_valsB, marker="o", label="Object B")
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
            pxA = float(entry_pxA.get())
            pyA = float(entry_pyA.get())
            vxA = float(entry_vxA.get())
            vyA = float(entry_vyA.get())
            pxB = float(entry_pxB.get())
            pyB = float(entry_pyB.get())
            vxB = float(entry_vxB.get())
            vyB = float(entry_vyB.get())
            steps = int(entry_steps.get())
            dt = float(entry_dt.get())

            generate_plot(pxA, pyA, vxA, vyA,pxB, pyB, vxB, vyB, steps, dt)
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")

    root = tk.Tk()
    root.title("2D Motion Simulator")

    tk.Label(root, text="Initial X Position of A").grid(row=0, column=0)
    entry_pxA = tk.Entry(root) 
    entry_pxA.grid(row=0, column=1)

    tk.Label(root, text="Initial Y Position of A").grid(row=1, column=0)
    entry_pyA = tk.Entry(root)
    entry_pyA.grid(row=1, column=1)

    tk.Label(root, text="Velocity X of A").grid(row=2, column=0)
    entry_vxA = tk.Entry(root)
    entry_vxA.grid(row=2, column
                   =1)

    tk.Label(root, text="Velocity Y of A").grid(row=3, column=0)
    entry_vyA = tk.Entry(root)
    entry_vyA.grid(row=3, column=1)
    
    tk.Label(root, text="Radious Y of A").grid(row=3, column=0)
    entry_vyA = tk.Entry(root)
    entry_vyA.grid(row=3, column=1)
    
    tk.Label(root, text="Velocity Y of A").grid(row=3, column=0)
    entry_vyA = tk.Entry(root)
    entry_vyA.grid(row=3, column=1)
    
    tk.Label(root, text="Initial X Position on B").grid(row=0, column=2)
    entry_pxB = tk.Entry(root)
    entry_pxB.grid(row=0, column=3)

    tk.Label(root, text="Initial Y Position on B").grid(row=1, column=2)
    entry_pyB = tk.Entry(root)
    entry_pyB.grid(row=1, column=3)

    tk.Label(root, text="Velocity X on B").grid(row=2, column=2)
    entry_vxB = tk.Entry(root)
    entry_vxB.grid(row=2, column=3)

    tk.Label(root, text="Velocity Y on B").grid(row=3, column=2)
    entry_vyB = tk.Entry(root)
    entry_vyB.grid(row=3, column=3)
    
    tk.Label(root, text="Velocity Y of A").grid(row=3, column=0)
    entry_vyA = tk.Entry(root)
    entry_vyA.grid(row=3, column=1)
    
    tk.Label(root, text="Velocity Y of A").grid(row=3, column=0)
    entry_vyA = tk.Entry(root)
    entry_vyA.grid(row=3, column=1)
    
    tk.Label(root, text="Velocity Y of A").grid(row=3, column=0)
    entry_vyA = tk.Entry(root)
    entry_vyA.grid(row=3, column=1)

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
