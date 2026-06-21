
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