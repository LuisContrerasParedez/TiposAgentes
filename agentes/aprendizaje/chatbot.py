from agentes.base import Agente
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

class AgenteChatbotInteligente(Agente):

    def __init__(self):
        super().__init__("Chatbot Inteligente")
        self.ejemplos = [
            ("hola", "saludo"),
            ("buenos dias", "saludo"),
            ("que tal", "saludo"),
            ("adios", "despedida"),
            ("nos vemos", "despedida"),
            ("gracias", "agradecimiento"),
            ("muchas gracias", "agradecimiento"),
            ("tengo un problema con mi cuenta", "soporte"),
            ("no puedo iniciar sesion", "soporte"),
            ("se me olvido la contraseña", "soporte"),
        ]

        self.respuestas = {
            "saludo": "¡Hola! ¿En qué puedo ayudarte?",
            "despedida": "¡Listo! Si necesitas algo más, aquí estaré.",
            "agradecimiento": "¡Con gusto! 😊",
            "soporte": "Entiendo. Cuéntame más del problema para ayudarte mejor.",
            "desconocido": "No estoy seguro de entender. ¿Puedes explicarlo de otra forma?"
        }

        self.modelo = Pipeline([
            ("tfidf", TfidfVectorizer()),
            ("clf", LogisticRegression(max_iter=1000))
        ])

        self.entrenado = False
        self.mensaje = ""

    def entrenar(self):
        X = [t for t, y in self.ejemplos]
        y = [y for t, y in self.ejemplos]
        self.modelo.fit(X, y)
        self.entrenado = True

    def agregar_ejemplo(self, texto: str, intencion: str):
        self.ejemplos.append((texto.lower().strip(), intencion))

    def percibir(self, mensaje: str):
        self.mensaje = mensaje.lower().strip()

    def actuar(self):
        if not self.entrenado:
            return "Modelo no entrenado. Ejecuta entrenar() primero."

        intencion = self.modelo.predict([self.mensaje])[0]
        probs = self.modelo.predict_proba([self.mensaje])[0]
        confianza = float(max(probs))

        if confianza < 0.45:
            intencion = "desconocido"

        return {
            "intencion": intencion,
            "confianza": confianza,
            "respuesta": self.respuestas.get(intencion, self.respuestas["desconocido"])
        }

    def reas(self):
        return {
            "Rendimiento": "Responder correctamente y mejorar con interacciones",
            "Entorno": "Chat en una plataforma",
            "Actuadores": "Mensajes de texto de respuesta",
            "Sensores": "Texto del usuario (entrada), historial de conversación (opcional)"
        }