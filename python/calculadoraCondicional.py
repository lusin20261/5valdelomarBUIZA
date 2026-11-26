print("========================================")
print("               CALCULADORA              ")
print("========================================")

while True:
    print("")
    print("Qué tipo de operación deseas hacer?")
    print("1.Suma")
    print("2.Resta")
    print("3.Potencia")
    print("4.Multiplicación")
    print("5.División")
    print("6.Salir")
    print("---------------------------------")

    opción = input("Elige una opción:")

    if opción == "1":
        num1 = input("Ingresa el primer número:")
        num1 = int (num1)
        num2 = input("Ingresa el segunda número:")
        num2 = int (num2)
        print("El resultado de la suma es:",num1 + num2)
