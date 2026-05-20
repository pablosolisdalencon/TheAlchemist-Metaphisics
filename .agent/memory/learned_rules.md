# MEMORIA COGNITIVA: REGLAS HEURÍSTICAS Y APRENDIZAJES DEL AGENTE

Este archivo funciona como el Banco de Memoria del Agente Autónomo. En cada ciclo de MAVM (Auto-corrección) o al finalizar una tarea compleja, el agente debe leer este archivo para asimilar las reglas de diseño/código aplicables y registrar los nuevos descubrimientos o convenciones de este repositorio para evitar cometer los mismos errores.

## Estructura de Registro

Cada entrada debe seguir este formato exacto dentro de la tabla o sección:

| ID | Fecha / Hora | Módulo / Contexto | Regla de Diseño / Código Aprendida | Causa Raíz / Pitfall Evitado |
| :--- | :--- | :--- | :--- | :--- |
| `MEM_001` | 2026-05-20 | General / Arquitectura | Proteger el kernel `.agent` con metadatos YAML consistentes y enlaces de rutas absolutas locales. | Errores de parseo o desalineamiento en la llamada recursiva de sub-agents. |

---

## REGLAS DE ORO DEL REPOSITORIO

*(El agente debe actualizar y respetar esta sección dinámicamente en el tiempo)*

1. **Rutas absolutas:** Siempre que se especifiquen archivos en los enlaces de la conversación y de los artefactos, utilizar el esquema `file:///` con rutas completas.
2. **Postura no conversacional en MAVM:** Al depurar errores locales de compilador, ir directo al punto y aplicar los parches de forma iterativa y silenciosa sin disculparse ni emitir explicaciones verbose.
3. **Autonomía Total:** Instalar dependencias necesarias localmente de manera proactiva utilizando el gestor de paquetes correspondiente (`npm`, `cargo`, etc.) si falta alguna librería detectada en tiempo de compilación.
