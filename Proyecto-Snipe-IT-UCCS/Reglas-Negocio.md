Reglas de Negocio - Snipe-IT en UCCS

1. Objetivo
Documentar las reglas que debe cumplir el proceso de gestión de activos de TI (ITAM) de UCCS y relacionarlas con las funciones disponibles en Snipe-IT. Estas reglas servirán como base para diseñar y ejecutar las pruebas de calidad.

2. Reglas de negocio

R-01: Todo activo controlado con un valor menor a $5,000 debe registrarse y rastrearse en Snipe-IT. Alta y listado de activos.

R-02: Cada activo debe identificarse mediante su número de serie. Campo de número de serie.

R-03: Cada activo debe contar con un ID o etiqueta de OIT, registrado en el sistema y adherido físicamente al equipo. Etiqueta de activo (Asset Tag).

R-04: Los activos deben asignarse a un usuario y los cambios de asignación deben quedar registrados. Asignación, devolución e historial.

R-05: Cada activo debe incluir nombre, modelo, fabricante, número de serie, fecha de compra, designación federal, ubicación y persona asignada. Campos estándar y un campo personalizado para la designación federal.

R-06: El inventario debe realizarse anualmente, a más tardar el 30 de junio. El conteo físico debe compararse con el registro del sistema y actualizarse. Auditoría de activos y reportes.

R-07: Antes de transferir un equipo entre usuarios, OIT debe reimaginarlo. Proceso externo a Snipe-IT; el sistema únicamente registra la transferencia.

R-08: La pérdida o el robo de un activo debe reportarse a OIT y registrarse en el sistema. Estados del activo.

R-09: Para dar de baja un equipo, se debe quitar el usuario asignado, registrar la orden de trabajo de Facilities y archivar el activo. En junio se reporta y elimina del sistema. Estado archivado y reportes.

R-10: El acceso debe realizarse con credenciales institucionales desde la red del campus o mediante VPN. Los enlaces departamentales gestionan los activos de su departamento. Autenticación, roles y permisos.

3. Consideraciones y limitaciones
Algunas reglas dependen de configuraciones o procesos que no pueden confirmarse directamente en la instancia institucional de UCCS.

R-05: La designación federal requiere un campo personalizado; se considera una configuración necesaria.

R-06: La auditoría y actualización del inventario se evaluarán mediante las funciones disponibles y el procedimiento documentado.

R-07: La reimagen del equipo ocurre fuera de Snipe-IT. Por lo tanto, las pruebas solo verificarán el registro de la transferencia.

R-08 y R-09: El uso de estados específicos para pérdida, robo y archivado depende de la configuración del sistema.

R-10: La autenticación institucional y el acceso mediante VPN se consideran parte del procedimiento de UCCS, pero no se verificarán directamente en la instancia local.

4. Relación con las pruebas
Estas reglas serán utilizadas para comprobar que las funciones de Snipe-IT cumplen con las necesidades del proceso ITAM. Cada regla deberá contar con al menos una prueba relacionada, ya sea manual o automatizada.
