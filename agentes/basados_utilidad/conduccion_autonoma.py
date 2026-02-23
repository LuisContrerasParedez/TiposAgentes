from agentes.base import Agente

class AgenteConduccionAutonoma(Agente):

    def __init__(self):
        super().__init__("Conducción Autónoma")
        self.distancia_frontal = None
        self.velocidad = None
        self.carril_libre = None
        self.nivel_trafico = None

    def percibir(self, distancia_frontal: float, velocidad: float, carril_libre: bool, nivel_trafico: int):
        self.distancia_frontal = distancia_frontal
        self.velocidad = velocidad
        self.carril_libre = carril_libre
        self.nivel_trafico = nivel_trafico

    def _riesgo_colision(self) -> float:
        if self.distancia_frontal <= 2:
            return 1.0
        riesgo = (self.velocidad / 120) * (1 / (self.distancia_frontal / 10))
        return min(max(riesgo, 0.0), 1.0)

    def _utilidad(self, accion: str) -> float:
        riesgo = self._riesgo_colision()

        seguridad = 1 - riesgo                  
        tiempo = 1 - (self.nivel_trafico / 10)  
        confort = 1.0                         

        if accion == "MANTENER":
            return (seguridad * 0.6) + (tiempo * 0.3) + (confort * 0.1)

        if accion == "CAMBIAR_CARRIL":
            if not self.carril_libre:
                return -1.0 
            return (seguridad * 0.5) + (tiempo * 0.45) + (confort * 0.05)

        if accion == "FRENAR":
            return (seguridad * 0.8) + (tiempo * 0.1) + (confort * -0.1)

        return float("-inf")

    def actuar(self):
        acciones = ["MANTENER", "CAMBIAR_CARRIL", "FRENAR"]
        utilidades = {a: self._utilidad(a) for a in acciones}
        mejor_accion = max(utilidades, key=utilidades.get)
        return mejor_accion, utilidades

    def reas(self):
        return {
            "Rendimiento": "Minimizar riesgo y optimizar tiempo de viaje",
            "Entorno": "Carretera con tráfico dinámico",
            "Actuadores": "Acelerador, frenos, dirección",
            "Sensores": "Radar/LiDAR, cámaras, velocidad, detección de carril y tráfico"
        }