# Supersesión de la propuesta documental V1 — V2

La herramienta/documentación V1 fue instalada, pero su único comando ejecutado fue `-Mode Plan`. El checkout devolvió `FAILED_CLOSED_PREWRITE` por una referencia real desde el recibo histórico de instalación QImage Recovery V6 hacia `C11E_CURRENT_AUTHORITY_20261124_V228.md`.

**Consecuencia:** ningún documento fue movido por V1. No ejecutar su modo Apply.

V2 corrige el allowlist de forma explícita:

- V1: 187 candidatos.
- V2: 186 candidatos aprobados para evaluación, sin asumir que todos pasarán el nuevo escaneo.
- V228: 1 documento retenido en su ubicación original y registrado en el registro de retenciones.

La validación de referencias no se desactiva. V2 escanea todas las coincidencias en las extensiones de texto admitidas, incluyendo candidatos entre sí (excepto una mención del nombre del propio archivo dentro de sí mismo), receipts largos y artefactos. Las excepciones de inventario se limitan a manifests/mapas/catálogos generados que enumeran los propios nombres por diseño.

El Plan V2 debe ejecutarse de nuevo sobre el checkout vivo. Si revela otra referencia, se conserva su destino original y se emite una nueva revisión del manifiesto; no se fuerza el Apply.
