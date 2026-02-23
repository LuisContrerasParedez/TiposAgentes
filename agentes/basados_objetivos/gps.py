from agentes.base import Agente
import heapq

class AgenteGPS(Agente):

    def __init__(self):
        super().__init__("Navegación GPS")
        self.mapa = {}
        self.origen = None
        self.destino = None
        self.ruta = []
        self.costo = None

    def percibir(self, mapa: dict, origen: str, destino: str):
        self.mapa = mapa
        self.origen = origen
        self.destino = destino

    def _dijkstra(self):
        pq = [(0, self.origen, [])]  
        visitado = set()

        while pq:
            costo, nodo, ruta = heapq.heappop(pq)

            if nodo in visitado:
                continue
            visitado.add(nodo)

            ruta = ruta + [nodo]

            if nodo == self.destino:
                return ruta, costo

            for vecino, peso in self.mapa.get(nodo, []):
                if vecino not in visitado:
                    heapq.heappush(pq, (costo + peso, vecino, ruta))

        return None, float("inf")

    def actuar(self):
        self.ruta, self.costo = self._dijkstra()
        if self.ruta is None:
            return "No existe ruta al destino"
        return {"ruta": self.ruta, "costo_total": self.costo}

    def reas(self):
        return {
            "Rendimiento": "Llegar al destino minimizando distancia/tiempo",
            "Entorno": "Red de caminos (mapa/grafo) con pesos",
            "Actuadores": "Indicaciones de ruta (girar, seguir, etc.)",
            "Sensores": "Ubicación GPS, mapa, tráfico"
        }