import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("nand_waveform.txt", skiprows=1)

time = data[:, 0] * 1e9
a = data[:, 1]
b = data[:, 2]
y = data[:, 3]

plt.figure(figsize=(10, 6))

plt.step(time, a, where="post", label="Input A")
plt.step(time, b, where="post", label="Input B")
plt.step(time, y, where="post", label="NAND Output Y")

plt.title("2-Input CMOS NAND Gate Simulation")
plt.xlabel("Time (ns)")
plt.ylabel("Voltage (V)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()