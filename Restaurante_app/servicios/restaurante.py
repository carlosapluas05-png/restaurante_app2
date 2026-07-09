from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self._lista_productos: list[Producto] = []
        self._lista_clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        if any(p.nombre.lower() == producto.nombre.lower() for p in self._lista_productos):
            return False
        self._lista_productos.append(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self._lista_productos.copy()

    def buscar_producto(self, nombre_buscar: str) -> list[Producto]:
        return [p for p in self._lista_productos if nombre_buscar.lower() in p.nombre.lower()]

    def registrar_cliente(self, cliente: Cliente) -> bool:
        if any(c.id_cliente == cliente.id_cliente for c in self._lista_clientes):
            return False
        self._lista_clientes.append(cliente)
        return True

    def listar_clientes(self) -> list[Cliente]:
        return self._lista_clientes.copy()

    def buscar_cliente(self, criterio: str) -> list[Cliente]:
        return [c for c in self._lista_clientes
                if criterio.lower() in c.nombre.lower() or criterio.lower() in c.correo.lower()]