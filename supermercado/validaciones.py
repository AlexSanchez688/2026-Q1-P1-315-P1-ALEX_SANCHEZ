def validar_tipo_input(input):
    bandera_int = False
    contador_puntos = 0
    contador_simbolo_menos = 0

    for caracter in input:
        codigo_ascii_caracter =  ord(caracter)
        
        if codigo_ascii_caracter >= 48 and codigo_ascii_caracter <= 57:
            bandera_int = True
        elif codigo_ascii_caracter == 46:
            contador_puntos += 1
        elif codigo_ascii_caracter == 45:
            contador_simbolo_menos += 1
        else:
            return str

    if contador_simbolo_menos >= 2:
            return str

    if bandera_int == True:
        if contador_puntos == 0 and contador_simbolo_menos < 2:
            return int
        elif contador_puntos == 1 and contador_simbolo_menos < 2:
            return float
        else:
            return str

def validar_opcion(opcion:str) -> int:
    
    tipo = validar_tipo_input(opcion)
    
    while tipo != int or int(opcion) < 1 or int(opcion) > 7:
        opcion = input("Ingrese una opcion valida")
        tipo = validar_tipo_input(opcion)
        
    return int(opcion)


def validar_stocks(stock:str):
    
    tipo = validar_tipo_input(stock)
    while tipo != int or int(stock) < 0:
        
        stock = input("Ingrese el stock del producto nuevamente: ")
        tipo = validar_tipo_input(stock)
    stock = int(stock)
    
    return stock


def validar_codigo(codigo:str):
    
    tipo = validar_tipo_input(codigo)
    
    while tipo != int:
    
        codigo =  input("Ingrese el codigo nuevamente..:")
        tipo = validar_tipo_input(codigo)
        
    codigo = int(codigo)
    return codigo 
    
def validar_precios(precio):
    
    tipo = validar_tipo_input(precio)
    
    while tipo != int or int(precio) <= 0:
        
        precio = input("Ingrese el precio del producto: ")
        tipo = validar_tipo_input(precio)
    
    precio = int(precio)
    
    return precio

