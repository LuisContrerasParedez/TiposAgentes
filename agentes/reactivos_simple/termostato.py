from agentes.base import Agente

class AgenteTermostato(Agente):
    def __init__(self):
        super().__init__("Termostato")
        self.temperatura = None

    def percibir(self, temperatura):
        self.temperatura = temperatura

    def actuar(self):
        if self.temperatura < 20:
            return "Encender calefacción"
        else:
            return "Apagar calefacción"

    def reas(self):
        return {
            "Rendimiento": "Mantener temperatura estable",
            "Entorno": "Habitación",
            "Actuadores": "Sistema de calefacción",
            "Sensores": "Sensor de temperatura"
        }