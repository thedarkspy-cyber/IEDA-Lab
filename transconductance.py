import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the CSV file
df = pd.read_csv("MOSFET_ID_VGS.csv")

# Use the highest VDS value
max_vds = df["V_DS (V)"].max()
data = df[df["V_DS (V)"] == max_vds]

# Sort by VGS
data = data.sort_values("V_GS (V)")

vgs = data["V_GS (V)"].values
id_ = data["I_D (mA)"].values

# Calculate transconductance
gm = np.gradient(id_, vgs)

# Find peak gm
peak_index = np.argmax(gm)
peak_gm = gm[peak_index]
peak_vgs = vgs[peak_index]

print("Maximum gm =", peak_gm, "mA/V")
print("Occurs at VGS =", peak_vgs, "V")

# Plot
plt.figure(figsize=(8,6))
plt.plot(vgs, gm, marker='o', linewidth=2)
plt.scatter(peak_vgs, peak_gm, color='red', label='Peak gm')

plt.annotate(f"Peak = {peak_gm:.2f}",
             (peak_vgs, peak_gm),
             xytext=(10,10),
             textcoords="offset points")

plt.title("Transconductance (gm)")
plt.xlabel("VGS (V)")
plt.ylabel("gm (mA/V)")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig("Transconductance.png", dpi=300)
plt.show()