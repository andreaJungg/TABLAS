#tablas de multiplicar usando ciclo for
#Solicitar datos al usuario
limite_tablas = int(input("Ingrese la tablas: "))
limite_multiplicacion = int(input("Ingrese la multiplicacion: "))
#variable controladora de tablas
tabla = 1
#ciclo for para generar tablas de multiplicar
for tabla_begin in range(tabla, limite_tablas + 1):

    print("\n----------------------------------")
    print("\nTabla del #", tabla_begin)
    #print(f"\nTabla del: {tabla_begin}")
    print("\n----------------------------------")
    #ciclo interno para generar multiplicaciones internas
    for multiplicacion in range(1, limite_multiplicacion + 1):
        resultado = tabla_begin * multiplicacion
        print(tabla_begin, "*", multiplicacion, "=", resultado)

print("\nTablas generadas correctamente...")

#GENERACIÓN DE TABLAS USANDO CICLO WHILE
#MIENTRAS SE CUMPLE SENTENCIA ENTONCES OCURRE UNA FUNCIÓN
#Solicitar datos al usuario
limite_tablas = int(input("Ingrese la tablas: "))
limite_multiplicacion = int(input("Ingrese la multiplicacion: "))
#variable controladora de tablas
tabla = 1
#CICLO WHILE PARA GENERAR TABLAS
while tabla < limite_tablas + 1:
    print("\n----------------------------------")
    print("\nTabla del #", tabla)
    print("\n----------------------------------")
    #Variable controladora de multiplicaciones
    multiplicacion = 1
    #ciclo para multiplicar
    while multiplicacion <= limite_multiplicacion:
        resultado = tabla * multiplicacion
        print(tabla, "*", multiplicacion, "=", resultado)
        multiplicacion += 1
    tabla += 1

print("\nTablas generadas correctamente...")

#GENERACIÓN DE TABLAS USANDO CICLO DO WHILE
#SOLICITUD DE DATOS AL USUARIO
limite_tablas = int(input("Ingrese la tablas: "))
limite_multiplicacion = int(input("Ingrese la multiplicacion: "))
#variable controladora de tablas
tabla = 1
#GENERACIÓN UTILIZANDO ESTRUCTURA HACER - MIENTRAS
#do{ - estado
# funcion a realizar
#}while(sentencia lógica)
while True:
    print("\n----------------------------------")
    print("\nTabla del #", tabla)
    print("\n----------------------------------")
    multiplicacion = 1
    #ANIDADO EL CICLO DO WHILE PARA MULTIPLICACIONES
    while True:
        resultado = tabla * multiplicacion
        print(tabla, "*", multiplicacion, "=", resultado)
        multiplicacion += 1
    #CIERRE DEL DO WHILE INICIAL
        if multiplicacion > limite_multiplicacion:
            break
    tabla += 1
    #CIERRE CON VALIDACIÓN PARA EL LIMITE DE TABLAS
    if tabla > limite_tablas:
        break
print("\nTablas generadas correctamente...")
