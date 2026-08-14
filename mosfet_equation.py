import numpy as np
import matplotlib.pyplot as plt
import math

Vth = (2 * 0.026 * 13.41) + 6*0.026       
mu = 400e-4        
Cox = 1e-12 / (3*1e-9)        
W = 4e-6           
L = 0.18e-6  
g = math.sqrt(2*1.6*1e-19*1e-12*1e16)/Cox
a = 1 + g/2*math.sqrt((0.026 * 13.41))

k = mu * Cox * (W / L)

VGS_values = [1,2,3]

VDS = np.linspace(0, 4, 100)

plt.figure(figsize=(10,6))

for VGS in VGS_values:
    ID = []

    for V in VDS:

        if VGS <= Vth:
            current = 0

        elif V < (VGS - Vth):
            current = k * ((VGS - Vth) * V - (V**2) / 2)

        else:
            current = 0.5 * k * (VGS - Vth)**2

        ID.append(current * 1000)   

    plt.plot(VDS, ID, linewidth=2, label=f"VGS = {VGS} V")

plt.title("MOSFET ID-VDS Characteristics (SPICE 1)")
plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig("MOSFET_SPICE1.png", dpi=350)
plt.show()

for VGS in VGS_values:
    ID = []

    for V in VDS:

        if VGS <= Vth:
            current = 0

        elif V < (VGS - Vth)/2:
            current = k * ((VGS - Vth) * V - a*(V**2)/2)

        else:
            current = 0.5 * k * (VGS - Vth)**2 / a

        ID.append(current * 1000)   

    plt.plot(VDS, ID, linewidth=2, label=f"VGS = {VGS} V")

plt.title("MOSFET ID-VDS Characteristics (SPICE 3)")
plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig("MOSFET_SPICE3.png", dpi=350)
plt.show()