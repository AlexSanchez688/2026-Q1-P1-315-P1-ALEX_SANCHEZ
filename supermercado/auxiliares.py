""" 
1) Cargar producto
Solicitar código, nombre, precio y stock. 
Validar código no repetido, 
precio mayor a cero y
stock no negativo

"""
from supermercado import validaciones



def cargar_codigo(codigos:list) ->list:
    
    codigo = input("Ingrese el codigo del producto: ")
    
    codigo = validaciones.validar_codigo(codigo)
    
    codigos.append(codigo)
    
    return codigos 



def cargar_producto(productos:list) ->list:
    
    producto = input("Ingrese el nombre del producto: ")
    
    productos.append(producto)
    
    return productos 


def cargar_precios(precios:list) ->list:
    
    precio = input("Ingrese el precio del producto: ")
    precio = validaciones.validar_precios(precio)
    precios.append(precio)
    
    return precios
    
    
def cargar_stock(stocks:list) ->list:
    
    stock = input("Ingrese el stock del producto: ")
    stock = validaciones.validar_stocks(stock)
    stocks.append(stock)
    
    return stocks 




"""
2) Mostrar productos
Mostrar todos los productos cargados de forma clara y ordenada.

"""


def mostrar_productos(productos:list,codigos:list,precios:list,stocks:list) ->str:
    
    n = len(productos)
    c = 0
    for i in range(n):
        c += 1
        print(f"""
        
        --------PRODUCTO: {c}--------
            Producto: {productos[i]}
            Codigos: {codigos[i]}
            Precios: {precios[i]}
            Stock: {stocks[i]}
        
        
        """)



""" 
3) Buscar producto por código
Buscar manualmente recorriendo la estructura de datos utilizada.
"""
    



def buscar_codigo(codigos:list,productos:list) -> str:
    c = int(input("Ingrese el codigo del producto que desea buscar: "))
    n = len(codigos)
    for i in range(n):
        
        if c == codigos[i]:
            
            mensaje = f" El codigo corresponde al producto buscado es: {productos[i]}"
            
            return print(mensaje)
        
    print("El codigo no corresponde a ningun producto")
        
   
    
            
    
""" 
4) Ordenar productos por precio
Ordenar manualmente utilizando un algoritmo de ordenamiento.
"""

def ordenar_productos(productos:list, precios:list,codigos:list,stocks:list) ->str:
    
    
    for i in range(len(precios)):
        for j in range(0, len(precios)-1):
            if precios[j] > precios[j+1]:
        
                precios[j],precios[j+1]= precios[j+1],precios[j]
                #intercambiamos productos
                productos[j],productos[j+1] = productos[j+1],productos[j]
                #intercambiamos codigos
                codigos[j],codigos[j+1] = codigos[j+1],codigos[j]
                #intercambiamos stock
                stocks[j],stocks[j+1] = stocks[j+1],stocks[j]
                
                
        mensaje = f"""
            -----Productos ordenados----
                producto: {productos[i]}
                Precio:{precios[i]}
                Codigos: {codigos[i]}
                Stock: {stocks[i]}
            
                 """
        
        print(mensaje)
        
                
            
    
""" 
5) Mostrar producto con menor stock
Determinar manualmente cuál es el producto con menor cantidad disponible
"""    

def producto_menor_stock(productos:list,stocks:list) :
    
    pass
            
    
            
            
            
""" 
6) Calcular valor total del inventario
Calcular el valor total del inventario considerando precio por stock.

"""
    
    
    
    
def calculo_inventario(precios:list,stocks:list):
    
    suma = 0
    
    n = len(precios)
    
    for i in range(n):
        
        subtotal = precios[i]*stocks[i]
        print(f"{precios[i]} * {stocks[i]} = {subtotal}")
        suma += subtotal
        
    
    print(f"El total del inventario es de ${suma}")