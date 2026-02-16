# servicios/inventario.py

from modelos.producto import Producto

class Inventario:
    """
    Clase que gestiona la lista de productos.
    """

    def __init__(self):s
        """
        Constructor (__init__)
        Inicializa la lista donde se almacenarán los productos.
        """
        self.productos = []

    # ===== AÑADIR PRODUCTO =====
    def agregar_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("Error: Ya existe un producto con ese ID.")
                return
        self.productos.append(producto)
        print("Producto agregado correctamente.")

    # ===== ELIMINAR PRODUCTO =====
    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print("Producto eliminado correctamente.")
                return
        print("Producto no encontrado.")

    # ===== ACTUALIZAR PRODUCTO =====
    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                print("Producto actualizado correctamente.")
                return
        print("Producto no encontrado.")

    # ===== BUSCAR PRODUCTO =====
    def buscar_por_nombre(self, nombre):
        resultados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    # ===== MOSTRAR INVENTARIO =====
    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            print("\n--- INVENTARIO ACTUAL ---")
            for p in self.productos:
                print(p)
