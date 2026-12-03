a = 0
while(a < 10):
    print(a)
    a = a+1    
a = input ("Ingrese la contraseña: ")
if (a == "12345"):
    print ("Bienvenido")
elif (a == "1234"):
    print("Incorrecto,falta el ultimo número")
else:
    print("Contraseña Incorrecta")        
print("========================================")
print("               ¡CALCULADORA!              ")
print("========================================")

while True:
    print("")
    print("Qué tipo de operación deseas hacer?")
    print("1.Suma")
    print("2.Resta")
    print("3.Potencia")
    print("4.Multiplicación")
    print("5.División")
    print("6.Radicación")
    print("7.Salir")
    print("---------------------------------")

    opción = input("Elige una opción:")

    if opción == "1":
        num1 = input("Ingrese el primer número:")
        num1 = int (num1)
        num2 = input("Ingrese el segunda número:")
        num2 = int (num2)
        print("El resultado de la suma es:",num1 + num2)

    elif opción == "2":
        num1 = input ("Ingrese el primer número:")
        num1 = int (num1)
        num2 = input ("Ingrese el segundo número:")
        num2 = input (num2)
        print("El resultado de la resta es:",num1 - num2)

    elif opción == "3":
        num1 = input ("Ingrese el primer número:")
        num1 = int (num1)
        num2 = input ("Ingrese el segundo número:")
        num2 = int (num2)
        print ("El resultado de la potencia es :",num1**num2)

    elif opción == "4": 
        num1 = input ("Ingrese el primer número:")
        num1 = int (num1)
        num2 = input ("Ingrese el segundo número:")
        num2 = int (num2)
        print ("El resultado de la multiplicación es:",num1*num2)

    elif opción == "5":    
        num1 = input ("Ingrese el primer número:")
        num1 = int (num1)
        num2 = input ("Ingrese el segundo número:")
        num2 = int (num2)
        print ("El resultado de la división es:",num1/num2)

    elif opción == "6": 
        num1 = input ("Ingrese el primer número:")
        num1 = int (num1)
        num2 = input ("Ingrese el segundo número:")
        num2 = int (num2)   
        print ("El resultado de la radicación es:",num1**(1/num2))

    elif opción == "7":
        print("¡Gracias por utilizar la calculadora!")    
        break 

    else:
        print("Opción incorrecta.Intente nuevamente.") 



        print("=====================================")
        print("             !HASTA PRONTO!          ")
        print("=====================================")
