import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_crear_y_listar(client):
    r = client.post("/api/tareas", json={"titulo": "Configurar Jenkins"})
    assert r.status_code == 201
    assert r.get_json()["id"] == 1
    assert len(client.get("/api/tareas").get_json()) == 1


def test_titulo_obligatorio(client):
    assert client.post("/api/tareas", json={}).status_code == 400


def test_titulo_demasiado_largo(client):
    assert client.post("/api/tareas", json={"titulo": "x" * 101}).status_code == 400


def test_obtener_inexistente(client):
    assert client.get("/api/tareas/99").status_code == 404


def test_completar(client):
    client.post("/api/tareas", json={"titulo": "Escribir Jenkinsfile"})
    r = client.patch("/api/tareas/1/completar")
    assert r.get_json()["completada"] is True


def test_eliminar(client):
    client.post("/api/tareas", json={"titulo": "Borrar esto"})
    assert client.delete("/api/tareas/1").status_code == 204
    assert client.get("/api/tareas/1").status_code == 404


def test_contador_vacio(client):
    r = client.get("/api/tareas/contador")
    assert r.status_code == 200
    assert r.get_json() == {"total": 0, "completadas": 0}


def test_contador_con_tareas(client):
    client.post("/api/tareas", json={"titulo": "Una"})
    client.post("/api/tareas", json={"titulo": "Dos"})
    client.patch("/api/tareas/1/completar")
    assert client.get("/api/tareas/contador").get_json() == {"total": 2, "completadas": 1}
