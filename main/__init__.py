import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import numpy as np
from _socket import if_indextoname

def simulate_motion(pxA, pyA, vxA, vyA,rA,mA,pxB, pyB, vxB, vyB,rB,mB, steps=50, dt=0.1):
    x_valsA = [pxA]
    y_valsA = [pyA]
    x_valsB = [pxB]
    y_valsB = [pyB]
    M = mA + mB
    d = np.linalg.norm(pxA - pxB)**2
    for _ in range(steps):
        pxA += vxA * dt
        pyA += vyA * dt
        x_valsA.append(pxA)
        y_valsA.append(pyA)
        pxB += vxB * dt
        pyB += vyB * dt
        x_valsB.append(pxB)
        y_valsB.append(pyB)
        if np.hypot(pxA - pxB, pyA - pyB) < (rA+rB):  # Simple collision detection   
            posA = np.array([pxA, pyA])
            posB = np.array([pxB, pyB])
            velA = np.array([vxA, vyA])
            velB = np.array([vxB, vyB])
            normal = posA - posB
            normal = normal / np.linalg.norm(normal)
            vA_n = np.dot(velA, normal)
            vB_n = np.dot(velB, normal)
            # Elastic collision (e=1)
            vA_n_new = (vA_n * (mA - mB) + 2 * mB * vB_n) / (mA + mB)
            vB_n_new = (vB_n * (mB - mA) + 2 * mA * vA_n) / (mA + mB)
            velA = velA + (vA_n_new - vA_n) * normal
            velB = velB + (vB_n_new - vB_n) * normal
            vxA, vyA = velA
            vxB, vyB = velB 

    return x_valsA, y_valsA, x_valsB, y_valsB

def generate_plot(pxA, pyA, vxA, vyA,rA,mA,pxB, pyB, vxB, vyB,rB,mB, steps, dt):
    x_valsA, y_valsA, x_valsB, y_valsB = simulate_motion(pxA, pyA, vxA, vyA,rA,mA,pxB, pyB, vxB, vyB,rB,mB, steps, dt)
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
        pxA = float(entry_pxA.get())
        pyA = float(entry_pyA.get())
        vxA = float(entry_vxA.get())
        vyA = float(entry_vyA.get())
        rA = float(entry_rA.get())
        mA = float(entry_mA.get())
        pxB = float(entry_pxB.get())
        pyB = float(entry_pyB.get())
        vxB = float(entry_vxB.get())
        vyB = float(entry_vyB.get())
        rB = float(entry_rB.get())
        mB = float(entry_mB.get())
        steps = int(entry_steps.get())
        dt = float(entry_dt.get())

        generate_plot(pxA, pyA, vxA, vyA,rA,mA,pxB, pyB, vxB, vyB,rB,mB, steps, dt)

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
    entry_vxA.grid(row=2, column=1)

    tk.Label(root, text="Velocity Y of A").grid(row=3, column=0)
    entry_vyA = tk.Entry(root)
    entry_vyA.grid(row=3, column=1)
    
    tk.Label(root, text="Radious Y of A").grid(row=4, column=0)
    entry_rA = tk.Entry(root)
    entry_rA.grid(row=4, column=1)
    
    tk.Label(root, text="Mass of A").grid(row=5, column=0)
    entry_mA = tk.Entry(root)
    entry_mA.grid(row=5, column=1)
    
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
    
    tk.Label(root, text="Radious Y of B").grid(row=4, column=2)
    entry_rB = tk.Entry(root)
    entry_rB.grid(row=4, column=3)
    
    tk.Label(root, text="Mass Y of A").grid(row=5, column=2)
    entry_mB = tk.Entry(root)
    entry_mB.grid(row=5, column=3)
    
    tk.Label(root, text="Elasticity").grid(row=6, column=0)
    entry_e = tk.Entry(root)
    entry_e.grid(row=6, column=1)

    tk.Label(root, text="Steps").grid(row=7, column=0)
    entry_steps = tk.Entry(root)
    entry_steps.insert(0, "50")
    entry_steps.grid(row=7, column=1)

    tk.Label(root, text="Time Step dt").grid(row=8, column=0)
    entry_dt = tk.Entry(root)
    entry_dt.insert(0, "0.1")
    entry_dt.grid(row=7, column=1)

    submit_btn = tk.Button(root, text="Generate Plot", command=on_submit)
    submit_btn.grid(row=9, column=1, columnspan=2)

    root.mainloop()

if __name__ == "__main__":
    run_app()
