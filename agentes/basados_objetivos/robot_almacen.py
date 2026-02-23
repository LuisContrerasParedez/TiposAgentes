from agentes.base import Agente
from collections import deque

class RobotAlmacen(Agente):

    def __init__(self):
        super().__init__("Robot de Almacén")
        self.grid = None
        self.inicio = None
        self.pickup = None
        self.entrega = None

    def percibir(self, grid, inicio, pickup, entrega):
        self.grid = grid
        self.inicio = inicio
        self.pickup = pickup
        self.entrega = entrega

    def _bfs_camino(self, origen, destino):
        filas = len(self.grid)
        cols = len(self.grid[0])

        q = deque()
        q.append((origen, [origen]))
        visitado = set([origen])

        movimientos = [(-1,0),(1,0),(0,-1),(0,1)]  # arriba, abajo, izq, der

        while q:
            (r, c), camino = q.popleft()
            if (r, c) == destino:
                return camino

            for dr, dc in movimientos:
                nr, nc = r + dr, c + dc
                if 0 <= nr < filas and 0 <= nc < cols:
                    if self.grid[nr][nc] == 0 and (nr, nc) not in visitado:
                        visitado.add((nr, nc))
                        q.append(((nr, nc), camino + [(nr, nc)]))
        return None

    def actuar(self):
        camino1 = self._bfs_camino(self.inicio, self.pickup)
        if camino1 is None:
            return "No hay camino hacia el punto de recogida"

        camino2 = self._bfs_camino(self.pickup, self.entrega)
        if camino2 is None:
            return "No hay camino hacia el punto de entrega"

        camino_total = camino1 + camino2[1:]
        return {"camino": camino_total, "pasos": len(camino_total) - 1}

    def reas(self):
        return {
            "Rendimiento": "Recoger y entregar paquetes con mínima distancia",
            "Entorno": "Almacén con pasillos y obstáculos",
            "Actuadores": "Motores de movimiento, brazo/agarre",
            "Sensores": "Sensores de posición, proximidad, mapa del almacén"
        }