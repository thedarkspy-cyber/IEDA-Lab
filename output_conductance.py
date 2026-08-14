import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("MOSFET_ID_VDS.csv")
max_vgs = df["V_GS (V)"].max()

plt.figure(2, figsize=(10, 6))          # second, separate window

for v_gs, group in df.groupby("V_GS (V)"):
    group = group.sort_values("V_DS (V)")     # guarantee ascending V_DS
    v_ds = group["V_DS (V)"]
    i_d  = group["I_D (mA)"]
    gd   = np.gradient(i_d, v_ds)              # mA/V = mS

    plt.plot(v_ds, gd, marker='s', linestyle='--', linewidth=2,
              label=f"$V_{{GS}}$ = {v_gs} V")

    if v_gs == max_vgs:
        gd_sat  = gd[-3:].mean()               # average last 3 pts, not just 1
        ro_kohm = 1 / gd_sat
        print(f"Highest V_GS = {v_gs} V")
        print(f"gd (saturation) = {gd_sat:.4f} mS")
        print(f"ro = 1/gd = {ro_kohm:.2f} kΩ")

plt.xlabel("$V_{DS}$ (V)")
plt.ylabel("$g_d$ (mS)")
plt.title("Differential Output Conductance")
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(title="Gate-Source Voltage")
plt.tight_layout()
plt.savefig("Output_Conductance.png", dpi=300)
plt.show()