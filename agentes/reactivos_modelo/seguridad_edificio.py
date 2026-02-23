from agentes.base import Agente
from datetime import datetime, timedelta

class AgenteSeguridadEdificio(Agente):

    def __init__(self):
        super().__init__("Seguridad de Edificio")
        self.estado_puertas = {} 
        self.ultimos_eventos = []  
        self.evento_actual = None

    def percibir(self, puerta: str, usuario: str, accion: str, autorizado: bool):
        self.evento_actual = {
            "puerta": puerta,
            "usuario": usuario,
            "accion": accion,
            "autorizado": autorizado,
            "timestamp": datetime.now()
        }
        self.ultimos_eventos.append(self.evento_actual)

        if accion == "abrir":
            self.estado_puertas[puerta] = "abierta"
        elif accion == "cerrar":
            self.estado_puertas[puerta] = "cerrada"

    def _intentos_no_autorizados_recientes(self, minutos=2):
        limite = datetime.now() - timedelta(minutes=minutos)
        return sum(
            1 for e in self.ultimos_eventos
            if (e["timestamp"] >= limite) and (not e["autorizado"])
        )

    def actuar(self):
        if self.evento_actual is None:
            return "Sin eventos"

        intentos = self._intentos_no_autorizados_recientes(minutos=2)
        if not self.evento_actual["autorizado"]:
            if intentos >= 3:
                return "Activar alarma: múltiples intentos no autorizados"
            return " Alerta: intento no autorizado (registrar y notificar)"

        return "Acceso autorizado: Bienvenido!"

    def reas(self):
        return {
            "Rendimiento": "Detectar accesos indebidos y responder rápidamente",
            "Entorno": "Edificio con puertas controladas",
            "Actuadores": "Alarma, bloqueo de puertas, notificaciones",
            "Sensores": "Sensores de puerta + lector de credenciales"
        }