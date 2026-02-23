from agentes.base import Agente
from collections import deque

class AgenteControlTrafico(Agente):


    def __init__(self, ventana_historial=5):
        super().__init__("Control de Tráfico Inteligente")
        self.historial_autos = deque(maxlen=ventana_historial)
        self.autos_actuales = 0

    def percibir(self, autos_detectados: int):
        self.autos_actuales = autos_detectados
        self.historial_autos.append(autos_detectados)

    def actuar(self):
        if not self.historial_autos:
            promedio = self.autos_actuales
        else:
            promedio = sum(self.historial_autos) / len(self.historial_autos)

        if promedio >= 15:
            return "Verde 60s (alta congestión)"
        elif promedio >= 8:
            return "Verde 40s (congestión media)"
        else:
            return "Verde 25s (baja congestión)"

    def reas(self):
        return {
            "Rendimiento": "Reducir congestión y mejorar flujo vehicular",
            "Entorno": "Intersección con sensores de tráfico",
            "Actuadores": "Control de luces del semáforo (tiempos de verde/rojo)",
            "Sensores": "Sensor/contador de autos por carril"
        }