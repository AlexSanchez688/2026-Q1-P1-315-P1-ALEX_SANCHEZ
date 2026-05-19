from supermercado import menu, validaciones,auxiliares






codigos = []
productos = []
precios = []
stocks = []

corriendo = True 



while corriendo:
    
    menu.menu()
    
    opcion = input("Ingrese una opcion: ")
    opcion = validaciones.validar_opcion(opcion)
    
    match opcion:
        
        case 1:
            productos = auxiliares.cargar_producto(productos)
            
            codigos = auxiliares.cargar_codigo(codigos)
            
            precios = auxiliares.cargar_precios(precios)
            
            stocks = auxiliares.cargar_stock(stocks)
        
        
        case 2:
            if productos:
                auxiliares.mostrar_productos(productos,codigos,precios,stocks)
            else: 
                print("Debe agregar productos , lista vacia")
        case 3:
            
            if productos:
                auxiliares.buscar_codigo(codigos,productos)
            else:
                print("Debe agregar productos , lista vacia")
                
        case 4:
            if productos:
                auxiliares.ordenar_productos(productos,codigos,precios,stocks)
                
            else:
                print("Debe agregar productos , lista vacia") 
        case 5:
            
            if productos:
                pass
            else:
                print("Debe agregar productos , lista vacia")  
        case 6:
            if productos:
                auxiliares.calculo_inventario(precios,stocks) 
            else:
                print("Debe agregar productos , lista vacia") 
                
        case _:
            corriendo = False 
        
    
    
    