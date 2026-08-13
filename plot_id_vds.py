import pandas as pd
import matplotlib.pyplot as plt
import numpy as ny

# Read the CSV file
df = pd.read_csv("MOSFET_ID_VDS.csv")

plt.figure(figsize=(10,6))

# Plot one curve for each gate voltage
for v_gs, group in df.groupby("V_GS (V)"):
    plt.plot(group["V_DS (V)"],
             group["I_D (mA)"],
             marker='o',
             linewidth=2,
             label=f"VGS = {v_gs} V")

plt.title("MOSFET Output Characteristics")
plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("ID_VDS.png", dpi=300)
plt.show()