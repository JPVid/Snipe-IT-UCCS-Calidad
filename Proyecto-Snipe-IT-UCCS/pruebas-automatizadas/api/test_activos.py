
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
