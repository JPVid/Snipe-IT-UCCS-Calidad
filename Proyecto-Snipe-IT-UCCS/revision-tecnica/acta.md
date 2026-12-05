
Acta de revisión técnica

Información general

- Material revisado: Casos manuales MT-01 a MT-10, pruebas automatizadas AT-01 a AT-06, verificador de reglas y lista de verificación.
- Fecha: 5 de diciembre de 2026.
- Autor: Estudiante responsable del proyecto.
- Revisor independiente: No se contó con un revisor externo. Se realizó una autoinspección.

Hallazgos

(ID, Hallazgo, Acción propuesta)
REV-01, AT-01 y AT-03 presentaron diferencias entre la estructura esperada y la respuesta real de la API,  Ajustar las aserciones a la respuesta de Snipe-IT.
REV-02, AT-02 esperaba una validación obligatoria para status_id que no apareció en la respuesta real,  Ajustar las aserciones a las reglas reales de validación.
REV-03, AT-06 no pudo ejecutarse porque faltaba configurar la contraseña de acceso web,  Configurar las variables de entorno.
REV-04, Las pruebas automatizadas pueden dejar activos sintéticos en el inventario,  Incorporar limpieza de registros al finalizar las pruebas.
REV-05, La designación federal de R-05 requiere un campo personalizado que todavía no está configurado,  Configurar el campo y ampliar el verificador.

Resultados de la ejecución automatizada

- Funciones recopiladas: 7.
- Primera ejecución: 3 aprobadas y 4 fallidas.
- Pruebas aprobadas: AT-04 (dos escenarios) y AT-05.
- Pruebas fallidas: AT-01, AT-02, AT-03 y AT-06.
- Reejecución después de los ajustes: No realizada.

Decisión

Aprobado con cambios (provisional).

Los casos y la estructura del repositorio están preparados, pero quedan pendientes los ajustes y la validación completa de las pruebas automatizadas.

Limitaciones

La revisión fue realizada individualmente, sin participación de revisores independientes. Los resultados automatizados corresponden a una ejecución inicial y no representan una validación final del sistema.

Evidencias

Se cuenta con capturas de pantalla de pruebas y actividades realizadas en la instancia local de Snipe-IT. Se conservarán en la carpeta de evidencias del proyecto.
