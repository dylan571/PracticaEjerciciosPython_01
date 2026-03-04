user_age = int(input("Ingresa tu edad =>"))
user_stratum = int(input("Ingresa tu estrato =>"))

if (18 <= user_age <= 25) and (1 <= user_stratum <= 3):
    print("Aplica para el subsidio")
else:
    print("No aplica")