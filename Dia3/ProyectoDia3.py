texto_usuario = input('Ingrese un texto para su proxima analizacion: ').lower()
letras_usuario = []
letras_usuario.append(input('ingrese la primer letra a analizar: ').lower())
letras_usuario.append(input('ingrese la segunda letra a analizar: ').lower())
letras_usuario.append(input('ingrese la tercer letra a analizar: ').lower())

print(f'La letra "{letras_usuario[0]}" aparecio {texto_usuario.count(letras_usuario[0])} veces, '
      f'la letra "{letras_usuario[1]}" aparecio {texto_usuario.count(letras_usuario[1])} veces, '
      f'la letra "{letras_usuario[2]}" aparecio {texto_usuario.count(letras_usuario[2])} veces ')

largo_texto = texto_usuario.split()

print(f'En el texto hay un total de {len(largo_texto)} palabras')
print(f'La primer letra del texto es {texto_usuario[0].upper()} y la ultima letra es {texto_usuario[-1]}')

largo_texto.reverse()
texto_dado_vuelta = " ".join(largo_texto)
print(f'El texto dado vuelta quedaria: {texto_dado_vuelta.capitalize()}')
palabra_python = 'python' in texto_usuario
diccionario_booleano = {True:'si esta', False:'no esta'}
print(f'La palabra "Python" {diccionario_booleano[palabra_python]} en el texto')