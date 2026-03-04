user_name = input("Ingrese su nombre de usuario =>")
user_password = input("Ingrese su contraseña =>")



if user_name == "admin" and user_password == "1234":
    print("Acceso concedido")
else:
    print("Acceso denegado")