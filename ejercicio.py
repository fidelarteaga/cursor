#Pedir al usuario una operación(sume, resta, multiplicación, división)
#Pedir al usuario dos números
#Realizar la operación, mostrar el resultado y repetir hasta que el usuario escriba "salir" como operación

while True:
    operacion = input("Escribe la operación que quieres realizar: ")
    if operacion == "salir":
        break
    numero1 = float(input("Escribe el primer número: "))
    numero2 = float(input("Escribe el segundo número: "))
    if operacion == "sumar":
        resultado = numero1 + numero2
    elif operacion == "restar":
        resultado = numero1 - numero2
    elif operacion == "multiplicar":
        resultado = numero1 * numero2
    elif operacion == "dividir":
        resultado = numero1 / numero2
    else:
        print("Operación no válida")
        continue
    print(f"El resultado de la operación es: {resultado}")
    