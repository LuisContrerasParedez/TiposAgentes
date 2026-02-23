from agentes.base import Agente
from collections import Counter

class AgenteRecomendacion(Agente):

    def __init__(self):
        super().__init__("Recomendador de Productos")
        self.historial = []
        self.catalogo = []
        self.n = 3

    def percibir(self, historial_compras: list, catalogo: list, n=3):
        self.historial = historial_compras
        self.catalogo = catalogo
        self.n = n

    def actuar(self):
        if not self.historial:
            return {"recomendaciones": self.catalogo[:self.n], "motivo": "Sin historial, recomendación general"}

        preferencias = Counter(self.historial)  
        categoria_top = preferencias.most_common(1)[0][0]

        candidatos = [p for p in self.catalogo if p.get("categoria") == categoria_top]

        if len(candidatos) < self.n:
            restantes = [p for p in self.catalogo if p.get("categoria") != categoria_top]
            candidatos.extend(restantes)

        return {
            "recomendaciones": candidatos[:self.n],
            "motivo": f"Objetivo: recomendar según categoría favorita ({categoria_top})"
        }

    def reas(self):
        return {
            "Rendimiento": "Aumentar relevancia y probabilidad de compra",
            "Entorno": "Plataforma e-commerce con catálogo y usuarios",
            "Actuadores": "Lista de recomendaciones mostradas al usuario",
            "Sensores": "Historial de compras/clicks y catálogo disponible"
        }