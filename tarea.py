
# FUNCIONES DE VALIDACIÓN
prestamos = []

def validar_codigo(codigo, lista_prestamos):
    # Verificar que tenga 6 caracteres
    if len(codigo) != 6:
        return False, "El código debe tener exactamente 6 caracteres"
    
    # Verificar que comience con 'P'
    if codigo[0] != 'P':
        return False, "El código debe comenzar con la letra 'P'"
    
    # Verificar que no tenga espacios
    if ' ' in codigo:
        return False, "El código no puede contener espacios"
    
    # Verificar que sea único
    for prestamo in lista_prestamos:
        if prestamo['codigo_prestamo'] == codigo:
            return False, "El código ya existe en el sistema"
    
    return True, "Código válido"

def validar_titulo(titulo):
    # Verificar longitud mínima
    if len(titulo) < 5:
        return False, "El título debe tener al menos 5 caracteres"
    
    # Verificar que no sea solo números
    if titulo.isdigit():
        return False, "El título no puede estar formado únicamente por números"
    
    return True, "Título válido"

def validar_categoria(categoria):
    # Convertir a mayúscula para comparar
    categoria = categoria.upper()
    
    # Verificar que sea una categoría válida
    if categoria not in ['A', 'L', 'C']:
        return False, "Categoría inválida. Debe ser: A (Académico), L (Literatura) o C (Ciencia)"
    
    return True, "Categoría válida"

def validar_dias(dias):
    try:
        # Intentar convertir a entero
        dias_num = int(dias)
        
        # Verificar que esté en el rango permitido
        if dias_num < 1 or dias_num > 30:
            return False, "Los días deben estar entre 1 y 30"
        
        return True, "Días válidos"
    except ValueError:
        return False, "Debe ingresar un número entero válido"

def validar_multa(multa):
    try:
        # Intentar convertir a float (número decimal)
        multa_num = float(multa)
        
        # Verificar que sea mayor o igual a 0
        if multa_num < 0:
            return False, "La multa no puede ser negativa"
        
        return True, "Multa válida"
    except ValueError:
        return False, "Debe ingresar un valor numérico válido"
    

# FUNCIONES DE GESTIÓN


def buscar_prestamo(codigo, lista_prestamos):
    # Recorrer la lista de préstamos
    for i, prestamo in enumerate(lista_prestamos):
        # Si encuentra el código, retorna la posición
        if prestamo['codigo_prestamo'] == codigo:
            return True, i
    
    # Si no lo encuentra, retorna False
    return False, "Préstamo no encontrado"

def registrar_prestamo(lista_prestamos):

    print("\n=== REGISTRAR NUEVO PRÉSTAMO ===")
    
    # Solicitar y validar el código del préstamo
    while True:
        codigo = input("Ingrese el código del préstamo (ejemplo: P00123): ")
        valido, mensaje = validar_codigo(codigo, lista_prestamos)
        if valido:
            break
        print(f"Error: {mensaje}")
    
    # Solicitar y validar el título del libro
    while True:
        titulo = input("Ingrese el título del libro: ")
        valido, mensaje = validar_titulo(titulo)
        if valido:
            break
        print(f"Error: {mensaje}")
    
    # Solicitar y validar la categoría
    while True:
        categoria = input("Ingrese la categoría (A=Académico, L=Literatura, C=Ciencia): ")
        categoria = categoria.upper()  
        valido, mensaje = validar_categoria(categoria)
        if valido:
            break
        print(f"Error: {mensaje}")
    
    # Solicitar y validar los días de préstamo
    while True:
        dias = input("Ingrese los días de préstamo (1-30): ")
        valido, mensaje = validar_dias(dias)
        if valido:
            dias = int(dias)  
            break
        print(f"Error: {mensaje}")
    
    # Solicitar y validar la multa pendiente
    while True:
        multa = input("Ingrese la multa pendiente (0 o más): ")
        valido, mensaje = validar_multa(multa)
        if valido:
            multa = float(multa)  
            break
        print(f"Error: {mensaje}")
    
    # Crear el diccionario con todos los datos
    nuevo_prestamo = {
        'codigo_prestamo': codigo,
        'titulo_libro': titulo,
        'categoria': categoria,
        'dias_prestamo': dias,
        'multa_pendiente': multa,
        'seguimiento': False  
    }
    
    # Agregar el nuevo préstamo a la lista
    lista_prestamos.append(nuevo_prestamo)
    print(f"✓ Préstamo registrado exitosamente con código: {codigo}")

def eliminar_prestamo(lista_prestamos):

    print("\n--- ELIMINAR PRÉSTAMO ---")
    
    # Solicitar el código a eliminar
    codigo = input("Ingrese el código del préstamo a eliminar: ")
    
    # Buscar el préstamo usando la función de búsqueda
    encontrado, posicion = buscar_prestamo(codigo, lista_prestamos)
    
    if encontrado:
        # Eliminar el préstamo de la lista usando el índice
        prestamo_eliminado = lista_prestamos.pop(posicion)
        print(f"✓ Préstamo con código {codigo} eliminado exitosamente")
        print(f"  Título: {prestamo_eliminado['titulo_libro']}")
    else:
        print(f"✗ No se encontró ningún préstamo con el código: {codigo}")


# FUNCIONES DE MOSTRAR Y ACTUALIZAR

def actualizar_seguimiento(lista_prestamos):

    print("\n--- ACTUALIZANDO SEGUIMIENTO ---")
    
    # Contador para saber cuántos préstamos se actualizaron
    contador = 0
    
    # Recorrer todos los préstamos
    for prestamo in lista_prestamos:
        # Verificar si la multa es mayor o igual a 5000
        if prestamo['multa_pendiente'] >= 5000:
            prestamo['seguimiento'] = True
            contador += 1
        else:
            prestamo['seguimiento'] = False
    
    print(f"✓ Seguimiento actualizado correctamente")
    print(f"  {contador} préstamos requieren seguimiento especial")
    print(f"  {len(lista_prestamos) - contador} préstamos sin seguimiento")

def mostrar_prestamos(lista_prestamos):

    print("\n--- LISTA DE PRÉSTAMOS ---")
    
    # Verificar si la lista está vacía
    if len(lista_prestamos) == 0:
        print("No existen préstamos registrados en el sistema")
        return
    
    # Mostrar cada préstamo con sus datos
    for i, prestamo in enumerate(lista_prestamos):
        print(f"\n--- Préstamo #{i+1} ---")
        print(f"Código: {prestamo['codigo_prestamo']}")
        print(f"Título: {prestamo['titulo_libro']}")
        
        # Mostrar el nombre completo de la categoría
        categoria_nombre = {
            'A': 'Académico',
            'L': 'Literatura',
            'C': 'Ciencia'
        }
        print(f"Categoría: {categoria_nombre.get(prestamo['categoria'], prestamo['categoria'])}")
        
        print(f"Días de préstamo: {prestamo['dias_prestamo']}")
        print(f"Multa pendiente: ${prestamo['multa_pendiente']:,.0f}")
        
        # Mostrar el estado de seguimiento de forma clara
        if prestamo['seguimiento']:
            print("Seguimiento: REQUIERE ATENCIÓN ESPECIAL")
        else:
            print("Seguimiento: No requiere atención especial")
    
    print(f"\nTotal de préstamos: {len(lista_prestamos)}")


# MENÚ PRINCIPAL


def mostrar_menu():

    print("MENÚ PRINCIPAL")

    print("1. Registrar préstamo")
    print("2. Buscar préstamo")
    print("3. Eliminar préstamo")
    print("4. Actualizar seguimiento")
    print("5. Mostrar préstamos")
    print("6. Salir")


def ejecutar_menu():

    print("  BIENVENIDO AL SISTEMA DE PRÉSTAMOS")
    
    # Ciclo principal del programa
    while True:
        mostrar_menu()
        
        # Solicitar la opción al usuario
        opcion = input("Seleccione una opción (1-6): ")
        
        # Procesar la opción seleccionada
        if opcion == '1':
            # Registrar préstamo
            registrar_prestamo(prestamos)
            
        elif opcion == '2':
            # Buscar préstamo
            print("\n--- BUSCAR PRÉSTAMO ---")
            codigo = input("Ingrese el código del préstamo a buscar: ")
            encontrado, resultado = buscar_prestamo(codigo, prestamos)
            
            if encontrado:
                # Mostrar los datos del préstamo encontrado
                prestamo = prestamos[resultado]
                print(f"✓ Préstamo encontrado en la posición #{resultado + 1}")
                print(f"  Título: {prestamo['titulo_libro']}")
                print(f"  Categoría: {prestamo['categoria']}")
                print(f"  Días: {prestamo['dias_prestamo']}")
                print(f"  Multa: ${prestamo['multa_pendiente']:,.0f}")
            else:
                print(f"✗ {resultado}")
            
        elif opcion == '3':
            # Eliminar préstamo
            eliminar_prestamo(prestamos)
            
        elif opcion == '4':
            # Actualizar seguimiento
            actualizar_seguimiento(prestamos)
            
        elif opcion == '5':
            # Mostrar préstamos
            mostrar_prestamos(prestamos)
            
        elif opcion == '6':
            print("  ¡GRACIAS POR USAR EL SISTEMA!")
            print("  Hasta luego...")
            break
            
        else:
            # Opción inválida
            print("✗ Opción inválida. Por favor, seleccione una opción del 1 al 6")


# Prueba de ejecuccion de menu.(PREGUNTAR SI SE PODRA USAR EN LA PRUEBA)
if __name__ == "__main__":
    ejecutar_menu()