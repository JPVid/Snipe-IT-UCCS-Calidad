
import uuid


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
