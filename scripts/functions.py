#funcion para mostrar el men
from datetime import datetime #funcion para mostrar la fecha y hora actual en el menú
import uuid #funcion para generar un id unico para cada pedido
def mostrar_menu(entradas, platos_principales, postres):
    print("----- MENÚ DEL RESTAURANTE -----\n")
    print("Entradas:")
    for entrada in entradas: #recorre la lista de diccionarios
        print(f"- {entrada['nombre']}: ${entrada['precio']}")
    print("\nPlatos Principales:")
    for plato in platos_principales:
        print(f"- {plato['nombre']}: ${plato['precio']}")
    print("\nPostres:")
    for postre in postres:
        print(f"- {postre['nombre']}: ${postre['precio']}")
    print("Agradecemos su visita y esperamos que disfrute de su comida!")

#funcion para realizar un pedido
def realizar_pedido(entradas, platos_principales, postres):
    print("Por favor, seleccione sus opciones del menú.")
    a=input("Seleccione una entrada: ")
    b=input("Seleccione un plato principal: ")
    c=input("Seleccione un postre: ")
    if a.lower() in [e['nombre'].lower() for e in entradas] and b.lower() in [p['nombre'].lower() for p in platos_principales] and c.lower() in [p['nombre'].lower() for p in postres]: #recorre las listas y compara
        print("Su pedido ha sido realizado con éxito.")
    else:
        print("Error: Una o más selecciones no son válidas. Por favor, intente de nuevo.")
    #regresar los datos del pedido para agregar a una base de datos o para procesar el pago
    return{
        'entrada':a,
        'plato_principal':b,
        'postre':c
    }

def calcular_total(pedido, entradas, platos_principales, postres):
    total=0
    for entrada in entradas:
        if entrada['nombre'].lower()==pedido['entrada'].lower():
            total+=entrada['precio']
    for plato in platos_principales:
        if plato['nombre'].lower()==pedido['plato_principal'].lower():
            total+=plato['precio']
    for postre in postres:
        if postre['nombre'].lower()==pedido['postre'].lower():
            total+=postre['precio']
    return total

def crear_orden (pedido:dict,total:float) -> dict:
    orden={
        'id':str(uuid.uuid4()), #genera un id unico para cada orden
        'pedido':pedido,
        'total':total,
        'fecha':datetime.now().strftime("%Y-%m-%d %H:%M:%S") #formatea la fecha y hora actual
    }
    return orden

def guardar_orden_como_texto(orden:dict):
    lineas=[
        f"ID de la orden: {orden['id']}",
        f"Fecha: {orden['fecha']}",
        f"Pedido: {orden['pedido']}", 
        f"Total: ${orden['total']}"
    ]

    with open("orden.txt","w") as archivo: #w significa que se va a escribir en el archivo (si no existe, se crea) y sobre escribe el contenido si ya existe con "a" se agrega al final del archivo sin sobrescribir
        archivo.write("\n".join(lineas))
    print("Orden guardada en 'orden.txt'") #notifica al usuario que la orden se ha guardado
