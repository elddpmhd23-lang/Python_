n = int(input("Por favor, ingresa un número entero positivo: "))
Números_impares = []
for i in range(1, n + 1):
    if i % 2 != 0:
        Números_impares.append(str(i))
Resultado = ", ".join (Números_impares)
print (f"Los números impares desde 1 hasta {n} son: {Resultado}")