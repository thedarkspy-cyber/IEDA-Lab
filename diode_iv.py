import numpy as np
import matplotlib.pyplot as plt

IS = 1e-12
VT = 0.02585
n_values = [1.0, 1.5, 2.0]

VD = np.arange(0, 0.81, 0.01)
for n in n_values:
    ID = IS * (np.exp(VD / (n * VT)) - 1)
    plt.plot(VD, ID, label=f"n = {n}")

plt.xlabel(r"$V_D$ (V)")
plt.ylabel(r"$I_D$ (A)")
plt.title("Diode I-V Characteristics")
plt.legend()

plt.savefig("diode_iv_linear.png", dpi=300)
plt.show()

plt.figure()

for n in n_values:
    ID = IS * (np.exp(VD / (n * VT)) - 1)
    plt.plot(VD, ID, label=f"n = {n}")

plt.yscale("log")

plt.xlabel(r"$V_D$ (V)")
plt.ylabel(r"$I_D$ (A)")
plt.title("Diode I-V Characteristics (Log Scale)")
plt.legend()

plt.savefig("diode_iv_log.png", dpi=300)
plt.show()

plt.figure()

for n in n_values:
    ID = IS * (np.exp(VD / (n * VT)) - 1)
    gd = np.gradient(ID, VD)

    plt.plot(VD, gd, label=f"n = {n}")

plt.yscale("log")

plt.xlabel(r"$V_D$ (V)")
plt.ylabel(r"$g_d$ (S)")
plt.title("Small-Signal Diode Conductance")
plt.legend()

plt.savefig("diode_conductance.png", dpi=300)
plt.show()