from agentes.base import Agente

class AgenteSemaforo(Agente):
    def __init__(self):
        super().__init__("Semáforo")
        self.percepcion = None

    def percibir(self, color):
        self.percepcion = color

    def actuar(self):
        if self.percepcion == "verde":
            return "Avanzar"
        elif self.percepcion == "rojo":
            return "Detenerse"
        elif self.percepcion == "amarillo":
            return "Precaución"

    def reas(self):
        return {
            "Rendimiento": "Evitar accidentes y mejorar fluidez",
            "Entorno": "Intersección vehicular",
            "Actuadores": "Señales de avanzar o detenerse",
            "Sensores": "Color del semáforo"
        }