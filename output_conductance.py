import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read data
df = pd.read_csv("MOSFET_ID_VDS.csv")

# Select highest gate voltage
max_vgs = df["V_GS (V)"].max()
data = df[df["V_GS (V)"] == max_vgs]

vds = data["V_DS (V)"].values
id_ = data["I_D (mA)"].values

# Calculate output conductance (mA/V)
gd = np.gradient(id_, vds)

# Output resistance (kΩ)
ro = 1 / gd

# Saturation point (maximum VDS)
sat_index = np.argmax(vds)

print("Highest VGS =", max_vgs, "V")
print("Output Conductance at saturation =", gd[sat_index], "mA/V")
print("Output Resistance at saturation =", ro[sat_index], "kΩ")

plt.figure(figsize=(8,6))
plt.plot(vds, gd, marker='o', label='gd')
plt.xlabel("VDS (V)")
plt.ylabel("gd (mA/V)")
plt.title("Output Conductance")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("Output_Conductance.png", dpi=300)
plt.show()