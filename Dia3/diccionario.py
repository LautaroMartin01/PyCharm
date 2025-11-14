diccionario = {"c1":"valor1", "c2":"valor2"}
print(type(diccionario))
resultado = diccionario["c1"]
print(resultado)

cliente = {"nombre": "Valentina", "apellido":"Leitao", "edad":24, "altura":1.5}
consulta = cliente["nombre"]
print(consulta)
print(f"El nombre de mi cliente es {consulta} y su edad es {cliente["edad"]}")

dic = { "c1":100, "c2":["a", "c"], "c3":{"s1":100, "s2":200}}
print(dic)
print(dic["c2"][1])
print(dic["c3"]["s1"])

dic2 = {"c1":["a","b","c"], "c2":["d","e","f"]}
print(dic2["c2"][1].upper())

dic3 = {"c1":["a","b","c"], "c2":["d",10,"f"]}
print(dic3["c2"][1]-1)

dic4 = {1:"a", 2:"b"}
dic4[3] = "c"
print(dic4)

dic5 = {1:"a", 2:"b"}
dic5[2] = "B"
print(dic5)

print(dic3.keys())
print(dic3.values())
print(dic3.items())