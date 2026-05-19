import unittest
from tienda.models.producto import Producto
from tienda.services.producto_service import ProductoService
from tienda.exceptions import ErrorValidacion, ProductoNoEncontrado


class RepositorioFalso:
    """Repositorio en memoria usado solo en pruebas."""

    def __init__(self):
        self._datos = [
            Producto(1, "Laptop", 3500.00),
            Producto(2, "Mouse", 45.50),
        ]

    def listar(self):
        return list(self._datos)

    def obtener(self, id):
        for p in self._datos:
            if p.id == id:
                return p
        raise ProductoNoEncontrado(f"No existe el producto {id}")

    def agregar(self, producto):
        producto.id = max(p.id for p in self._datos) + 1
        self._datos.append(producto)
        return producto

    def actualizar(self, producto):
        for i, p in enumerate(self._datos):
            if p.id == producto.id:
                self._datos[i] = producto
                return producto
        raise ProductoNoEncontrado(f"No existe el producto {producto.id}")

    def eliminar(self, id):
        for i, p in enumerate(self._datos):
            if p.id == id:
                self._datos.pop(i)
                return
        raise ProductoNoEncontrado(f"No existe el producto {id}")


class TestProductoService(unittest.TestCase):

    def setUp(self):
        self.servicio = ProductoService(repositorio=RepositorioFalso())

    # --- listar ---
    def test_listar_devuelve_todos(self):
        productos = self.servicio.listar_productos()
        self.assertEqual(len(productos), 2)

    # --- crear ---
    def test_crear_producto_valido(self):
        p = self.servicio.crear_producto("Monitor", "850")
        self.assertEqual(p.nombre, "Monitor")
        self.assertEqual(p.precio, 850.0)

    def test_crear_nombre_corto_lanza_error(self):
        with self.assertRaises(ErrorValidacion):
            self.servicio.crear_producto("A", "10")

    def test_crear_precio_no_numerico_lanza_error(self):
        with self.assertRaises(ErrorValidacion):
            self.servicio.crear_producto("Audífonos", "abc")

    def test_crear_precio_cero_lanza_error(self):
        with self.assertRaises(ErrorValidacion):
            self.servicio.crear_producto("Audífonos", "0")

    def test_crear_precio_negativo_lanza_error(self):
        with self.assertRaises(ErrorValidacion):
            self.servicio.crear_producto("Audífonos", "-5")

    # --- obtener ---
    def test_obtener_producto_existente(self):
        p = self.servicio.obtener_producto(1)
        self.assertEqual(p.nombre, "Laptop")

    def test_obtener_producto_inexistente_lanza_error(self):
        with self.assertRaises(ProductoNoEncontrado):
            self.servicio.obtener_producto(99)

    # --- actualizar ---
    def test_actualizar_producto(self):
        p = self.servicio.actualizar_producto(1, "Laptop Pro", "4000")
        self.assertEqual(p.nombre, "Laptop Pro")
        self.assertEqual(p.precio, 4000.0)

    def test_actualizar_producto_inexistente_lanza_error(self):
        with self.assertRaises(ProductoNoEncontrado):
            self.servicio.actualizar_producto(99, "Producto válido", "10")

    def test_actualizar_con_datos_invalidos_lanza_error(self):
        with self.assertRaises(ErrorValidacion):
            self.servicio.actualizar_producto(1, "X", "10")

    # --- eliminar ---
    def test_eliminar_producto(self):
        self.servicio.eliminar_producto(2)
        self.assertEqual(len(self.servicio.listar_productos()), 1)

    def test_eliminar_producto_inexistente_lanza_error(self):
        with self.assertRaises(ProductoNoEncontrado):
            self.servicio.eliminar_producto(99)


if __name__ == "__main__":
    unittest.main()
