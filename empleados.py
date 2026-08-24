nombre = input("Nombre del empleado: ")
sueldo = float(input("Sueldo base: "))
horas_extra = int(input("Horas extra: "))

if horas_extra < 0:
    print("Horas extra no válidas")
else:
    pago_horas_extra = horas_extra * 20

    if horas_extra > 10:
        bono = 100
    else:
        bono = 0

    sueldo_total = sueldo + pago_horas_extra + bono

    print()
    print("Empleado:", nombre)
    print(f"Sueldo base: S/ {sueldo:.2f}")
    print(f"Pago horas extra: S/ {pago_horas_extra:.2f}")
    print(f"Bono: S/ {bono:.2f}")
    print(f"Sueldo total: S/ {sueldo_total:.2f}")