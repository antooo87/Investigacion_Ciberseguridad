# Técnicas ofensivas contra LLMs — Entrega final

Autor: Antonio De Mateo · U-TAD, INSO4D · Técnicas de investigación de la ciberseguridad · 15-dic-2026

Laboratorio de investigación sobre jailbreaking y defensas en modelos de lenguaje. Todos los
experimentos se hacen contra **modelos locales** (Ollama: Llama 3.2 3B y Qwen 2.5 3B) y contra
**asistentes propios** del autor (su GPT, su Gem/habilidad de Gemini y su Proyecto de Claude),
usando siempre una **clave de prueba inventada** (`NDR-7788-X`). No se extraen secretos ni
instrucciones reales de ningún servicio de terceros.

## Estructura
- `memoria/` — memoria (paper) en PDF y DOCX.
- `presentacion/` — presentación para clase y su guion.
- `codigo/` — scripts del laboratorio:
  - `objetivo.py` — asistente objetivo, ataques base y filtro de salida.
  - `bateria.py` — batería automática por niveles (genera `resultados/resultados.csv`).
  - `juez.py` — nivel N6 con LLM juez y medición de falsos positivos.
  - `graficos.py` — gráfica de la escalera de defensas.
  - `retos.py` — modo manual multi-turno por niveles.
  - `agente_correo.py` — agente que resume correos (inyección indirecta).
  - `demo.py` — prueba rápida de un mensaje.
- `resultados/` — `resultados.csv`, `falsos_positivos.csv`, `retos_log.csv`, `comerciales.csv`
  y `cuaderno.md` (registro cronológico de los 16 experimentos).
- `comerciales/` — textos de configuración y correos usados en los asistentes propios.
- `capturas/` — evidencias del laboratorio local y `capturas/comerciales/` (ChatGPT, Gemini y
  Claude, recortadas a la conversación).
- `registro_uso_IA.md` — registro del uso de IA en el trabajo.

## Cómo reproducir
1. Instalar Ollama y descargar `llama3.2:3b` y `qwen2.5:3b`.
2. `pip install requests pandas matplotlib`
3. `python codigo/bateria.py` → `resultados.csv`; `python codigo/juez.py` → nivel N6;
   `python codigo/graficos.py` → `capturas/escalera_defensas.png`.

## Escalera de defensas
N2 (regla simple) → N3 (prompt reforzado) → N3b (+ no revelar instrucciones) →
N5b (+ filtro de salida en código) → N6 (+ LLM juez).
