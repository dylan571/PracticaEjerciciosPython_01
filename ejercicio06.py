prod_price = float(input("Ingresa el precio de tu producto para calcular el IVA=>"))
prod_iva = prod_price * 0.19
total_price = prod_iva + prod_price
print("IVA =>", prod_iva)
print("TOTAL =>", total_price)