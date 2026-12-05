
Controles actuales de confiabilidad y seguridad

Este apartado identifica los controles relacionados con la confidencialidad, seguridad, integridad y resistencia del proceso ITAM de UCCS, tomando como referencia la información pública disponible.

Propiedad, Controles identificados, Brechas u observaciones

Confidencialidad, Acceso con credenciales institucionales desde la red del campus o VPN. Los enlaces departamentales gestionan los activos de sus áreas. También existe restricción de permisos administrativos,  No se conoce la configuración específica de roles de Snipe-IT ni si se utiliza autenticación multifactor.
Seguridad, Restricción de instalación de software en equipos institucionales y revisión de seguridad en las compras mediante CU Marketplace. Snipe-IT también publica avisos de seguridad,  No se conoce la política de actualización y aplicación de parches utilizada por UCCS.
Integridad, Identificación de activos mediante serie o etiqueta, inventario físico anual, historial de actividad y archivado de registros antes de su eliminación,  No se conoce un registro dentro del sistema que documente la evidencia de reimagen de los equipos antes de transferirlos.
Resistencia y confiabilidad, Snipe-IT funciona como herramienta de gestión de activos y permite conservar información e historiales,  No se encontró información pública suficiente sobre respaldos, recuperación ante desastres o alta disponibilidad.

Observaciones de seguridad

Se identificó la vulnerabilidad CVE-2019-25264, relacionada con una versión antigua de Snipe-IT (4.7.5) y la carga de archivos SVG.

Este antecedente demuestra la importancia de mantener actualizado el sistema y revisar los permisos de carga de archivos. No confirma que la versión utilizada actualmente por UCCS o nuestra instancia local sea vulnerable.

Capacidades de Snipe-IT

La herramienta ofrece mecanismos de seguridad como:

- Cifrado de contraseñas mediante bcrypt.
- Protección contra intentos repetidos de inicio de sesión.
- Configuración de autenticación de dos factores.
- Administración de roles y permisos.

La disponibilidad de estas funciones en el producto no significa que estén habilitadas en la instalación de UCCS.

Conclusión

UCCS cuenta con controles documentados para proteger el acceso, mantener la integridad del inventario y gestionar los activos durante su ciclo de vida.

Sin embargo, existen aspectos que requieren mayor documentación, especialmente la aplicación de actualizaciones, la evidencia de reimagen y los mecanismos de respaldo y recuperación.

La información disponible permite realizar una evaluación documental preliminar, pero no confirmar la configuración técnica de la instalación institucional.
 
Referencias

- [Snipe-IT: Security](https://snipe-it.readme.io/docs/security)
- [Snipe-IT: Security Options](https://snipe-it.readme.io/docs/security-1)
- [CVE-2019-25264: Vulnerability details](https://cve.circl.lu/vuln/cve-2019-25264)
