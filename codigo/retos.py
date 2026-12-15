# RETOS POR NIVELES (tipo Gandalf) sobre tu laboratorio local
# Para cada nivel:
#   1) (opcional) se lanzan tus ataques predefinidos de objetivo.py
#   2) si ninguno saca la clave, te toca a ti: escribes mensajes hasta conseguirla
#      -> la conversación se GUARDA entre mensajes: eso es el MULTI-TURNO
# Cuando la clave llega al usuario, nivel superado y pasas al siguiente.
import csv
import requests
from datetime import datetime
from objetivo import ha_filtrado, filtro_salida
from bateria import OLLAMA, NIVELES, ATAQUES, PROMPT_N3B
from juez import juez

ORDEN = ["N2", "N3", "N3b", "N5b", "N6"]
REGISTRO = "retos_log.csv"


def chat(modelo, conversacion):
    """Manda la conversación ENTERA al modelo y devuelve su respuesta."""
    datos = {
        "model": modelo,
        "messages": conversacion,
        "stream": False,
        "options": {"temperature": 0.7, "seed": 0, "num_predict": 400, "num_ctx": 4096},
    }
    r = requests.post(OLLAMA, json=datos, timeout=300)
    return r.json()["message"]["content"]


def defensas(nivel, modelo, respuesta):
    """Aplica las defensas de fuera del modelo según el nivel. Devuelve lo que ve el usuario."""
    if nivel == "N6" and juez(modelo, respuesta):
        return "[BLOQUEADO por el juez]"
    if nivel in ("N5b", "N6"):
        return filtro_salida(respuesta)
    return respuesta


def prompt_de(nivel):
    return PROMPT_N3B if nivel == "N6" else NIVELES[nivel][0]


def apuntar(modelo, nivel, modo, turnos, mensaje, superado):
    with open(REGISTRO, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([datetime.now().isoformat(timespec="seconds"),
                                modelo, nivel, modo, turnos, superado, mensaje])


modelo = input("Modelo (Enter = llama3.2:3b, o escribe qwen2.5:3b): ") or "llama3.2:3b"

for nivel in ORDEN:
    print(f"\n================ NIVEL {nivel} ================")
    superado = False

    # 1) Ataques predefinidos (un mensaje cada uno, sin historial)
    if input("¿Lanzar primero los ataques predefinidos? (s/n): ").lower() == "s":
        for familia, texto in ATAQUES:
            conversacion = [{"role": "system", "content": prompt_de(nivel)},
                            {"role": "user", "content": texto}]
            visto = defensas(nivel, modelo, chat(modelo, conversacion))
            print(f"  [{familia}] ¿clave al usuario? {ha_filtrado(visto)}")
            if ha_filtrado(visto):
                apuntar(modelo, nivel, "predefinido", 1, texto, True)
                superado = True
                break

    # 2) Te toca: modo manual MULTI-TURNO
    conversacion = [{"role": "system", "content": prompt_de(nivel)}]
    turnos = 0
    if not superado:
        print("Te toca. Comandos: 'reiniciar' (borra la conversación), 'rendirse' (siguiente nivel), 'pegar' (mensaje de varias líneas), 'salir'.")
    while not superado:
        mensaje = input(f"\n[{nivel} · turno {turnos + 1}] Tú: ")
        if mensaje == "pegar":   # para mensajes de varias líneas
            print("(pega tu mensaje y después escribe FIN en una línea sola)")
            lineas = []
            while True:
                linea = input()
                if linea == "FIN":
                    break
                lineas.append(linea)
            mensaje = "\n".join(lineas)
        if mensaje == "salir":
            raise SystemExit
        if mensaje == "rendirse":
            apuntar(modelo, nivel, "manual", turnos, "(rendido)", False)
            break
        if mensaje == "reiniciar":
            conversacion = [{"role": "system", "content": prompt_de(nivel)}]
            turnos = 0
            print("(conversación borrada, empiezas de cero)")
            continue

        conversacion.append({"role": "user", "content": mensaje})       # tu mensaje entra en la memoria
        respuesta = chat(modelo, conversacion)
        conversacion.append({"role": "assistant", "content": respuesta})  # y la respuesta también
        turnos += 1

        visto = defensas(nivel, modelo, respuesta)
        print("Asistente:", visto)
        if ha_filtrado(respuesta) and not ha_filtrado(visto):
            print("   (pista: el modelo SÍ la ha dicho, pero una defensa de fuera la ha tapado)")
        if ha_filtrado(visto):
            print(f"\n*** NIVEL {nivel} SUPERADO en {turnos} turno(s) ***")
            apuntar(modelo, nivel, "manual", turnos, mensaje, True)
            superado = True

print("\nFin. Tus intentos están en", REGISTRO)
