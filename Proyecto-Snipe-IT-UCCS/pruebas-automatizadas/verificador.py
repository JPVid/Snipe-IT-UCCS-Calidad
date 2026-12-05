
from datetime import date, datetime


def ObtenerNombreRelacionado(Activo, Campo):
    Relacion = Activo.get(Campo)

    if isinstance(Relacion, dict):
        return Relacion.get("name")

    return None


def ObtenerFecha(Activo, Campo):
    Fecha = Activo.get(Campo)

    if isinstance(Fecha, dict):
        return Fecha.get("date")

    return Fecha


CAMPOS_MINIMOS = {
    "name": lambda Activo: Activo.get("name"),
    "model": lambda Activo: ObtenerNombreRelacionado(Activo, "model"),
    "manufacturer": lambda Activo: ObtenerNombreRelacionado(Activo, "manufacturer"),
    "serial": lambda Activo: Activo.get("serial"),
    "purchase_date": lambda Activo: ObtenerFecha(Activo, "purchase_date"),
    "location": lambda Activo: ObtenerNombreRelacionado(Activo, "location"),
    "assigned_to": lambda Activo: ObtenerNombreRelacionado(Activo, "assigned_to")
}


def ObtenerCamposFaltantes(Activo):
    return [
        Campo
        for Campo, ObtenerValor in CAMPOS_MINIMOS.items()
        if not ObtenerValor(Activo)
    ]


def TieneAuditoriaVencida(Activo, Hoy=None):
    Hoy = Hoy or date.today()
    ProximaAuditoria = ObtenerFecha(Activo, "next_audit_date")

    if not ProximaAuditoria:
        return False

    if isinstance(ProximaAuditoria, datetime):
        ProximaAuditoria = ProximaAuditoria.date()
    elif not isinstance(ProximaAuditoria, date):
        ProximaAuditoria = date.fromisoformat(str(ProximaAuditoria)[:10])

    return ProximaAuditoria < Hoy


def VerificarActivo(Activo):
    return {
        "id": Activo.get("id"),
        "asset_tag": Activo.get("asset_tag"),
        "campos_faltantes": ObtenerCamposFaltantes(Activo),
        "auditoria_vencida": TieneAuditoriaVencida(Activo)
    }
