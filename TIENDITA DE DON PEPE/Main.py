import Productos
import Operaciones
print(dir(Operaciones))
while True:
    print("===========================")
    print(" BIENVENIDO A LA TIENDA")
    print("===========MENÚ=============")
    print("1- VER PRODUCTOS DISPONIBLES")
    print("2- AGREGAR COMPRA")
    print("3- RETIRAR PRODUCTO")
    print("4- MOSTRANDO SU CARRITO")
    print("5- PAGAR")
    print("6- SALIR DEL CARRITO")
    print("-----------------------------")

    opc=int(input("Elija su opcion: "))

   
    if opc == 1:
        print("Mostrando productos disponibles...")
        print("--------------------------------")
        Productos.datos()

    elif opc == 2:
        print("Agregando compra...")
        Productos.add_carrito()

    elif opc == 3:
        print("Retirando producto...")
        Productos.retirar_carrito()

    elif opc == 4:
        print("Mostrando su carrito...")
        totalg = Productos.mostrar_carrito()

    elif opc == 5:
        print("Total a Pagar")
        print("Si su compra supera los S/100 recibira un descuento 10%")
        totalg = Productos.mostrar_carrito()
        Operaciones.total_carrito(totalg)

    elif opc == 6:
        print("Gracias por comprar, vuelva pronto :)")
        break

    else:
        print("Error, valor inválido")       