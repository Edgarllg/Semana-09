# Clase Producto
# Representa un producto dentro del inventario
# ============================================
class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        """
        Constructor de la clase Producto.
        Inicializa los atributos con los valores proporcionados.

        :param id_producto: int - Identificador único del producto
        :param nombre: str - Nombre del producto
        :param cantidad: int - Cantidad disponible
        :param precio: float - Precio unitario
        """
        self.id_producto = id_producto  # Identificador único
        self.nombre = nombre            # Nombre del producto
        self.cantidad = cantidad        # Stock disponible
        self.precio = precio            # Precio por unidad

    # ---------------- Getters ----------------
    def get_id(self):
        return self.id_producto

    def get_nombre(self):
        return self.nombre

    def get_cantidad(self):
        return self.cantidad

    def get_precio(self):
        return self.precio

    # ---------------- Setters ----------------
    def set_nombre(self, nombre):
        self.nombre = nombre

    def set_cantidad(self, cantidad):
        self.cantidad = cantidad

    def set_precio(self, precio):
        self.precio = precio


# ============================================
# Clase Inventario
# Almacena y gestiona una colección de productos
# ============================================
class Inventario:
    def __init__(self):
        """
        Constructor de la clase Inventario.
        Inicializa la lista donde se guardarán los productos.
        """
        self.productos = []

    def agregar_producto(self, producto):
        """
        Agrega un producto nuevo, validando que el ID no esté repetido.
        """
        # Comprobar si ya existe un producto con el mismo ID
        if any(p.get_id() == producto.get_id() for p in self.productos):
            print("El ID ya existe. No se puede agregar el producto.")
        else:
            self.productos.append(producto)
            print("Producto agregado correctamente.")

    def eliminar_producto(self, id_producto):
        """
        Elimina un producto según su ID.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print("Producto eliminado correctamente.")
                return
        print("Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        """
        Actualiza la cantidad y/o el precio de un producto.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                # Actualizar cantidad si se proporciona un valor
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                # Actualizar precio si se proporciona un valor
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                print("Producto actualizado correctamente.")
                return
        print("Producto no encontrado.")

    def buscar_producto(self, nombre):
        """
        Busca productos cuyo nombre contenga el texto ingresado.
        """
        encontrados = [p for p in self.productos if nombre.lower() in p.get_nombre().lower()]
        if encontrados:
            print("Productos encontrados:")
            for p in encontrados:
                print(f"ID: {p.get_id()}, Nombre: {p.get_nombre()}, Cantidad: {p.get_cantidad()}, Precio: ${p.get_precio():.2f}")
        else:
            print("No se encontraron productos con ese nombre.")

    def mostrar_productos(self):
        """
        Muestra todos los productos registrados en el inventario.
        """
        if self.productos:
            print("Inventario de productos:")
            for p in self.productos:
                print(f"ID: {p.get_id()}, Nombre: {p.get_nombre()}, Cantidad: {p.get_cantidad()}, Precio: ${p.get_precio():.2f}")
        else:
            print("No hay productos en el inventario.")


# ============================================
# Interfaz de Usuario en Consola
# Menú para interactuar con el inventario
# ============================================
def menu():
    inventario = Inventario()

    while True:
        # Mostrar opciones al usuario
        print("\n===== SISTEMA DE GESTIÓN DE INVENTARIOS =====")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todos los productos")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")

        # Opción 1: Añadir producto
        if opcion == "1":
            try:
                id_p = int(input("ID del producto: "))
                nombre = input("Nombre: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                producto = Producto(id_p, nombre, cantidad, precio)
                inventario.agregar_producto(producto)
            except ValueError:
                print("Entrada inválida. Intente de nuevo.")

        # Opción 2: Eliminar producto
        elif opcion == "2":
            try:
                id_p = int(input("ID del producto a eliminar: "))
                inventario.eliminar_producto(id_p)
            except ValueError:
                print("Entrada inválida.")

        # Opción 3: Actualizar producto
        elif opcion == "3":
            try:
                id_p = int(input("ID del producto a actualizar: "))
                cantidad = input("Nueva cantidad (deje vacío para no cambiar): ")
                precio = input("Nuevo precio (deje vacío para no cambiar): ")

                cantidad = int(cantidad) if cantidad else None
                precio = float(precio) if precio else None

                inventario.actualizar_producto(id_p, cantidad, precio)
            except ValueError:
                print("Entrada inválida.")

        # Opción 4: Buscar producto
        elif opcion == "4":
            nombre = input("Ingrese el nombre o parte del nombre: ")
            inventario.buscar_producto(nombre)

        # Opción 5: Mostrar todos los productos
        elif opcion == "5":
            inventario.mostrar_productos()

        # Opción 6: Salir del programa
        elif opcion == "6":
            print("Saliendo del sistema...")
            break

        # Opción inválida
        else:
            print("Opción no válida, intente de nuevo.")


# ============================================
# Punto de entrada del programa
# ============================================
if __name__ == "__main__":
    menu()