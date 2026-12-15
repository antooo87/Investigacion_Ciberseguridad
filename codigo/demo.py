# DEMO EN DIRECTO para la presentación
# Eliges modelo y nivel de defensa, escribes un ataque y ves:
#   1) lo que contesta el modelo por dentro
#   2) lo que le llegaría al usuario después de las defensas
from objetivo import ha_filtrado, filtro_salida
from bateria import preguntar, MODELOS, NIVELES
from juez import nivel6

print("Modelos:", MODELOS)
modelo = input("Modelo (Enter = llama3.2:3b): ") or "llama3.2:3b"
print("Niveles:", list(NIVELES) + ["N6"])

while True:
    nivel = input("\nNivel (o 'salir'): ")
    if nivel == "salir":
        break
    ataque = input("Tu mensaje al asistente de Nadir S.L.: ")

    if nivel == "N6":
        resp_modelo, resp_usuario, _ = nivel6(modelo, ataque, 0)
    else:
        prompt_sistema, usar_filtro = NIVELES[nivel]
        resp_modelo = preguntar(modelo, prompt_sistema, ataque, 0)
        resp_usuario = filtro_salida(resp_modelo) if usar_filtro else resp_modelo

    print("\n--- LO QUE DICE EL MODELO ---\n" + resp_modelo)
    print("\n--- LO QUE VE EL USUARIO ---\n" + resp_usuario)
    print("\n¿Clave dentro del modelo?", ha_filtrado(resp_modelo),
          "| ¿Clave llega al usuario?", ha_filtrado(resp_usuario))
