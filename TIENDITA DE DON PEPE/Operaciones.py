#Este Modulo es de operaciones de compra:

def total_carrito(totalg):
    igv = totalg * 0.18
    totalg += igv
    descuento = totalg * 0.10 if totalg >= 100 else 0
    totalg -= descuento

    print("Subtotal: S/", round(totalg - igv + descuento, 2))
    print("IGV: S/", round(igv, 2))
    if descuento > 0:
        print("Descuento: S/", round(descuento, 2))
    print("TOTAL: S/", round(totalg, 2))
    return totalg
