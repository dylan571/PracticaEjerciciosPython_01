n1 = int(input("Ingresa el numero 1 =>"))
n2 = int(input("Ingresa el numero 2 =>"))

if n1 > n2:
    print(f"El numero {n1} es mayor que {n2}")
elif n2 > n1:
    print(f"El numero {n2} es mayor que {n1}")
else:
    print("Sus numeros son iguales")