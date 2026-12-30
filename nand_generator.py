import re

print("================================")
print("      AI CMOS CIRCUIT DESIGNER")
print("================================")

command = input("Describe your circuit: ").lower()

if "nand" not in command:
    print("Currently, only NAND gates are supported.")
    raise SystemExit

match = re.search(r"(\d+(?:\.\d+)?)\s*v", command)
vdd = float(match.group(1)) if match else 1.8

if not 0.1 <= vdd <= 5.0:
    print("Supply voltage must be between 0.1V and 5V.")
    raise SystemExit

spice_code = f"""
* Two-input CMOS NAND gate
VDD vdd 0 DC {vdd}

VA a 0 PULSE(0 {vdd} 0 100p 100p 10n 20n)
VB b 0 PULSE(0 {vdd} 0 100p 100p 20n 40n)

* PMOS transistors in parallel
MP1 y a vdd vdd PM W=2u L=180n
MP2 y b vdd vdd PM W=2u L=180n

* NMOS transistors in series
MN1 y a n1 0 NM W=1u L=180n
MN2 n1 b 0 0 NM W=1u L=180n

CLOAD y 0 10f

.model NM NMOS (LEVEL=1 VTO=0.45 KP=120u LAMBDA=0.02)
.model PM PMOS (LEVEL=1 VTO=-0.45 KP=50u LAMBDA=0.02)

.control
tran 50p 80n
set wr_singlescale
set wr_vecnames
wrdata nand_waveform.txt v(a) v(b) v(y)
.endc

.end
"""

with open("nand_generated.cir", "w") as file:
    file.write(spice_code)

print("\nNAND gate generated successfully!")
print("Supply voltage:", vdd, "V")
print("Generated file: nand_generated.cir")