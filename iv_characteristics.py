import pandas as pd
import matplotlib.pyplot as plt

# Read data
df = pd.read_csv("Diode_IV_Temperature.csv")

plt.figure(figsize=(10,6))

# Plot one curve for each temperature
for temp, group in df.groupby("T (C)"):
    plt.plot(group["V (V)"],
             group["I (mA)"],
             marker='o',
             linewidth=2,
             label=f"{temp} °C")

plt.title("Diode I-V Characteristics")
plt.xlabel("Voltage (V)")
plt.ylabel("Current (mA)")
plt.grid(True)
plt.legend(title="Temperature")

plt.tight_layout()
plt.savefig("IV_Characteristics.png", dpi=350)
plt.show()