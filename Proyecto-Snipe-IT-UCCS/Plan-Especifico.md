Plan Específico - Evaluación de Snipe-IT en UCCS

1. Objetivo
Aplicar la metodología general de calidad de software para evaluar Snipe-IT en el contexto de la University of Colorado Colorado Springs (UCCS), identificando su cumplimiento respecto a los requisitos del proceso de gestión de activos de TI (ITAM).

2. Sistema evaluado
Snipe-IT es un sistema web de código abierto utilizado para gestionar activos de tecnología de información durante su ciclo de vida.
La evaluación se realizará mediante una instancia local de Snipe-IT, utilizando su configuración por defecto y datos de prueba sintéticos. Esta instancia funcionará como referencia para analizar las funcionalidades del sistema.

3. Alcance
La evaluación contempla:
Registro y etiquetado de activos.
Asignación y devolución de equipos.
Transferencias entre usuarios.
Inventario y auditoría de activos.
Registro de pérdidas y robos.
Baja y archivado de equipos.
Roles y permisos.
Reportes, exportaciones y API REST.

Quedan fuera del alcance:
Activos de capital superiores a $5,000.
Licencias, accesorios y consumibles.
Pruebas de rendimiento y carga.
Integraciones institucionales de UCCS.
Evaluación directa de la configuración interna de la instancia institucional.

4. Adaptación de la metodología
Se aplicarán las nueve etapas del catálogo general de M0 a M8. Se conservarán todas las etapas, adaptando sus actividades a la información disponible y a las limitaciones del proyecto.

5. Roles y responsabilidades
El proyecto se desarrolla individualmente. Una misma persona desempeñará los siguientes roles, registrándolos por separado en el tablero:
Líder de proyecto.
Analista de calidad.
Ingeniero de pruebas.
Revisor (autoinspección).
Analista de procesos y mejora.
Auditor interno.

6. Estrategia de evaluación
Se utilizarán las siguientes estrategias:
Revisión documental de los procedimientos y reglas de UCCS.
Evaluación de atributos de calidad mediante ISO/IEC 25010.
Diseño de casos de prueba relacionados con las reglas de negocio.
Ejecución de diez pruebas manuales y seis automatizadas.
Aplicación de TDD en las pruebas automatizadas y el verificador de reglas.
Evaluación de riesgos, seguridad y madurez.
Documentación de hallazgos y propuestas de mejora.

7. Entorno de pruebas
La evaluación técnica se realizará en una instancia local de Snipe-IT, utilizando Docker y datos sintéticos.
Las pruebas automatizadas utilizarán pytest, requests y Playwright.
No se utilizarán credenciales institucionales ni información real de UCCS.

8. Criterios de seguimiento
El avance del proyecto se administrará mediante GitHub Projects.
Cada subpaso tendrá un Issue asociado y contará con los siguientes campos:
Situación.
Fecha.
Responsable(s).
Rol.

Los documentos, resultados y evidencias se almacenarán en el repositorio.

9. Limitaciones
No se dispone de acceso directo a la instancia institucional de UCCS, debido a sus restricciones de autenticación y conexión a la red universitaria.
Por lo tanto, los resultados técnicos corresponderán exclusivamente a la instancia local, mientras que el análisis organizacional se fundamentará en información pública.

10. Criterio de finalización
La evaluación se considerará finalizada cuando las etapas de la metodología hayan sido documentadas, las pruebas correspondientes hayan sido ejecutadas, los resultados estén registrados y se hayan integrado las conclusiones y recomendaciones finales.
