class Agente:
    def __init__(self, nombre):
        self.nombre = nombre

    def percibir(self, entorno):
        raise NotImplementedError

    def actuar(self):
        raise NotImplementedError

    def reas(self):
        raise NotImplementedError