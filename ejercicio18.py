wide_room = int(input("Ingresa el ancho de la habitacion en metros=>"))
length_room = int(input("Ingresa el largo de la habitacion en metros=>"))

area_room = wide_room * length_room

if area_room < 12:
    print(f"El area de su habitacion es de {area_room}, su cuarto es pequeña")
elif area_room >= 12 and area_room <= 20:
    print(f"El area de su habitacion es de {area_room}, su habitacion es mediana")
else:
    print(f"El area de su habitacion es de {area_room}, su habitacion es grande")