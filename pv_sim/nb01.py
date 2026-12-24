import numpy as np
import matplotlib.pyplot as plt


k = 1.380649e-23     # Boltzmann constant, J/K
q = 1.602176634e-19  # electron charge, C


def cell_current(V, Iph, n, I0, T_celsius):
    T = T_celsius + 273.15   # kelvin
    Vt = k * T / q           # thermal voltage
    return Iph - I0 * (np.exp(V / (n * Vt)) - 1)

V = np.linspace(0, 0.7, 500)
I = cell_current(V, Iph=1, I0=1e-8, n=1.3, T_celsius=25)
mask = I >= 0
V, I = V[mask], I[mask]
P = V * I

figures, axes = plt.subplots(1, 2)
label_style = {"fontsize": 14, "color": "orange", "fontweight": "bold"}

IV_plot = axes[0]
PV_plot = axes[1]

IV_plot.plot(V, I)
PV_plot.plot(V, P)

IV_plot.set_xlabel("Voltage", fontdict=label_style)
IV_plot.set_ylabel("Current", fontdict=label_style)

PV_plot.set_xlabel("Voltage", fontdict=label_style)
PV_plot.set_ylabel("Power", fontdict=label_style)

IV_plot.set_title("I-V Curve")
PV_plot.set_title("P-V Curve")

plt.suptitle("PV Curve using the 1 Diode Model without Rsh and Rs")

plt.tight_layout()

plt.savefig("../data/nb01_cell_iv.png", dpi=150)

i = np.argmax(P)
print(f"Vmp = {V[i]:.3f} V, Imp = {I[i]:.3f} A, Pmp = {P[i]:.3f} W")


plt.show()