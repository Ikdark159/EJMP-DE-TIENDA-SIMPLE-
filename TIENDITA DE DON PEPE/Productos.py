productos_supermercado = {
    "Arroz": {"codigo": "P001", "precio": 1.50, "cantidad": 30},
    "Leche": {"codigo": "P002", "precio": 0.90, "cantidad": 50},
    "Pan": {"codigo": "P003", "precio": 1.00, "cantidad": 100},
    "Huevos": {"codigo": "P004", "precio": 2.20, "cantidad": 40},
    "Tomates": {"codigo": "P005", "precio": 2.50, "cantidad": 60},
    "Aceite": {"codigo": "P006", "precio": 3.80, "cantidad": 20},
    "Azúcar": {"codigo": "P007", "precio": 1.20, "cantidad": 80},
    "Sal": {"codigo": "P008", "precio": 0.30, "cantidad": 150},
    "Jabón": {"codigo": "P009", "precio": 2.00, "cantidad": 25},
    "Papel Higiénico": {"codigo": "P010", "precio": 3.50, "cantidad": 45}
}

def datos():
    for nombre, datos in productos_supermercado.items():
        print("Producto:", nombre, "==> Precio:", datos["precio"], "==> Cantidad:", datos["cantidad"], "==> Codigo:", datos["codigo"])

# carrito
carrito = []

def add_carrito():
    codigo = input("Ingrese el ID del producto que desea agregar: ")

    for nombre, datos in productos_supermercado.items():
        if datos["codigo"] == codigo:
            cantidad = int(input("Ingrese la cantidad que desea: "))
            if cantidad <= datos["cantidad"]:
                carrito.append({
                    "nombre": nombre,
                    "codigo": datos["codigo"],
                    "precio": datos["precio"],   
                    "cantidad": cantidad
                })
                datos["cantidad"] -= cantidad
                print(f"{cantidad} unidades de {nombre} agregados al carrito")
            else:
                print("No hay suficiente stock, lo sentimos")
            return

    print("Código inválido")

def mostrar_carrito():
    print("===== CARRITO DE COMPRAS =====")
    totalg = 0

    for item in carrito:
        total = item["precio"] * item["cantidad"]
        print(item["cantidad"], "x", item["nombre"], "= S/", total)
        totalg += total

    print("-----------------------------")
    print("TOTAL GENERAL: S/", totalg)
    print("=============================")
    return totalg

def retirar_carrito():
    if len(carrito) == 0:
        print("El carrito está vacío")
        return

    codigo = input("Ingrese el ID del producto que desea retirar: ")

    for item in carrito:
        if item["codigo"] == codigo:
            cantidad = int(input("Ingrese la cantidad a retirar: "))
            if cantidad >= item["cantidad"]:
                cantidad = item["cantidad"]
                carrito.remove(item)
                print("Se retiró todo el producto del carrito")
            else:
                item["cantidad"] -= cantidad
                print("Se retiró", cantidad, "del producto")

            # Devolver al stock
            productos_supermercado[item["nombre"]]["cantidad"] += cantidad
            return

    print("Código no encontrado en el carrito")
