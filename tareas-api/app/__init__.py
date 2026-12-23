import os
from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    tareas = {}
    contador = {"siguiente": 1}

    @app.get("/health")
    def health():
        return jsonify(status="ok", version=os.getenv("APP_VERSION", "dev"))

    @app.get("/api/tareas")
    def listar():
        return jsonify(list(tareas.values()))

    @app.post("/api/tareas")
    def crear():
        datos = request.get_json(silent=True) or {}
        titulo = str(datos.get("titulo", "")).strip()
        if not titulo:
            return jsonify(error="El campo 'titulo' es obligatorio"), 400
        if len(titulo) > 100:
            return jsonify(error="El titulo no puede exceder 100 caracteres"), 400
        tarea = {"id": contador["siguiente"], "titulo": titulo, "completada": False}
        tareas[tarea["id"]] = tarea
        contador["siguiente"] += 1
        return jsonify(tarea), 201

    @app.get("/api/tareas/contador")
    def resumen():
        completadas = sum(1 for t in tareas.values() if t["completada"])
        return jsonify(total=len(tareas), completadas=completadas)

    @app.get("/api/tareas/<int:tarea_id>")
    def obtener(tarea_id):
        tarea = tareas.get(tarea_id)
        if tarea is None:
            return jsonify(error="Tarea no encontrada"), 404
        return jsonify(tarea)

    @app.patch("/api/tareas/<int:tarea_id>/completar")
    def completar(tarea_id):
        tarea = tareas.get(tarea_id)
        if tarea is None:
            return jsonify(error="Tarea no encontrada"), 404
        tarea["completada"] = True
        return jsonify(tarea)

    @app.delete("/api/tareas/<int:tarea_id>")
    def eliminar(tarea_id):
        if tareas.pop(tarea_id, None) is None:
            return jsonify(error="Tarea no encontrada"), 404
        return "", 204

    return app
