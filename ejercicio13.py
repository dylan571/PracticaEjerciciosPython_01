prod_price = float(input(f"Ingresa el precio de tu producto, si excedes los $100k tendras 10% de descuento en tu compra =>"))

price_without_disc = prod_price * 0.10
price_with_disc= prod_price - price_without_disc

if prod_price > 100000:
    print(f"Recibiste un descuento del 10%, tu precio total es de {price_with_disc}")
else:
    print(f"Tu precio es de {prod_price}")
