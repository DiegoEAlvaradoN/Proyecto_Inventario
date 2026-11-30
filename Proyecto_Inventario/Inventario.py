import os
os.makedirs("datos", exist_ok = True) # Crea la carpeta "datos" si no existe y si existe, está "ok"

print()
print("Proyecto Inventario")

inventario = [ # Matriz del inventario: cada fila es un producto
    ["computadora", 15000, 10, 3, 0, 0], # 0 = nombre, 1 = precio, 2 = cantidad disponible, 3 = minimo, 4 = vendidos, 5 = ingreso acumulado
    ["telefono", 8000, 10, 3, 0, 0],
    ["raton", 800, 10, 3, 0, 0],
    ["teclado", 1200, 10, 3, 0, 0],
    ["monitor", 3000, 10, 3, 0, 0],
    ["audifonos", 950, 10, 3, 0, 0]
]

# Matriz del historial de compras, empieza vacia y cada compra agrega una fila
historial = [] # Columnas: 0 = producto, 1 = unidades, 2 = costo

def guardar_inventario(): # Funcion para guardar el inventario en el archivo "inventario.txt"
    guardar = open("datos/inventario.txt", "w")
    for i in range(6):
        linea = inventario[i][0] + "," + str(inventario[i][1]) + "," + str(inventario[i][2]) + "," + str(inventario[i][3]) + "," + str(inventario[i][4]) + "," + str(inventario[i][5])
        guardar.write(linea + "\n")
    guardar.close()

def guardar_historial(): # Funcion para guardar el historial de compras en el archivo "historial.txt"
    guardar = open("datos/historial.txt", "w")
    for i in range(len(historial)): # Cada compra del historial se guarda en una linea
        linea = historial[i][0] + "," + str(historial[i][1]) + "," + str(historial[i][2])
        guardar.write(linea + "\n")
    guardar.close()

def cargar_inventario(): # Funcion para cargar el inventario desde inventario.txt al iniciar el programa
    if not os.path.exists("datos/inventario.txt"): # Si no existe el archivo al ejecutar el programa
        guardar_inventario() # Lo crea con los valores iniciales de la matriz
    guardar = open("datos/inventario.txt", "r")
    i = 0
    for linea in guardar: # Cada linea del archivo es una fila de la matriz
        datos = linea.strip().split(",") # split para separar la linea de la lista usando la coma

        # Pasa los datos de texto a numero y los guarda en la matriz
        inventario[i][1] = int(datos[1])
        inventario[i][2] = int(datos[2])
        inventario[i][3] = int(datos[3])
        inventario[i][4] = int(datos[4])
        inventario[i][5] = float(datos[5])
        i = i + 1
    guardar.close()
cargar_inventario() # Carga los datos guardados antes de iniciar el menu

def cargar_historial(): # Funcion para cargar el historial desde historial.txt al iniciar el programa
    guardar = open("datos/historial.txt", "a") # Modo "a" crea el archivo si todavia no existe (primera vez) y no borra lo que ya tiene
    guardar.close()
    guardar = open("datos/historial.txt", "r")
    for linea in guardar: # Cada linea del archivo es una compra
        datos = linea.strip().split(",") # split para separar la linea de la lista usando la coma
        historial.append([datos[0], int(datos[1]), float(datos[2])]) # Agrega la fila al historial
    guardar.close()
cargar_historial() # Carga el historial guardado antes de iniciar el menu

def comproducto(numero): # Funcion para comprar un producto,mostrar el precio, revisar el stock, aplicar descuentos y calcular los ingresos
    continuar = "SI"
    while continuar == "SI": # Si se quiere seguir comprando el ciclo se repite
        print() 
        print("Producto: ", inventario[numero][0].capitalize()) # Datos del producto seleccionado de la matriz (capitalize deja la primera letra en mayuscula)
        print("Precio: ", inventario[numero][1])
        print("Cantidad disponible: ", inventario[numero][2])
        if inventario[numero][2] == 0: # Revisa si ya no quedan productos
            print()
            print("------ Ya no hay ------")
            print()
            agregarmas = input("Quieres reabastecer este producto? (si o no): ").strip().upper() # Pregunta para agregar mas productos
            if agregarmas == "SI":
                nuevas = int(input("------ Cuantas unidades quieres agregar?: ")) # Pide la cantidad que se quiere agregar
                if nuevas > 0:# Suma lo nuevo al inventario
                    inventario[numero][2] = inventario[numero][2] + nuevas
                    print()
                    print("------ Stock actualizado ------")
                    print()
                    guardar_inventario() # Guarda el cambio en el archivo
                else:
                    print()
                    print("------ Cantidad no valida ------")
                    return
            else:
                return                
        total = inventario[numero][1] * inventario[numero][2] # Calcula el valor total del inventario disponible
        print("Total inventario: ", total)
        print()
        venta = int(input("------ Cuantos compras?: ")) # Pregunta cuantas unidades se quieren comprar
        if venta > inventario[numero][2]: # Revisa si se quieren comprar mas unidades de las disponibles
            print()
            print("------ No hay suficientes unidades ------")
        elif venta <= 0: # Revisa si la cantidad es menor o igual a cero
            print()
            print("------ Eso no es una cantidad valida ------")
        else: # Si la cantidad es valida se realiza la compra            
            costoff = inventario[numero][1] * venta # Calcula el precio de las cosas compradas            
            if venta >= 5: # Si compra 5 o mas unidades se aplica un descuento del 10%
                descuento = (costoff / 100) * 10
                costoff = costoff - descuento
                print()
                print("------ Tienes descuento por comprar 5+ ------")
                print("------ Descuento aplicado: ", descuento, " ------")
                print()
            inventario[numero][2] = inventario[numero][2] - venta # Elimina del inventario la cantidad comprada
            inventario[numero][4] = inventario[numero][4] + venta # Suma las unidades vendidas
            inventario[numero][5] = inventario[numero][5] + costoff # Suma el dinero obtenido por la venta
            historial.append([inventario[numero][0], venta, costoff]) # Agrega una fila nueva al historial con esta compra
            guardar_inventario() # Guarda la compra en el archivo para no perder los cambios
            guardar_historial() # Guarda el historial en el archivo para no perder las compras
            print("------ Unidades restantes: ", inventario[numero][2]) # Muestra las unidades que quedan
            print("------ Subtotal de esta compra: ", costoff) # Muestra el precio de la compra
            if inventario[numero][2] == 0: # Si ya no quedan unidades se termina la funcion
                print()
                print("------ Ya no hay ------")
                return
            if inventario[numero][2] <= inventario[numero][3]: # Revisa si quedan pocas unidades
                print()
                print("------ Quedan pocos ------")
            print()
            continuar = input("Quieres seguir comprando? (si o no): ").strip().upper() # Pregunta si el cliente quiere seguir comprando
            if continuar == "NO":
                return
            elif continuar != "SI":
                print()
                print("------ Eso es un no ------")
                return

def mostrar_inventario(): # Funcion para mostrar todos los productos del inventario
    print()
    print("========== INVENTARIO ==========")
    for i in range(6): # Recorre las filas de la matriz para mostrar cada producto
        print()
        print("Producto: ", inventario[i][0].capitalize())
        print("Precio: ", inventario[i][1])
        print("Cantidad disponible: ", inventario[i][2])
        total = inventario[i][1] * inventario[i][2] # Calcula el valor de cada producto en el inventario
        print("Valor del inventario: ", total)
        if inventario[i][2] == 0: # Revisa si quedan pocos productos
            print("------ Agotado ------")
        elif inventario[i][2] <= inventario[i][3]:
            print("------ Quedan pocos ------")

def buscar_producto(): # Funcion para buscar un producto por su nombre
    print()
    print("========== BUSCAR PRODUCTO ==========")
    print()
    texto = input("Que producto buscas?: ").strip().lower() # Pide el nombre 
    if texto == "": # Si no se escribe nada no se busca
        print()
        print("------ Nada entonces ------")
        return
    encontrado = False # Guarda si se encontro algun producto
    for i in range(6): # Recorre las filas de la matriz y busca el texto dentro del nombre
        if inventario[i][0].find(texto) != -1: # regresa -1 cuando el texto no esta dentro del nombre
            encontrado = True
            print()
            print("Producto: ", inventario[i][0].capitalize())
            print("Precio: ", inventario[i][1])
            print("Cantidad disponible: ", inventario[i][2])
    if encontrado == False: # Si ningun producto coincide
        print()
        print("------ No hay ese producto ------")

def reporte(): # Funcion para mostrar las ventas e ingresos
    print()
    print("========== REPORTE ==========")
    for i in range(6): # Recorre las filas de la matriz para mostrar las ventas de cada producto
        print()
        print("Producto: ", inventario[i][0].capitalize())
        print("Unidades vendidas: ", inventario[i][4])
        print("Ingreso: ", inventario[i][5])
    ingreso_total = 0 # Calcula los ingresos totales de la tienda
    for i in range(6):
        ingreso_total = ingreso_total + inventario[i][5]
    print()
    print("Ingreso total de la tienda: ", ingreso_total)

def mostrar_historial(): # Funcion para mostrar el historial de compras (recorre la matriz con dos ciclos)
    print()
    print("========== HISTORIAL ==========")
    if len(historial) == 0: # Si no hay compras todavia
        print()
        print("------ Todavia no hay compras ------")
        return
    for i in range(len(historial)): # Ciclo de afuera: recorre cada fila (cada compra)
        print()
        print("Compra numero: ", i + 1)
        for j in range(3): # Ciclo de adentro: recorre cada columna de esa compra
            if j == 0:
                print("Producto: ", historial[i][j].capitalize())
            elif j == 1:
                print("Unidades: ", historial[i][j])
            else:
                print("Subtotal: ", historial[i][j])
    suma = 0 # Suma la columna de subtotales
    for i in range(len(historial)):
        suma = suma + historial[i][2]
    print()
    print("Total de todas las compras: ", suma)

def menu(): # Funcion que muestra el menu principal y permite elegir un producto
    opcion = "" # Guarda la opcion que eligieron
    while opcion != "11": # El menu se repite hasta que el usuario decida salir
        print()
        print("========== MENU ==========")
        print("1. Comprar computadora")
        print("2. Comprar telefono")
        print("3. Comprar raton")
        print("4. Comprar teclado")
        print("5. Comprar monitor")
        print("6. Comprar audifonos")
        print("7. Ver reporte")
        print("8. Ver inventario")
        print("9. Ver historial de compras")
        print("10. Buscar producto")
        print("11. Salir")
        print()
        opcion = input("Que quieres hacer?: ").strip() # Pide una opcion

        # Compra de cada producto usando su fila en la matriz
        if opcion == "1":
            comproducto(0)
        elif opcion == "2":
            comproducto(1)
        elif opcion == "3":
            comproducto(2)
        elif opcion == "4":
            comproducto(3)
        elif opcion == "5":
            comproducto(4)
        elif opcion == "6":
            comproducto(5)
        elif opcion == "7": # Muestra el reporte
            reporte()
        elif opcion == "8": # Muestra el inventario
            mostrar_inventario()
        elif opcion == "9": # Muestra el historial
            mostrar_historial()
        elif opcion == "10": # Busca un producto por su nombre
            buscar_producto()
        elif opcion == "11": # Opcion para salir
            print()
            print("------ Hasta luego ------")
        else: # Por si se escribe una opcion que no existe
            print()
            print("------ Esa opcion no existe ------")
            
menu() # Llama a la funcion del menu
print() 
print("========== COMPRA FINAL ==========")
for i in range(6): # Muestra la cantidad total vendida de cada producto
    print(inventario[i][0].capitalize(), ": ", inventario[i][4])
print()
print("========== INGRESOS ==========")
for i in range(6): # Muestra los ingresos obtenidos por cada producto
    print(inventario[i][0].capitalize(), ": ", inventario[i][5])
ingreso_total = 0
for i in range(6): # Calcula el ingreso total de todos los productos
    ingreso_total = ingreso_total + inventario[i][5]
print("Ingreso total: ", ingreso_total) # Muestra el ingreso total
