from agentes.base import Agente
from collections import deque

class AgentePrediccionClima(Agente):

    def __init__(self, ventana=4):
        super().__init__("Predicción del Clima")
        self.lectura_actual = {"temp": None, "humedad": None, "presion": None}
        self.historial_presion = deque(maxlen=ventana)

    def percibir(self, temperatura: float, humedad: float, presion: float):
        self.lectura_actual = {"temp": temperatura, "humedad": humedad, "presion": presion}
        self.historial_presion.append(presion)

    def _tendencia_presion(self):
        if len(self.historial_presion) < 2:
            return "estable"
        delta = self.historial_presion[-1] - self.historial_presion[0]
        if delta <= -2:
            return "bajando"
        elif delta >= 2:
            return "subiendo"
        return "estable"

    def actuar(self):
        humedad = self.lectura_actual["humedad"]
        presion = self.lectura_actual["presion"]
        tendencia = self._tendencia_presion()

        if humedad is None or presion is None:
            return "Sin datos suficientes"

        if humedad >= 80 and tendencia == "bajando":
            return "Probable lluvia"
        if humedad >= 70 and tendencia == "estable":
            return "Nublado"
        if humedad < 60 and tendencia == "subiendo":
            return "Soleado / mejorando"
        return "Clima variable"

    def reas(self):
        return {
            "Rendimiento": "Predecir condiciones climáticas para apoyar decisiones",
            "Entorno": "Sistema meteorológico local",
            "Actuadores": "Generación de alerta/predicción (texto o señal)",
            "Sensores": "Sensores de temperatura, humedad y presión"
        }