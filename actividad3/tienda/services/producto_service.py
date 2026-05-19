from tienda.models.producto import Producto
from tienda.repositories.producto_repository_json import ProductoRepositoryJSON
from tienda.exceptions import ErrorValidacion

class ProductoService:
    def __init__(self, repositorio=None):
        self._repo = repositorio or ProductoRepositoryJSON()

    def listar_productos(self):
        return self._repo.listar()

    def obtener_producto(self, id):
        return self._repo.obtener(id)

    def crear_producto(self, nombre, precio):
        self._validar(nombre, precio)
        producto = Producto(id=0, nombre=nombre.strip(), precio=float(precio))
        return self._repo.agregar(producto)

    def actualizar_producto(self, id, nombre, precio):
        self._validar(nombre, precio)
        producto = self._repo.obtener(id)
        producto.nombre = nombre.strip()
        producto.precio = float(precio)
        return self._repo.actualizar(producto)

    def eliminar_producto(self, id):
        return self._repo.eliminar(id)

    def _validar(self, nombre, precio):
        if not nombre or len(nombre.strip()) < 2:
            raise ErrorValidacion("El nombre debe tener al menos 2 caracteres.")
        try:
            precio_num = float(precio)
        except (TypeError, ValueError):
            raise ErrorValidacion("El precio debe ser un número.")
        if precio_num <= 0:
            raise ErrorValidacion("El precio debe ser mayor a cero.")
