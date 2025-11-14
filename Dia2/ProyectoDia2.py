nombre_empleado = input("Ingrese su nombre: ")
total_ventas = float(input(f"Hola {nombre_empleado}! Cuanto vendiste este mes? "))

print(f"Genial {nombre_empleado}, este vendiste ${total_ventas}. Lo que significa que con tu comision del 13% tu ganancia es del ${round((total_ventas*13)/100, 2)}")
