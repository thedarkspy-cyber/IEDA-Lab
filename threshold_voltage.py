import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("MOSFET_ID_VGS.csv")

# Use the highest VDS
max_vds = df["V_DS (V)"].max()
data = df[df["V_DS (V)"] == max_vds]

# Sort data
data = data.sort_values("V_GS (V)")

vgs = data["V_GS (V)"].values
id_ = data["I_D (mA)"].values

# Square root method
sqrt_id = np.sqrt(id_)

# Linear fit
m, c = np.polyfit(vgs, sqrt_id, 1)

# Threshold voltage
vth = -c / m

print(f"Estimated Threshold Voltage (Vth) = {vth:.3f} V")

# Plot
plt.figure(figsize=(8,6))

plt.plot(vgs, sqrt_id, 'o-', label='√ID')
plt.plot(vgs, m*vgs + c, '--', label='Linear Fit')

plt.axvline(vth, color='red', linestyle='--',
            label=f'Vth = {vth:.3f} V')

plt.xlabel("VGS (V)")
plt.ylabel("√ID")
plt.title("Threshold Voltage Extraction")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig("Threshold_Voltage.png", dpi=300)
plt.show()