Contraseña_guardada = input("Por favor, define una contraseña: ")
Contraseña_ingresada = input("Por favor, ingresa tu contraseña para acceder: ")
if Contraseña_guardada.lower() == Contraseña_ingresada.lower():
    print("La contraseña ingresada coincide con la guardada.")
else:
    print("La contraseña ingresada no coincide con la guardada.")
    
    print("Acceso denegado. Contraseña incorrecta.")