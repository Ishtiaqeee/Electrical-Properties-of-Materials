import math
t = input("Type of crystal structure (BCC/FCC): ").upper()
if t != "BCC" and t != "FCC":
    print("Invalid type.")
    quit()
rho = float(input("Density (kg/m³): "))
M = float(input("Atomic mass (kg/mol): "))
NA = float(input("Avogadro's number: "))
if t == "BCC":
    n = 2
    R_factor = math.sqrt(3) / 4
else:
    n = 4
    R_factor = math.sqrt(2) / 4
a = ((n * M / NA) / rho) ** (1/3)
R = R_factor * a
C = rho * NA / M / 1e6
print("a =", a, "m")
print("R =", R, "m")
print("C =", C, "atoms/mm³")
