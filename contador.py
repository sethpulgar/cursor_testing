#calculadora simple de 4 operaciones
while True:
    entrada = input("Escriba 'salir' para terminar o pulse ENTER para continuar: ")
    if entrada.lower() == "salir":
        print("Programa terminado.")
        break
    try:
        numero1 = float(input("Ingrese el primer numero: "))
        numero2 = float(input("Ingrese el segundo numero: "))
        operacion = input("Ingrese la operacion (+, -, *, /): ")
        if operacion == "+":
            resultado = numero1 + numero2
        elif operacion == "-":
            resultado = numero1 - numero2
        elif operacion == "*":
            resultado = numero1 * numero2
        elif operacion == "/":
            if numero2 == 0:
                print("Error: division por cero no es valida.")
                continue
            resultado = numero1 / numero2
        else:
            print("Operacion no valida")
            continue
        print(f"El resultado de la operacion es: {resultado}")
    except Exception as e:
        print("Entrada invalida. Intente de nuevo.")