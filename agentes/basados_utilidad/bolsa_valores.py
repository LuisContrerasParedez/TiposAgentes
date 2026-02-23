from agentes.base import Agente

class AgenteBolsaValores(Agente):

    def __init__(self):
        super().__init__("Bolsa de Valores")
        self.precio_actual = None
        self.prediccion_retorno = None
        self.riesgo = None
        self.costo = None
        self.ultimo_precio = None
        self.ultima_accion = None

    def percibir(self, precio_actual: float, prediccion_retorno: float, riesgo: float, costo_transaccion: float):
        self.precio_actual = precio_actual
        self.prediccion_retorno = prediccion_retorno  
        self.riesgo = riesgo  
        self.costo = costo_transaccion

    def _utilidad(self, accion: str) -> float:
        ganancia = self.precio_actual * self.prediccion_retorno
        penalizacion_riesgo = self.precio_actual * (self.riesgo * 0.03)  

        if accion == "COMPRAR":
            return ganancia - penalizacion_riesgo - self.costo
        elif accion == "VENDER":
            return (-ganancia) - (penalizacion_riesgo * 0.5) - self.costo
        elif accion == "MANTENER":
            return (ganancia * 0.3) - (penalizacion_riesgo * 0.7)
        return float("-inf")

    def actuar(self):
        acciones = ["COMPRAR", "VENDER", "MANTENER"]
        utilidades = {a: self._utilidad(a) for a in acciones}

        mejor_accion = max(utilidades, key=utilidades.get)

        self.ultima_accion = mejor_accion
        self.ultimo_precio = self.precio_actual

        return mejor_accion, utilidades

    def reas(self):
        return {
            "Rendimiento": "Maximizar ganancias y controlar riesgo",
            "Entorno": "Mercado bursátil con variaciones de precio",
            "Actuadores": "Ordenes: comprar/vender/mantener",
            "Sensores": "Precio actual, indicadores, predicciones y medidas de riesgo"
        }