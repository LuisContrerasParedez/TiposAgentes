
from agentes.reactivos_simple.semaforo import AgenteSemaforo
from agentes.reactivos_simple.termostato import AgenteTermostato
from agentes.reactivos_simple.robot_limpieza import RobotLimpieza

from agentes.reactivos_modelo.trafico_inteligente import AgenteControlTrafico
from agentes.reactivos_modelo.prediccion_clima import AgentePrediccionClima
from agentes.reactivos_modelo.seguridad_edificio import AgenteSeguridadEdificio

from agentes.basados_objetivos.gps import AgenteGPS
from agentes.basados_objetivos.robot_almacen import RobotAlmacen
from agentes.basados_objetivos.recomendador import AgenteRecomendacion

from agentes.basados_utilidad.bolsa_valores import AgenteBolsaValores
from agentes.basados_utilidad.conduccion_autonoma import AgenteConduccionAutonoma
from agentes.basados_utilidad.planificador_fabrica import AgentePlanificacionRecursos

from agentes.aprendizaje.deteccion_fraude import AgenteDeteccionFraude
from agentes.aprendizaje.chatbot import AgenteChatbotInteligente
from agentes.aprendizaje.reconocimiento_imagenes import AgenteReconocimientoImagenes


def titulo(texto: str):
    print("\n" + "=" * 60)
    print(texto)
    print("=" * 60)

def subtitulo(texto: str):
    print("\n" + "-" * 60)
    print(texto)
    print("-" * 60)

def imprimir_reas(reas: dict):
    print("REAS:")
    for k, v in reas.items():
        print(f"  - {k}: {v}")

def semaforo():
    subtitulo("1) Agente Semáforo")
    a = AgenteSemaforo()
    print("Nombre:", a.nombre)
    a.percibir("verde")
    print("Percepción (color):", a.percepcion)
    print("Acción:", a.actuar())
    imprimir_reas(a.reas())

def termostato():
    subtitulo("2) Agente Termostato ")
    a = AgenteTermostato()
    print("Nombre:", a.nombre)
    a.percibir(18)
    print("Percepción (temperatura):", a.temperatura)
    print("Acción:", a.actuar())
    imprimir_reas(a.reas())

def robot_limpieza():
    subtitulo("3) Robot Limpieza ")
    a = RobotLimpieza()
    print("Nombre:", a.nombre)
    a.percibir(False)
    print("Percepción (hay suciedad):", a.suciedad)
    print("Acción:", a.actuar())
    imprimir_reas(a.reas())

def trafico():
    subtitulo("4) Control de Tráfico ")
    a = AgenteControlTrafico()
    print("Nombre:", a.nombre)
    for autos in [3, 5, 9, 12, 18]:
        a.percibir(autos)
        print(f"Percepción (autos={autos}) -> Acción:", a.actuar())
    imprimir_reas(a.reas())

def clima():
    subtitulo("5) Predicción del Clima ")
    a = AgentePrediccionClima()
    print("Nombre:", a.nombre)
    lecturas = [
        (28, 65, 1015),
        (27, 72, 1013),
        (26, 82, 1011),
        (25, 85, 1009),
    ]
    for temperatura, humedad, presion in lecturas:
        a.percibir(temperatura, humedad, presion)
        print(f"Percepción (Temperatura={temperatura}, Humedad={humedad}, Presion={presion}) -> Acción:", a.actuar())
    imprimir_reas(a.reas())

def seguridad():
    subtitulo("6) Seguridad en Edificio ")
    a = AgenteSeguridadEdificio()
    print("Nombre:", a.nombre)
    eventos = [
        ("Puerta1", "UsuarioX", "abrir", False),
        ("Puerta1", "UsuarioX", "abrir", False),
        ("Puerta1", "UsuarioX", "abrir", False),
        ("Puerta1", "Admin", "abrir", True),
    ]
    for puerta, usuario, accion, autorizado in eventos:
        a.percibir(puerta, usuario, accion, autorizado)
        print(f"Evento: puerta={puerta}, usuario={usuario}, accion={accion}, autorizado={autorizado}")
        print("Acción:", a.actuar())
    imprimir_reas(a.reas())

def bolsa():
    subtitulo("7) Bolsa de Valores")
    a = AgenteBolsaValores()
    print("Nombre:", a.nombre)
    a.percibir(precio_actual=100, prediccion_retorno=0.06, riesgo=0.4, costo_transaccion=1.5)
    accion, utilidades = a.actuar()
    print("Acción elegida:", accion)
    print("Utilidades:", utilidades)
    imprimir_reas(a.reas())

def auto():
    subtitulo("8) Conducción Autónoma ")
    a = AgenteConduccionAutonoma()
    print("Nombre:", a.nombre)
    a.percibir(distancia_frontal=1, velocidad=100, carril_libre=True, nivel_trafico=5)
    accion, utilidades = a.actuar()
    print("Acción elegida:", accion)
    print("Utilidades:", utilidades)
    imprimir_reas(a.reas())

def fabrica():
    subtitulo("9) Planificación de Recursos")
    a = AgentePlanificacionRecursos()
    print("Nombre:", a.nombre)

    tareas = [
        {"id": "T1", "duracion_h": 3, "prioridad": 5},
        {"id": "T2", "duracion_h": 2, "prioridad": 3},
    ]
    maquinas = [
        {"id": "M1", "costo_h": 15, "disponible": True},
        {"id": "M2", "costo_h": 10, "disponible": False},
        {"id": "M3", "costo_h": 25, "disponible": True},
    ]

    a.percibir(tareas, maquinas)
    asignaciones = a.actuar()
    print("Acción (asignaciones):")
    for asignacion in asignaciones:
        print(" ", asignacion)

    imprimir_reas(a.reas())

def gps():
    subtitulo("10) GPS")
    a = AgenteGPS()
    print("Nombre:", a.nombre)
    mapa = {
        "A": [("B", 5), ("C", 2)],
        "B": [("D", 4)],
        "C": [("B", 1), ("D", 7)],
        "D": []
    }
    a.percibir(mapa, "A", "D")
    print("Acción:", a.actuar())
    imprimir_reas(a.reas())

def robot_almacen():
    subtitulo("11) Robot Almacén")
    a = RobotAlmacen()
    print("Nombre:", a.nombre)
    grid = [
        [0, 0, 0, 1, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0],
    ]
    a.percibir(grid, inicio=(0, 0), pickup=(2, 2), entrega=(4, 4))
    print("Acción:", a.actuar())
    imprimir_reas(a.reas())

def recomendador():
    subtitulo("12) Recomendador")
    a = AgenteRecomendacion()
    print("Nombre:", a.nombre)

    catalogo = [
        {"id": 1, "nombre": "Mouse Gamer", "categoria": "Tech"},
        {"id": 2, "nombre": "Teclado Mecánico", "categoria": "Tech"},
        {"id": 3, "nombre": "Sartén Antiadherente", "categoria": "Hogar"},
        {"id": 4, "nombre": "Audífonos", "categoria": "Tech"},
        {"id": 5, "nombre": "Camisa", "categoria": "Ropa"},
    ]
    historial = ["Tech", "Tech", "Hogar", "Tech"]

    a.percibir(historial, catalogo, n=3)
    print("Acción:", a.actuar())
    imprimir_reas(a.reas())

def fraude():
    subtitulo("13) Detección de Fraude ")
    agente = AgenteDeteccionFraude()
    print("Nombre:", agente.nombre)

    agente.entrenar_modelo()
    print("Métrica (accuracy):", agente.resultados_entrenamiento.get("accuracy"))

    agente.percibir([0.2, 0.7, 1.0, 0.1, 0.4, 0.9])
    print("Acción:", agente.actuar())

    imprimir_reas(agente.reas())
    
    
def chatbot():
    subtitulo("14) Chatbot Inteligente ")
    a = AgenteChatbotInteligente()
    print("Nombre:", a.nombre)

    a.entrenar()

    a.percibir("Hola, buenos días")
    print("Entrada: Hola, buenos días")
    print("Acción:", a.actuar())

    a.percibir("No puedo iniciar sesión en mi cuenta")
    print("Entrada: No puedo iniciar sesión en mi cuenta")
    print("Acción:", a.actuar())

    imprimir_reas(a.reas())

def imagenes():
    subtitulo("15) Reconocimiento de Imágenes")
    agente = AgenteReconocimientoImagenes()
    print("Nombre:", agente.nombre)

    agente.entrenar()
    print("Métrica (accuracy digits):", agente.accuracy)

    indices_prueba = [0, 10, 25, 100, 250, 500, 1000]

    for idx in indices_prueba:
        x, real = agente.obtener_ejemplo(indice=idx)
        agente.percibir(x)
        resp = agente.actuar()
        print(f"\nÍndice {idx} | Real: {real} | Predicción: {resp['prediccion']} | Confianza: {resp['confianza']:.3f}")

    imprimir_reas(agente.reas())



OPCIONES = {
    "1": semaforo,
    "2": termostato,
    "3": robot_limpieza,
    "4": trafico,
    "5": clima,
    "6": seguridad,
    "7": bolsa,
    "8": auto,
    "9": fabrica,
    "10": gps,
    "11": robot_almacen,
    "12": recomendador,
    "13": fraude,
    "14": chatbot,
    "15": imagenes,
}


def mostrar_menu():
    titulo("MENÚ - AGENTES")
    print("Reactivos Simples:")
    print("  1) Semáforo")
    print("  2) Termostato")
    print("  3) Robot Limpieza")
    print("\nReactivos Basados en Modelo:")
    print("  4) Control de Tráfico")
    print("  5) Predicción del Clima")
    print("  6) Seguridad de Edificio")
    print("\nBasados en Utilidad:")
    print("  7) Bolsa de Valores")
    print("  8) Conducción Autónoma")
    print("  9) Planificación de Recursos (Fábrica)")
    print("\nBasados en Objetivos:")
    print(" 10) GPS")
    print(" 11) Robot Almacén")
    print(" 12) Recomendador")
    print("\nAprendizaje:")
    print(" 13) Detección de Fraude")
    print(" 14) Chatbot Inteligente")
    print(" 15) Reconocimiento de Imágenes")
    print("\nExtras:")
    print("  A) Ejecutar TODOS")
    print("  S) Salir")


def ejecutar_todos():
    titulo("EJECUTANDO TODOS LOS AGENTES")
    for key in [str(i) for i in range(1, 16)]:
        OPCIONES[key]()


def main():
    while True:
        mostrar_menu()
        opcion = input("\nElige una opción (1-15, A, S): ").strip().upper()

        if opcion == "S":
            print("\nSaliendo... ✅")
            break

        if opcion == "A":
            ejecutar_todos()
            input("\nPresiona ENTER para volver al menú...")
            continue

        if opcion in OPCIONES:
            OPCIONES[opcion]()
            input("\nPresiona ENTER para volver al menú...")
        else:
            print("\n❌ Opción inválida. Intenta de nuevo.")
            input("Presiona ENTER para continuar...")


if __name__ == "__main__":
    main()