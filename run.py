from data.data import menu_data
from scripts.functions import mostrar_menu, realizar_pedido, calcular_total, crear_orden, guardar_orden_como_texto

def main():
    while True:
        mostrar_menu(**menu_data)
    
        pedido=realizar_pedido(**menu_data)
        print("Detalles del pedido:", pedido) #el  returno de la funcion realizar_pedido no es 
        total=calcular_total(pedido, **menu_data) #pedido= → nombre del parámetro que espera la función calcular_total pedido (a la derecha del =) → la variable local que contiene el pedido que devolvió realizar_pedido
        print(f"El total a pagar es: ${total}")
        orden=crear_orden(pedido, total)
        print("Orden creada:", orden)
        guardar_orden_como_texto(orden) 
        otra_orden=input("¿Desea realizar otra orden? (s/n): ")
        
        if otra_orden.lower()!='s':
            print("Gracias por su visita. ¡Hasta luego!")
            break   



if __name__ == "__main__":
    main()

