user_km = int(input("Ingrese la cantidad de kilómetros recorridos => "))
user_time = int(input("Ingrese el tiempo recorrido en minutos => "))

payout_amount = user_km * 800

if user_time < 10:
    print("Usted debe pagar $5.000")
else:
    print(f"Usted debe pagar ${payout_amount}")
