def menu_mostrar():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar vehículo")
    print("2. Buscar vehículo")
    print("3. Eliminar vehículo")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar vehículos")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if opcion < 1 or opcion > 6:
                print("Opción inválida, intente de nuevo.")
        except ValueError:
            print("Opción inválida, por favor ingrese sólo números enteros.")
        
    return opcion

def validar_modelo(valor):
    return valor.strip() != ""
    
def validar_anio(valor):
    return valor > 1900

def validar_precio(valor):
    return valor > 0

def agregar_vehiculo(coleccion):
    modelo = input("Ingrese el modelo del vehículo: ")

    try:    
        anio = int(input("Ingrese el año de fabricación del vehículo: "))   
    except ValueError:
        print("Error: Por favor ingrese sólo números.")
    else:
        if not validar_anio(anio):
            print("El año debe ser un número entero mayor a 1900. Intente nuevamente.")
    
    try: 
        precio = float(input("Ingrese el precio de venta del vehículo en pesos: "))
    except ValueError:
        print("Error: Por favor ingrese sólo números.")
    else:
        if not validar_precio(precio):
            print("El precio debe ser un número decimal mayor a cero. Intente nuevamente.")
    
    disponible = False

    if validar_modelo(modelo) and validar_anio(anio) and validar_precio(precio):
        vehiculo = {
            "modelo":modelo,
            "anio":anio,
            "precio":precio,
            "disponible":disponible
        }
        coleccion.append(vehiculo)

def buscar_vehiculo(coleccion, modelo):
    posicion = -1
    for vehiculo in coleccion:
        if vehiculo["modelo"] == modelo:
            posicion = vehiculo
    return posicion
    
def eliminar_vehiculo(coleccion):
    modelo = input("Ingrese el modelo del vehículo: ")
    posicion = buscar_vehiculo(coleccion)
    if posicion != -1:
        coleccion.pop(posicion)
    else:
        print(f"El vehículo '{modelo}' no se encuentra registrado.")

def actualizar_disponibilidad(coleccion):
    for vehiculo in coleccion:
        if vehiculo["anio"] >= 2020:
            vehiculo["disponible"] = True
        else:
            vehiculo["disponible"] = False
    print("Disponibilidad actualizada correctamente.")

def mostrar_vehiculos(coleccion):
    print("\n=== LISTA DE VEHICULOS ===")
    print()
    for vehiculo in coleccion:
        print(f"Modelo: {vehiculo["modelo"]}")
        print(f"Año: {vehiculo["anio"]}")
        print(f"Precio: {vehiculo["precio"]}")
        if vehiculo["disponible"] == True:
            print(f"Estado: DISPONIBLE")
        else:
            print(f"Estado: NO DISPONIBLE")
        print("*********************************************")


coleccion_vehiculos = []

salir = False
while not salir:
    menu_mostrar()

    opcion = leer_opcion()

    if opcion == 1:
        agregar_vehiculo(coleccion_vehiculos)
        print("Vehículo agregado correctamente.")
    elif opcion == 2:
        posicion = buscar_vehiculo(coleccion_vehiculos)
        if posicion != -1:
            print(coleccion_vehiculos[posicion])
        else:
            print("Vehículo no encontrado en nuestros registros.")
    elif opcion == 3:
        eliminar_vehiculo(coleccion_vehiculos)
    elif opcion == 4:
        actualizar_disponibilidad(coleccion_vehiculos)
    elif opcion == 5:
        mostrar_vehiculos(coleccion_vehiculos)
    elif opcion == 6:
        salir = True

print("Gracias por usar el sistema. Vuelva pronto.")