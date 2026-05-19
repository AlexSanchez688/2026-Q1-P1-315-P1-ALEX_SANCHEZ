# def ordenar_productos(productos:list, precios:list,codigos:list,stocks:list) ->str:
    
    
#     for i in range(len(precios)):
#         for j in range(0, len(precios)-1):
#             if precios[j] > precios[j+1]:
        
#                 precios[j],precios[j+1]= precios[j+1],precios[j]
#                 #intercambiamos productos
#                 productos[j],productos[j+1] = productos[j+1],productos[j]
#                 #intercambiamos codigos
#                 codigos[j],codigos[j+1] = codigos[j+1],codigos[j]
#                 #intercambiamos stock
#                 stocks[j],stocks[j+1] = stocks[j+1],stocks[j]
                
                
#         mensaje = f"""
#             -----Productos ordenados----
#                 producto: {productos[i]}
#                 Precio:{precios[i]}
#                 Codigos: {codigos[i]}
#                 Stock: {stocks[i]}
            
#                  """
        
#         print(mensaje)
        
        
        
# productos = ["jamon","queso","azucar",]
# precios = [10,2,5]
# codigos = [123,1234,34]
# stocks = [1,3,4]


# ordenar_productos(productos,precios,codigos,stocks)


stocks = [3,2,0,1]

productos = ["harina","azucar","yerba","limon"]

def producto_menor_stock(productos:list,stocks:list) :
    
    n = len(stocks)
    
    menor = stocks[0]
    
    for i in range(n):
        
        if stocks[i] <= menor:
            menor = stocks[i]
            producto_menor = productos[i]
    print(f"El producto con menor stock es: {producto_menor} con {menor}")
        
        
  


def calculo_inventario(precios:list,stocks:list):
    
    suma = 0
    
    n = len(precios)
    
    for i in range(n):
        
        subtotal = precios[i]*stocks[i]
        print(f"{precios[i]} * {stocks[i]} = {subtotal}")
        suma += subtotal
        
    
    print(f"El total del inventario es de ${suma}")
    

precios = [10,20,30]

stocks = [0,2,5]

calculo_inventario(precios,stocks)