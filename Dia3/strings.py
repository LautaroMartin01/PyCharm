from xml.dom.minidom import ProcessingInstruction

mi_texto = "Hola Mundo"
resultado = mi_texto[0]
resutado2 = mi_texto[-5]
resultado3 = mi_texto.index("l")
resultado4 = mi_texto.index("Mundo")
resultado5 = mi_texto.index("a",0,8)
resultado6 = mi_texto.rindex("o")
print(resultado)
print(resutado2)
print(resultado3)
print(resultado4)
print(resultado5)
print(resultado6)
print(mi_texto.index("o"))

texto = "ABCDEFGHIJK"
fragmento = texto[1:5]
fragmento2 = texto[1:6:2]
fragmento3 = texto[::3]
fragmento4 = texto[::-1]
fragmento5 = texto[9]
print(fragmento)
print(fragmento2)
print(fragmento3)
print(fragmento4)

texto2 = "Prueba de textos"

prueba = texto2.upper()
prueba2 = texto2[3].upper()
prueba3 = texto2.lower()
prueba4 = texto2.capitalize()
prueba5 = texto2.title()
prueba6 = texto2.split()
prueba7 = texto2.split("t")
prueba8 = texto2.find("text")
prueba9 = texto2.find("z")
prueba10 = texto2.rfind("o")
prueba11 = texto2.replace("textos", "matematica")
prueba13 = prueba11.replace("Prueba", "Leccion")
prueba12 = texto2.replace("e", "z")

print(prueba)
print(prueba2)
print(prueba3)
print(prueba4)
print(prueba5)
print(prueba6)
print(prueba7)
print(prueba8)
print(prueba9)
print(prueba10)
print(prueba11)
print(prueba12)
print(prueba13)

a = "Me"
b = "gusta"
c = "jugar"
d = "al"
e = "padel"
f = " ".join([a, b.upper(), c.capitalize(), d.upper(), e])

print(f)


propiedad = "Hola, como estas?"

print(propiedad * 3)

salto_de_linea = """El sol, un gran farol,
enciende la mañana,
y un pájaro cantor
despierta en la ventana."""

print(salto_de_linea)
print("sol" in salto_de_linea)
print("luna" in salto_de_linea)
print("sol" not in salto_de_linea)
print("luna" not in salto_de_linea)
print(len(salto_de_linea))




