Matriz de Trazabilidad - Snipe-IT en UCCS

1. Objetivo

Relacionar las reglas de negocio identificadas para el proceso ITAM de UCCS con los casos de prueba manuales y automatizados. Esto permite comprobar que los requisitos importantes estén cubiertos durante la evaluación de Snipe-IT.

2. Matriz de trazabilidad (Regla, Pruebas manuales, Pruebas automatizadas)
(R-01), (MT-01, MT-10), (AT-01, AT-05)
(R-02), (MT-02), (AT-01)
(R-03), (MT-02), (AT-01)
(R-04), (MT-03, MT-04, MT-05), (AT-03, AT-06)
(R-05), (MT-01, MT-10), (AT-01, AT-02, AT-05)
(R-06), (MT-05, MT-07, MT-10), (AT-05)
(R-07), (MT-04), (No aplica)
(R-08), (MT-08), (No aplica)
(R-09), (MT-09), (No aplica)
(R-10), (MT-06), (AT-04, AT-06)

3. Identificación de los casos de prueba

Pruebas manuales (ID, Objetivo)
(MT-01), (Registrar un activo con los datos mínimos requeridos.)
(MT-02), (Comprobar el comportamiento ante etiquetas o números de serie duplicados.)
(MT-03), (Asignar un activo a un usuario.)
(MT-04), (Devolver y transferir un activo a otro usuario.)
(MT-05), (Verificar el historial y la bitácora de movimientos.)
(MT-06), (Comprobar los permisos de acceso según el rol.)
(MT-07), (Realizar la auditoría anual de un activo.)
(MT-08), (Registrar la pérdida o el robo de un activo.)
(MT-09), (Dar de baja y archivar un activo.)
(MT-10), (Generar y exportar un reporte de activos.)

Pruebas automatizadas (ID, Objetivo, Herramienta)
(AT-01), (Crear y consultar un activo mediante la API, verificando sus datos.), (pytest + requests)
(AT-02), (Intentar crear un activo sin los campos obligatorios y comprobar la validación.), (pytest + requests)
(AT-03), (Asignar y devolver un activo mediante la API.), (pytest + requests)
(AT-04), (Comprobar el rechazo de solicitudes sin token o con un token inválido.), (pytest + requests)
(AT-05), (Identificar activos con datos mínimos incompletos o auditorías vencidas.), (pytest + requests)
(AT-06), (Iniciar sesión desde la interfaz, crear un activo y verificar que aparezca en el listado.), (Playwright)

4. Cobertura y limitaciones
Las diez reglas de negocio cuentan con al menos una prueba manual relacionada. Las pruebas automatizadas complementan la cobertura de las funciones que pueden verificarse mediante la API o la interfaz.
Las reglas R-07, R-08 y R-09 no cuentan con pruebas automatizadas definidas, por lo que su verificación se realizará manualmente.
La cobertura definitiva deberá confirmarse después de ejecutar las pruebas y registrar sus resultados. La matriz podrá actualizarse si se identifican nuevas reglas, casos de prueba o cambios en el alcance.
