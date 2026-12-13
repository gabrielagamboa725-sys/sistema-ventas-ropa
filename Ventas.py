from Connection import conectar_bd

def registrar_venta(nombre_prenda, talla, precio_soles, cantidad, stock_actual):
    if cantidad > stock_actual:
        print("Error: Stock insuficiente para realizar la venta.")
        return 0, stock_actual
    total = precio_soles * cantidad
    nuevo_stock = stock_actual - cantidad
    print(f"Venta registrada: {cantidad}x {nombre_prenda} (Talla {talla})")
    print(f"Total a pagar: S/ {total:.2f}")
    print(f"Stock restante: {nuevo_stock}")
    return total, nuevo_stock

if __name__ == "__main__":
    print("=== SISTEMA DE VENTAS DE ROPA v1.0.1 ===")
    con = conectar_bd()
    if con:
        print("Base de datos conectada correctamente.")
        con.close()
    registrar_venta("Casaca Jean", "M", 120.00, 2, 10)
