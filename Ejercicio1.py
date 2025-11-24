import random

# Pedimos un número mínimo de 1000 SIN usar break
n = 0
while n < 1000:
    try:
        n = int(input("¿Cuántos números quieres generar? (mínimo 1000): "))
        if n < 1000:
            print("Debe ser al menos 1000.")
    except ValueError:
        print("Introduce un número válido.")

lista = []
for _ in range(n):
    lista.append(random.random())

total = 0
for x in lista:
    total = total + x
media = total / n

suma_desv = 0
for x in lista:
    suma_desv = suma_desv + (x - media) ** 2
varianza = suma_desv / n
desviacion = varianza ** 0.5

print("--- RESULTADOS ---")
print("Media:", media)
print("Varianza:", varianza)
print("Desviación estándar:", desviacion)
