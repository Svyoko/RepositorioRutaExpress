#Recorridos RutaExpress!
recorridos = {
    "R001": ["Santiago", "Valparaiso", 120, "normal", "día", True],
    "R002": ["Santiago", "Concepción", 500, "cama", "noche", True],
    "R003": ["La Serena", "Coquimbo", 15, "normal", "día", False],
    "R004": ["Temuco", "Valdivia", 165, "semi-cama", "día", True],
    "R005": ["Iquique", "Arica", 310, "cama", "noche", False],
    "R006": ["Santiago", "Rancagua", 90, "normal", "día", True]
}

venta = {
    "R001": [7990, 20],
    "R002": [25990, 0],
    "R003": [1990, 35],
    "R004": [12990, 8],
    "R005": [18990, 3],
    "R006": [4990, 12]
}


def asientos_origen(origen):
    total_asientos = 0
    origen_lower = origen.lower()
    
    for codigo, datos in recorridos.items():
        if datos[0].lower() == origen_lower:
            if codigo in venta:
                total_asientos += venta[codigo][1]
                
    print(f"El total de asientos disponibles es: {total_asientos}")


def busqueda_precio(p_min, p_max):
    resultados = []
    
    for codigo, datos_venta in venta.items():
        precio = datos_venta[0]
        asientos = datos_venta[1]
        
        if p_min <= precio <= p_max and asientos > 0:
            if codigo in recorridos:
                origen = recorridos[codigo][0]
                destino = recorridos[codigo][1]
                resultados.append(f"{origen}-{destino}--{codigo}")
                
    if resultados:
        resultados.sort()
        print(f"Los recorridos encontrados son: {resultados}")
    else:
        print("No hay recorridos en ese rango de precios.")



def buscar_codigo(codigo):
    for k in recorridos.keys():
        if k.lower() == codigo.lower():
            return True
    return False

def obtener_codigo_real(codigo):
    for k in recorridos.keys():
        if k.lower() == codigo.lower():
            return k
    return codigo

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        codigo_real = obtener_codigo_real(codigo)
        venta[codigo_real][0] = nuevo_precio
        return True
    return False


def validar_codigo(codigo):
    if not codigo or codigo.strip() == "":
        return False
    if buscar_codigo(codigo):
        return False
    return True

def validar_origen(origen):
    return bool(origen and origen.strip())

def validar_destino(destino):
    return bool(destino and destino.strip())

def validar_distancia(distancia):
    try:
        val = int(distancia)
        return val > 0
    except ValueError:
        return False

def validar_tipo_bus(tipo_bus):
    return tipo_bus in ["normal", "semi-cama", "cama"]

def validar_servicio(servicio):
    return bool(servicio and servicio.strip())

def validar_wifi(wifi):
    return wifi.lower() in ["s", "n"]

def validar_precio(precio):
    try:
        val = int(precio)
        return val >= 0
    except ValueError:
        return False

def validar_asientos(asientos):
    try:
        val = int(asientos)
        return val >= 0
    except ValueError:
        return False

def agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, tiene_wifi, precio, asientos):
    if buscar_codigo(codigo):
        return False
    
    cod_real = codigo.upper()
    wifi_bool = True if tiene_wifi.lower() == "si" else False
    
    recorridos[cod_real] = [origen, destino, int(distancia), tipo_bus, servicio, wifi_bool]
    venta[cod_real] = [int(precio), int(asientos)]
    return True


def eliminar_recorrido(codigo):
    if buscar_codigo(codigo):
        codigo_real = obtener_codigo_real(codigo)
        del recorridos[codigo_real]
        del venta[codigo_real]
        return True
    return False


def programa():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Asientos por ciudad de origen")
        print("2. Búsqueda de recorridos por rango de precio")
        print("3. Actualizar precio de recorrido")
        print("4. Agregar recorrido")
        print("5. Eliminar recorrido")
        print("6. Salir")
        print("=====================================")
        
        opcion = input("Ingrese opción: ").strip()
        
        if opcion == "1":
            origen = input("Ingrese ciudad de origen a consultar: ").strip()
            asientos_origen(origen)
            
        elif opcion == "2":

            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        busqueda_precio(p_min, p_max)
                        break
                    else:
                        print("Debe ingresar valores enteros válidos (el precio mínimo debe ser menor o igual al máximo).")
                except ValueError:
                    print("Debe ingresar valores enteros")
                    
        elif opcion == "3":
            while True:
                codigo = input("Ingrese código del recorrido: ").strip()
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio < 0:
                        print("El precio debe ser un entero positivo.")
                        continue

                    if actualizar_precio(codigo, nuevo_precio):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                        
                except ValueError:
                    print("Debe ingresar un precio entero válido.")
                
                respuesta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if respuesta != 's':
                    break
                    
        elif opcion == "4":
            codigo = input("Ingrese código del recorrido: ").strip()
            origen = input("Ingrese origen: ").strip()
            destino = input("Ingrese destino: ").strip()
            distancia = input("Ingrese distancia (km): ").strip()
            tipo_bus = input("Ingrese tipo de bus (normal/semi-cama/cama): ").strip()
            servicio = input("Ingrese servicio (dia/noche): ").strip()
            tiene_wifi = input("¿Tiene WiFi? (s/n): ").strip()
            precio = input("Ingrese precio: ").strip()
            asientos = input("Ingrese asientos: ").strip()
            
            if not validar_codigo(codigo):
                print("Error en validación: El código está vacio o ya existe.")
            elif not validar_origen(origen):
                print("Error en validación: Origen no válido.")
            elif not validar_destino(destino):
                print("Error en validación: Destino no válido.")
            elif not validar_distancia(distancia):
                print("Error en validación: Distancia debe ser un entero mayor que cero.")
            elif not validar_tipo_bus(tipo_bus):
                print("Error en validación: Tipo de bus debe ser 'normal', 'semi-cama' o 'cama'.")
            elif not validar_servicio(servicio):
                print("Error en validación: Servicio no válido.")
            elif not validar_wifi(tiene_wifi):
                print("Error en validación: WiFi debe ser 's' o 'n'.")
            elif not validar_precio(precio):
                print("Error en validación: Precio no válido.")
            elif not validar_asientos(asientos):
                print("Error en validación: Asientos no válidos.")
            else:

                if agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, tiene_wifi, precio, asientos):
                    print("Recorrido agregado")
                else:
                    print("El código ya existe")
                    
        elif opcion == "5":
            codigo = input("Ingrese el código del recorrido que desea eliminar: ").strip()
            if eliminar_recorrido(codigo):
                print("Recorrido eliminado")
            else:
                print("El código no existe")
                
        elif opcion == "6":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

programa()
