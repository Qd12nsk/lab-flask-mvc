from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from tienda.services.producto_service import ProductoService
from tienda.exceptions import ErrorValidacion, ProductoNoEncontrado

producto_bp = Blueprint("productos", __name__, url_prefix="/productos")
servicio = ProductoService()

@producto_bp.route("/")
def listar():
    productos = servicio.listar_productos()
    return render_template("productos/lista.html", productos=productos)

@producto_bp.route("/agregar", methods=["GET", "POST"])
def agregar():
    if request.method == "POST":
        try:
            servicio.crear_producto(
                nombre=request.form.get("nombre", ""),
                precio=request.form.get("precio", "")
            )
            flash("Producto agregado correctamente", "ok")
            return redirect(url_for("productos.listar"))
        except ErrorValidacion as e:
            flash(str(e), "error")
    return render_template("productos/formulario.html")

@producto_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    try:
        producto = servicio.obtener_producto(id)
    except ProductoNoEncontrado:
        flash("Producto no encontrado", "error")
        return redirect(url_for("productos.listar"))
    if request.method == "POST":
        try:
            servicio.actualizar_producto(id, request.form.get("nombre", ""), request.form.get("precio", ""))
            flash("Producto actualizado correctamente", "ok")
            return redirect(url_for("productos.listar"))
        except ErrorValidacion as e:
            flash(str(e), "error")
    return render_template("productos/editar.html", producto=producto)

@producto_bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    try:
        servicio.eliminar_producto(id)
        flash("Producto eliminado", "ok")
    except ProductoNoEncontrado:
        flash("Producto no encontrado", "error")
    return redirect(url_for("productos.listar"))

@producto_bp.route("/api")
def api_listar():
    return jsonify([p.to_dict() for p in servicio.listar_productos()])
