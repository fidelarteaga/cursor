# 1. Pedir al usuario la ruta de un archivo de texto
# 2. Leer el contenido del archivo
archivo = input("Introduce la ruta del archivo de texto: ")

try: 

    with open(archivo, "r", encoding="utf-8") as f:
        texto = f.read()
except FileNotFoundError:
    print("El archivo especificado no existe.")
    exit(1)

# 3. Separar en palabras
# 4. Contar número total de palabras 
#Separar el contenido en palabras
import re
palabras = re.findall(r"\b\w+", texto.lower())
total_palabras = len(palabras)
print(f"Total de palabras: {total_palabras}")

# 5.(Opcional) Mostrar las 10 palabras más frecuentes y su conteo
from collections import Counter

contador = Counter(palabras)

mas_comunes = contador.most_common(10)
print("Palabras más frecuentes:")
for palabra, freq in mas_comunes:
    print(f"{palabra}: {freq}")