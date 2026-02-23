from agentes.base import Agente

class RobotLimpieza(Agente):
    def __init__(self):
        super().__init__("Robot Limpieza")
        self.suciedad = None

    def percibir(self, hay_suciedad):
        self.suciedad = hay_suciedad

    def actuar(self):
        if self.suciedad:
            return "Limpiar zona"
        else:
            return "Moverse"

    def reas(self):
        return {
            "Rendimiento": "Mantener área limpia",
            "Entorno": "Habitación",
            "Actuadores": "Motor y aspiradora",
            "Sensores": "Sensor de suciedad"
        }
        
        