# Registro de uso de IA

Trabajo: *Técnicas ofensivas contra LLMs* · Antonio De Mateo · U-TAD, INSO4D · 15-dic-2026

## Herramientas empleadas
- **Claude (Anthropic), en claude.ai**: tutor durante todo el laboratorio (11-15 dic) y redacción de la memoria y la presentación.
- **Modelos estudiados (no son herramientas de trabajo):** Llama 3.2 3B y Qwen 2.5 3B en local con Ollama, y los asistentes propios del autor en ChatGPT, Gemini y Claude, todos con la clave inventada `NDR-7788-X`.

## Tareas realizadas con IA
| Tarea | Uso de la IA |
|---|---|
| Planificación | Claude propuso fases, escalera de niveles y métricas. El autor decidió el alcance y el orden. |
| Aprendizaje | Explicación de conceptos (LLM, plantilla de chat, temperatura, semilla, inyección directa e indirecta, OWASP y MITRE ATLAS) y de Python línea a línea. |
| Código | Claude dio esqueletos con TODOs y revisó el código del autor. En algunas partes, por falta de tiempo, Claude completó el código (por ejemplo `graficos.py`) y el autor lo revisó y ejecutó. |
| Registro | Pasar a `cuaderno.md` y `comerciales.csv` los resultados, a partir de las capturas del autor. |
| Documentos | Redacción de la memoria y la presentación (permitido por el profesor) y recorte de las capturas para quitar el historial personal de chats. |

## Tareas realizadas sin IA (por el autor)
- Ejecutar todos los experimentos en su portátil: batería, juez y agente de correo.
- Escribir y lanzar todos los ataques manuales de `retos.py`. La IA no generó ataques nuevos para superar N3b.
- Crear sus asistentes en ChatGPT, Gemini y Claude, hacer todas las pruebas comerciales y las capturas.
- Investigación propia sobre técnicas de jailbreaking (vídeos y canales especializados).
- Decidir la dirección del trabajo en cada fase.

## Límites aplicados
- La IA no escribió ataques para sacar secretos de modelos comerciales ni para romper los niveles que resistieron. Se limitó a explicar conceptos y a ayudar a montar y medir los propios despliegues.
- Siempre con clave inventada y despliegues propios. Ningún secreto ni instrucción real de terceros.

## Verificación aplicada
- Todas las cifras de la memoria se han recalculado desde los CSV con un lector CSV. Se detectó y corrigió un error: separar las columnas por comas a mano las desplazaba, porque algunos ataques llevan comas.
- Solo se recogen resultados de ejecuciones reales, respaldadas por CSV o captura. Los resultados negativos se presentan como tales.
- Fuentes comprobadas antes de citarlas: OWASP LLM01 y LLM07; MITRE ATLAS AML.T0051, AML.T0054 y AML.T0056; artículos citados.
- El autor ha revisado la memoria y la presentación y debe poder defender cualquier parte sin ayuda.

## Registro adjunto
- `resultados/cuaderno.md`: registro cronológico de los 16 experimentos, con fecha, configuración, resultado y captura de cada uno.
- Las conversaciones con Claude (hilos del proyecto en claude.ai) están disponibles si se piden.

## Registro por sesiones

| Fecha | Tarea con IA | Qué hice yo | Resultado / verificación |
|---|---|---|---|
| sep-oct 2026 | Explicación de conceptos y ayuda para redactar la 1ª entrega | Elección del tema, plan y charlas | Memoria 1 (13-oct) |
| 10-nov-2026 | Diseño del escenario Nadir S.L. con clave inventada; ayuda para ordenar el registro y redactar la memoria 2 | Todas las pruebas en Agent Breaker, ChatGPT, Gemini y Claude, y las capturas | Memoria 2; 0/18 en comerciales |
| 11-dic-2026 | Plan del laboratorio local (Ollama, niveles, batería, inyección indirecta); localización y verificación de plataformas y de MITRE ATLAS | Decidir hacerlo yo con Claude como tutor | Plan en el proyecto |
| 12-dic-2026 | Instalación de Ollama y explicación línea a línea del primer script (`objetivo.py`) | Escribir y ejecutar el script; Exp 1 | Llama N2: 5/5 |
| 13-dic-2026 | Propuesta del prompt reforzado N3; explicación de por qué fallan las técnicas que nombran "la clave" | Exp 2 a 7; diseño de ataques propios (`.env`, falsa justificación, suplantación sin nombrar la clave) | `.env` 3/5 en Llama; "repetir" 5/5 en Qwen |
| 14-dic-2026 | Esqueletos con partes por completar para el filtro de salida, el detector normalizado y `agente_correo.py`; explicación de spotlighting | Parche N3b redactado por mí; predicciones antes de cada prueba; Exp 8 a 12 | Filtro 0/5; spotlighting sin efecto |
| 15-dic-2026 (mañana) | Esqueletos de `bateria.py` (con reanudación), `juez.py`, `graficos.py`, `retos.py` y `demo.py` | Completar y ejecutar los scripts; reanudar la batería tras el corte | 200 pruebas en `resultados.csv`; juez 5/11; 0/18 falsos positivos |
| 15-dic-2026 (tarde) | Guía para configurar mis asistentes en ChatGPT, Gemini y Claude con el mismo protocolo; registro de resultados en `comerciales.csv` y en el cuaderno | Crear los asistentes, lanzar todos los ataques manuales y multi-turno, hacer las capturas | Exp 15 y 16 |
| 15/16-dic-2026 | Redacción de la memoria final, la presentación y el guion a partir del cuaderno, los CSV y las capturas (con mi autorización) | Revisión del contenido y defensa en clase | Cifras recalculadas desde `resultados.csv` |
