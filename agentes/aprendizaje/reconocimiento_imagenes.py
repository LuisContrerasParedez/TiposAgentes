from agentes.base import Agente
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

class AgenteReconocimientoImagenes(Agente):

    def __init__(self):
        super().__init__("Reconocimiento de Imágenes")
        self.modelo = SVC(probability=True, kernel="rbf", gamma="scale")
        self.entrenado = False
        self.accuracy = None
        self.imagen_vector = None

    def entrenar(self, random_state=42):
        digits = load_digits()
        X = digits.data       
        y = digits.target     

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.25, random_state=random_state, stratify=y
        )

        self.modelo.fit(X_train, y_train)
        self.entrenado = True

        y_pred = self.modelo.predict(X_test)
        self.accuracy = float(accuracy_score(y_test, y_pred))
        self._digits = digits

    def obtener_ejemplo(self, indice=0):
        if not hasattr(self, "_digits"):
            self._digits = load_digits()
        X = self._digits.data[indice]
        y = int(self._digits.target[indice])
        return X, y

    def percibir(self, imagen_vector):
        self.imagen_vector = imagen_vector

    def actuar(self):
        if not self.entrenado:
            return "Modelo no entrenado. Ejecuta entrenar() primero."
        pred = int(self.modelo.predict([self.imagen_vector])[0])
        prob = float(max(self.modelo.predict_proba([self.imagen_vector])[0]))
        return {"prediccion": pred, "confianza": prob}

    def reas(self):
        return {
            "Rendimiento": "Clasificar imágenes con alta precisión",
            "Entorno": "Sistema con imágenes de entrada",
            "Actuadores": "Etiqueta/clase asignada a la imagen",
            "Sensores": "Cámara/imagen digital (pixeles)"
        }