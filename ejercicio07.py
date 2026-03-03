user_worked_hours_per_week = int(input("¿Cuantas horas trabajaste esta semana? "))
user_payment_per_hour = float(input("¿Cuanto ganas por hora?"))

weekly_paycheck = user_worked_hours_per_week * user_payment_per_hour
print("Tu pago semanal sera de =>", weekly_paycheck)