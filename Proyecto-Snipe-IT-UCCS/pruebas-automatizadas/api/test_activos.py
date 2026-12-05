
import os
import uuid
import requests
from verificador import VerificarActivo


def test_AT01_CrearYConsultarActivo(SesionAPI):
    Etiqueta = f"AT01-{uuid.uuid4().hex[:8]}"

    DatosActivo = {
        "name": "Laptop de prueba automatizada",
        "asset_tag": Etiqueta,
        "model_id": 1,
        "status_id": 2
    }

    RespuestaCreacion = SesionAPI.post(
        f"{SesionAPI.BaseUrl}/api/v1/hardware",
        json=DatosActivo
    )

    assert RespuestaCreacion.status_code in (200, 201), RespuestaCreacion.text

    ActivoCreado = RespuestaCreacion.json()["payload"]

    RespuestaConsulta = SesionAPI.get(
        f"{SesionAPI.BaseUrl}/api/v1/hardware/{ActivoCreado['id']}"
    )

    assert RespuestaConsulta.status_code == 200, RespuestaConsulta.text

    ActivoConsultado = RespuestaConsulta.json()["payload"]

    assert ActivoConsultado["asset_tag"] == Etiqueta
    assert ActivoConsultado["model"]["id"] == 1
    assert ActivoConsultado["status_label"]["id"] == 2


def ObtenerTotalActivos(SesionAPI):
    Respuesta = SesionAPI.get(
        f"{SesionAPI.BaseUrl}/api/v1/hardware",
        params={"limit": 1}
    )

    assert Respuesta.status_code == 200, Respuesta.text
    return Respuesta.json()["total"]


def test_AT02_RechazarActivoIncompleto(SesionAPI):
    CantidadAntes = ObtenerTotalActivos(SesionAPI)

    Respuesta = SesionAPI.post(
        f"{SesionAPI.BaseUrl}/api/v1/hardware",
        json={}
    )

    assert Respuesta.status_code in (200, 400, 422), Respuesta.text

    Resultado = Respuesta.json()

    assert Resultado.get("status") == "error"
    assert isinstance(Resultado.get("messages"), dict)
    assert "model_id" in Resultado["messages"]
    assert "status_id" in Resultado["messages"]

    CantidadDespues = ObtenerTotalActivos(SesionAPI)

    assert CantidadDespues == CantidadAntes


def test_AT03_AsignarYDevolverActivo(SesionAPI):
    IdUsuario = int(os.getenv("SNIPEIT_TEST_USER_ID", "1"))
    Etiqueta = f"AT03-{uuid.uuid4().hex[:8]}"

    DatosActivo = {
        "name": "Laptop para prueba de asignacion",
        "asset_tag": Etiqueta,
        "model_id": 1,
        "status_id": 2
    }

    RespuestaCreacion = SesionAPI.post(
        f"{SesionAPI.BaseUrl}/api/v1/hardware",
        json=DatosActivo
    )

    assert RespuestaCreacion.status_code in (200, 201), RespuestaCreacion.text

    IdActivo = RespuestaCreacion.json()["payload"]["id"]

    RespuestaCheckout = SesionAPI.post(
        f"{SesionAPI.BaseUrl}/api/v1/hardware/{IdActivo}/checkout",
        json={
            "checkout_to_type": "user",
            "assigned_user": IdUsuario,
            "status_id": 2,
            "note": "Prueba automatizada AT-03"
        }
    )

    assert RespuestaCheckout.status_code == 200, RespuestaCheckout.text

    try:
        RespuestaConsulta = SesionAPI.get(
            f"{SesionAPI.BaseUrl}/api/v1/hardware/{IdActivo}"
        )

        assert RespuestaConsulta.status_code == 200, RespuestaConsulta.text

        Asignado = RespuestaConsulta.json()["payload"]["assigned_to"]

        assert Asignado is not None
        assert int(Asignado["id"]) == IdUsuario

    finally:
        RespuestaCheckin = SesionAPI.post(
            f"{SesionAPI.BaseUrl}/api/v1/hardware/{IdActivo}/checkin",
            json={
                "status_id": 2,
                "note": "Devolucion de prueba automatizada AT-03"
            }
        )

        assert RespuestaCheckin.status_code == 200, RespuestaCheckin.text

    RespuestaFinal = SesionAPI.get(
        f"{SesionAPI.BaseUrl}/api/v1/hardware/{IdActivo}"
    )

    assert RespuestaFinal.status_code == 200, RespuestaFinal.text
    assert RespuestaFinal.json()["payload"].get("assigned_to") is None


def test_AT04_RechazarSolicitudesSinToken(SesionAPI):
    Url = f"{SesionAPI.BaseUrl}/api/v1/hardware"
    Cabeceras = {
        "Accept": "application/json"
    }

    Respuesta = requests.get(
        Url,
        headers=Cabeceras,
        timeout=15
    )

    assert Respuesta.status_code in (401, 403), Respuesta.text


def test_AT04_RechazarTokenInvalido(SesionAPI):
    Url = f"{SesionAPI.BaseUrl}/api/v1/hardware"
    Cabeceras = {
        "Authorization": "Bearer token_invalido",
        "Accept": "application/json"
    }

        Respuesta = requests.get(
        Url,
        headers=Cabeceras,
        timeout=15
    )

    assert Respuesta.status_code in (401, 403), Respuesta.text

def ObtenerTodosActivos(SesionAPI):
    Activos = []
    Pagina = 1

    while True:
        Respuesta = SesionAPI.get(
            f"{SesionAPI.BaseUrl}/api/v1/hardware",
            params={
                "limit": 500,
                "page": Pagina
            }
        )

        assert Respuesta.status_code == 200, Respuesta.text

        Resultado = Respuesta.json()
        Filas = Resultado.get("rows", [])

        Activos.extend(Filas)

        PaginasTotales = Resultado.get("total_pages", Pagina)

        if not Filas or Pagina >= PaginasTotales:
            break

        Pagina += 1

    return Activos


def test_AT05_ReporteCumplimientoActivos(SesionAPI):
    Activos = ObtenerTodosActivos(SesionAPI)

    Reporte = [
        VerificarActivo(Activo)
        for Activo in Activos
    ]

    Hallazgos = [
        Resultado
        for Resultado in Reporte
        if Resultado["campos_faltantes"] or Resultado["auditoria_vencida"]
    ]

    print(f"\nActivos revisados: {len(Activos)}")
    print(f"Activos con observaciones: {len(Hallazgos)}")

    for Hallazgo in Hallazgos:
        print(f"\nActivo: {Hallazgo['asset_tag']} (ID: {Hallazgo['id']})")

        if Hallazgo["campos_faltantes"]:
            print(f"Campos faltantes: {', '.join(Hallazgo['campos_faltantes'])}")

        if Hallazgo["auditoria_vencida"]:
            print("Auditoria vencida")

    assert len(Reporte) == len(Activos)
    assert len({Activo["id"] for Activo in Reporte}) == len(Reporte)

        timeout=15
    )

    assert Respuesta.status_code in (401, 403), Respuesta.text
