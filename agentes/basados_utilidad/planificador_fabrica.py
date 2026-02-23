from agentes.base import Agente

class AgentePlanificacionRecursos(Agente):
    def __init__(self):
        super().__init__("Planificación de Recursos")
        self.tareas = []
        self.maquinas = []

    def percibir(self, tareas: list, maquinas: list):
        self.tareas = tareas
        self.maquinas = maquinas

    def _utilidad_asignacion(self, tarea, maquina) -> float:
        if not maquina["disponible"]:
            return -999  

        prioridad = tarea["prioridad"]           
        produccion = prioridad * 10             
        costo = tarea["duracion_h"] * maquina["costo_h"]

        return produccion - costo

    def actuar(self):
        asignaciones = []
        for tarea in self.tareas:
            utilidades = {m["id"]: self._utilidad_asignacion(tarea, m) for m in self.maquinas}
            mejor_maquina_id = max(utilidades, key=utilidades.get)
            asignaciones.append({
                "tarea": tarea["id"],
                "maquina": mejor_maquina_id,
                "utilidades": utilidades
            })
        return asignaciones

    def reas(self):
        return {
            "Rendimiento": "Maximizar producción y reducir costos/retrasos",
            "Entorno": "Fábrica con tareas y máquinas limitadas",
            "Actuadores": "Sistema de asignación de tareas y órdenes de producción",
            "Sensores": "Estado de máquinas, cola de tareas, tiempos y costos"
        }