Precio_habitual = 3.49
Descuento_porcentaje = 0.60 #60%

Número_de_barras_no_frescas = int(input("Por favor, ingresa el número de barras de pan no frescas vendidas: "))
Descuento_por_barra = Precio_habitual * Descuento_porcentaje
Precio_con_descuento = Precio_habitual * (1 - Descuento_porcentaje)
Coste_final_total = Número_de_barras_no_frescas * Precio_con_descuento

print ("El precio habitual de una barra de pan es de:", Precio_habitual)
print ("El descuento por barra no fresca es de:", Descuento_por_barra)
print ("El coste final total por las barras no frescas vendidas es de:", Coste_final_total)