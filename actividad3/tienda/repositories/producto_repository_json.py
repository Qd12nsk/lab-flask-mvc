import json
import os
from tienda.models.producto import Producto
from tienda.exceptions import ProductoNoEncontrado

_RUTA_DEFAULT = os.path.join(os.path.dirname(__file__), "..", "data", "productos.json")

class ProductoRepositoryJSON:
    def __init__(self, ruta=_RUTA_DEFAULT):
        self._ruta = os.path.abspath(ruta)
        os.makedirs(os.path.dirname(self._ruta), exist_ok=True)
        if not os.path.exists(self._ruta):
            self._guardar([
                Producto(1, "Laptop", 3500.00),
                Producto(2, "Mouse", 45.50),
                Producto(3, "Teclado", 120.00),
            ])

    def _cargar(self):
        with open(self._ruta, "r", encoding="utf-8") as f:
            return [Producto(**d) for d in json.load(f)]

    def _guardar(self, productos):
        with open(self._ruta, "w", encoding="utf-8") as f:
            json.dump([p.to_dict() for p in productos], f, ensure_ascii=False, indent=2)

    def listar(self):
        return self._cargar()

    def obtener(self, id):
        for p in self._cargar():
            if p.id == id:
                return p
        raise ProductoNoEncontrado(f"No existe el producto {id}")

    def agregar(self, producto):
        datos = self._cargar()
        producto.id = max((p.id for p in datos), default=0) + 1
        datos.append(producto)
        self._guardar(datos)
        return producto

    def actualizar(self, producto):
        datos = self._cargar()
        for i, p in enumerate(datos):
            if p.id == producto.id:
                datos[i] = producto
                self._guardar(datos)
                return producto
        raise ProductoNoEncontrado(f"No existe el producto {producto.id}")

    def eliminar(self, id):
        datos = self._cargar()
        for i, p in enumerate(datos):
            if p.id == id:
                datos.pop(i)
                self._guardar(datos)
                return
        raise ProductoNoEncontrado(f"No existe el producto {id}")
