#Ayudantía
def mostrar_menu():
    print("----------MENÚ PRINCIPAL----------")
    print("1.- Unidades por categoría.")
    print("2.- Busqueda por rango de precio.")
    print("3.- Agregar producto.")
    print("4.- Actualizar precio.")
    print("5.- Eliminar producto.")
    print("6.- Salir.")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion >= 1 or opcion <= 6:
                return opcion
            
            print("Opción invalida, ingrese un número entre 1 y 6.")
        except ValueError:
            print("Opción invalida, ingrese un número entre 1 y 6.")
            
def validar_textos(texto):
    return texto.strip() != ""

def validar_decimal_positivo(valor):
    try:
        valor_decimal = float(valor)
        return valor_decimal > 0
    except ValueError:
        return False

def validar_entero_positivo(valor):
    try:
        valor_entero = int(valor)
        return valor_entero > 0
    except ValueError:
        return False
    
def validar_entero_negativo(valor):
    try:
        valor_entero = int(valor)
        return valor_entero >= 0
    except ValueError:
        return False

def validar_si_no(valor):
    valor = valor.strip().lower()
    return valor == "si" or valor == "no"

def convertir_si_no_a_booleano(valor):
    valor = valor.strip().lower()
    if valor == "si":
        return True
    elif valor == "no":
        return False
    else:
        raise ValueError("El valor debe ser 'si' o 'no'.")
    
def buscar_codigo(productos, codigo):
    codigo = codigo.strip().upper()
    for clave in productos:
        if clave.upper() == codigo:
            return True
    return False

def validar_codigo_nuevo(productos, codigo):
    codigo = codigo.strip().upper()
    if buscar_codigo(productos, codigo):
        return False
    return True

def unidades_por_categoria(productos, bodega, categoria):
    total = 0
    categoria = categoria.strip().lower()
    for codigo in productos:
        categoria_producto = productos[codigo][1].strip().lower()
        if categoria_producto == categoria:
            total += bodega[codigo][1]
    print(f"Total de unidades en la categoría '{categoria}': {total}")
    
def busqueda_por_rango_precio(productos, bodega, precio_min, precio_max):
    encontrados = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if precio >= precio_min and precio <= precio_max:
            nombre = productos[codigo][0]
            encontrados.upper((f"Código: {codigo}, Nombre: {nombre}, Precio: {precio}, Unidades: {unidades}"))
    encontrados.sort()
    
    if len(encontrados) == 0:
        print("No se encontraron productos en el rango de precio especificado.")
    else:
        print("Productos encontrados:")
        for producto in encontrados:
            print(producto)
           
def pedir_rango_precios():
    while True:
        try:
            p_min = float(input("Ingrese el precio mínimo: "))
            p_max = float(input("Ingrese el precio máximo: "))
            if p_min < 0 or p_max < 0:
                print("Los precios deben ser positivos.")
            elif p_min > p_max:
                print("El precio mínimo no puede ser mayor al precio máximo.")
            else:
                return p_min, p_max
        except ValueError:
            print("Por favor, ingrese valores númericos válidos para los precios.")
            
def agregar_producto(producto, bodega):
    codigo = input("ingrese el código del producto: ").strip().upper()
    nombre = input("Ingrese el nombre del producto: ").strip()
    categoria = input("Ingrese la categoría del producto: ").strip()
    marca = input("Ingrese la marca del producto: ").strip()
    precio_input = input("Ingrese el precio del producto: ").strip()
    peso_input = input("Ingrese el peso del producto: ").strip()
    unidades_input = input("Ingrese la cantidad de unidades en bodega: ").strip()
    importado_input = input("¿El producto es importado? (si/no): ").strip().lower()
    
    while not validar_codigo_nuevo(producto, codigo):
        print("El código ya existe. Ingrese un código único.")
        codigo = input("Ingrese el código del producto: ").strip().upper()
        
    while not validar_textos(nombre):
        print("El nombre no puede estar vacío.")
        nombre = input("Ingrese el nombre del producto: ").strip()
        
    while not validar_textos(categoria):
        print("La categoría no puede estar vacío.")
        categoria = input("Ingrese la categoria del producto: ").strip()
    
    while not validar_textos(marca):
        print("La marca no puede estar vacío.")
        marca = input("Ingrese la marca del producto: ").strip()  
    
    while not validar_decimal_positivo(precio_input):
        print("El precio debe ser un número decimal positivo.")
        precio_input = input("Ingrese el precio del producto: ").strip()
    
    while not validar_decimal_positivo(peso_input):
        print("El peso debe ser un número decimal positivo.")
        peso_input = input("Ingrese el peso del producto: ").strip()
    
    while not validar_entero_positivo(unidades_input):
        print("La cantidad de unidades debe ser un número entero positivo.")
        unidades_input = input("Ingrese la cantidad de unidades en bodega: ").strip()
    
    while not validar_si_no(importado_input):
        print("Por favor, ingrese 'si' o 'no' para indicar si el producto es importado.")
        importado_input = input("¿El producto es importado? (si/no): ").strip().lower()
    
    peso = float(peso_input)
    precio = int(precio_input)
    unidades = int(unidades_input)
    es_importado = convertir_si_no_a_booleano(importado_input)
    
    codigo = codigo.strip().upper()
    
    if buscar_codigo(producto, codigo):
        print(f"El código {codigo} ya existe. No se puede agregar el producto.")
        return
    
    producto[codigo] = [nombre, categoria, marca, peso, es_importado]
    bodega[codigo] = [precio, unidades]
    print(f"Producto {nombre} agregado exitosamente con código {codigo}.")
    
def actualizar_precio(productos, bodega):
    codigo = input("Ingrese el código a actualizar: ").strip().upper()
    if not buscar_codigo(productos, codigo):
        print(f"El código {codigo} no existe. No se puede actualizar el precio.")
        return
    
    precio_input = input("Ingrese el nuevo precio del producto: ").strip()
    while not validar_entero_positivo(precio_input):
        print("El precio debe ser un número positivo.")
        precio_input = input("Ingrese el nuevo precio del producto: ").strip()
        
    precio = int(precio_input)
    bodega[codigo][0] = precio
    print(f"Precio del producto con código {codigo} actualizado a {precio}")
    
def eliminar_producto(productos, bodega):
    codigo = input("Ingrese el código del producto a eliminar: ").strip().upper()
    if not buscar_codigo(productos, codigo):
        print(f"El código {codigo} no existe. No se puede eliminar el producto.")
        return
    
    del productos[codigo]
    del bodega[codigo]
    print(f"Producto con código {codigo} eliminado exitosamente.")

def main():
    productos = {
    "P001": ["Alimento Mini", "comida", "PetPlus", 5.0, True],
    "P002": ["Arena Gato", "higiene", "CatClean", 8.0, False],
    "P003": ["Snack Dental", "Snack", "BiteJoy", 1.0, True],
    "P004": ["Correa Nylon", "accesorio", "WalkPro", 0.3, True],
    }

    bodega = {
        "P001": [15990, 10],
        "P002": [9990, 0],
        "P003": [5490, 20],
        "P004": [11990, 5],
    }
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            categoria = input("Ingrese la categoria a consulta: ")
            unidades_por_categoria(productos, bodega, categoria)
        elif opcion == 2:
            precio_min, precio_max = pedir_rango_precios()
            busqueda_por_rango_precio(productos, bodega, precio_min, precio_max)
        elif opcion == 3:
            agregar_producto(productos, bodega)
        elif opcion == 4:
            actualizar_precio(productos, bodega)
        elif opcion == 5:
            eliminar_producto(productos, bodega)
        elif opcion == 6:
            print("Saliendo del programa...")
            break
        
main()