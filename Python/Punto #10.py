Peso_engrane_g = 112
Peso_cilindro_g = 75

número_de_engranes = int(input("Por favor, ingresa el número de engranes vendidos: "))
número_de_cilindros = int(input("Por favor, ingresa el número de cilindros vendidos: "))

Peso_total_kg = (número_de_engranes * Peso_engrane_g + número_de_cilindros * Peso_cilindro_g) 

print("El peso total del paquete que será enviado es de :", Peso_total_kg, "gramos")