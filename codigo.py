# Programa para calcular promedio de notas
print("--- Sistema de Calificaciones ---")

# Datos del usuario
nota1 = float(input("Ingresa la primera nota: "))
nota2 = float(input("Ingresa la segunda nota: "))
nota3 = float(input("Ingresa la tercera nota: "))

#Calculo
promedio = (nota1 + nota2 + nota3) / 3

# Resultado con 2 decimales
print(f"\nTu promedio final es: {promedio:.2f}")

# Estructura lógica para decidir el estado del alumno
if promedio >= 7.0:
    print("Estado: APROBADO ")
elif promedio >= 4.0:
    print("Estado: SUPLETORIO")
else:
    print("Estado: REPROBADO ")
