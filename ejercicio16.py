user_grade1 = int(input("Ingrese la primera nota => "))
user_grade2 = int(input("Ingrese la segunda nota => "))   
user_grade3 = int(input("Ingrese la tercera nota => ")) 

average = (user_grade1 + user_grade2 + user_grade3) / 3

if average >= 60:
    print(f"Aprobado, ya que su promedio estudiantil es de {average}")
elif average >= 55 and average <= 59:
    print(f"En recuperación, ya que su promedio estudiantil es de {average}")
else:
    print(f"Reprobado, ya que su promedio estudiantil es de {average}")

