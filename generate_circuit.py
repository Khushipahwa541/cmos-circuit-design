import re

print("====================================")
print("       AI CMOS CIRCUIT DESIGNER")
print("====================================")

# Take a command from the student
command = input("\nDescribe your circuit: ").lower()

# Identify the circuit type
if "inverter" in command:
    circuit = "inverter"
else:
    print("Sorry! This circuit is not supported yet.")
    raise SystemExit

# Find supply voltage in the command
match = re.search(r"(\d+(?:\.\d+)?)\s*v", command)

if match:
    vdd = float(match.group(1))
else:
    vdd = 1.8

if not 0.1 <= vdd <= 5.0:
    print("Please enter a supply voltage between 0.1V and 5V.")
    raise SystemExit

# Generate SPICE code automatically
spice_code = f"""
* Automatically generated CMOS inverter
* Supply voltage: {vdd}V

VDD vdd 0 DC {vdd}
VIN in 0 PULSE(0 {vdd} 0 100p 100p 5n 10n)

M_N out in 0 0 NM W=1u L=180n
M_P out in vdd vdd PM W=2u L=180n

CLOAD out 0 10f

.model NM NMOS (LEVEL=1 VTO=0.45 KP=120u LAMBDA=0.02)
.model PM PMOS (LEVEL=1 VTO=-0.45 KP=50u LAMBDA=0.02)

.control
tran 50p 40n
set wr_singlescale
set wr_vecnames
wrdata inverter_waveform.txt v(in) v(out)
.endc

.end
"""

# Save the generated circuit
with open("inverter_generated.cir", "w") as file:
    file.write(spice_code)

print("\nCircuit generated successfully!")
print("Circuit type:", circuit)
print("Supply voltage:", vdd, "V")
print("Generated file: inverter_generated.cir")