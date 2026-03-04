monthly_paycheck = float(input("Ingresa tu sueldo mensual =>"))



if monthly_paycheck < 1500000:
    print(f"Usted no paga impuestos ya que su sueldo es de {monthly_paycheck}")
elif monthly_paycheck >= 1500000 and monthly_paycheck <= 3000000:
    print(f"Usted debe pagar 5% de impuesto =>{monthly_paycheck*0.05} ya que su sueldo es de {monthly_paycheck}")
else:
    print(f"Usted debe pagar 10% de impuesto =>{monthly_paycheck*0.10} ya que su sueldo es de {monthly_paycheck}")