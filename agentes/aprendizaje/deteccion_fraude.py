from agentes.base import Agente
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

class AgenteDeteccionFraude(Agente):
    def __init__(self):
        super().__init__("Detección de Fraude")
        self.modelo_clasificador = LogisticRegression(max_iter=1000)
        self.esta_entrenado = False
        self.resultados_entrenamiento = {}
        self.datos_transaccion_actual = None

    def entrenar_modelo(self, cantidad_muestras=2000, semilla=42):
        caracteristicas, etiquetas = make_classification(
            n_samples=cantidad_muestras,
            n_features=6,
            n_informative=4,
            n_redundant=1,
            weights=[0.92, 0.08],
            random_state=semilla
        )

        x_entrenamiento, x_prueba, y_entrenamiento, y_prueba = train_test_split(
            caracteristicas,
            etiquetas,
            test_size=0.25,
            random_state=semilla,
            stratify=etiquetas
        )

        self.modelo_clasificador.fit(x_entrenamiento, y_entrenamiento)
        self.esta_entrenado = True

        predicciones = self.modelo_clasificador.predict(x_prueba)
        self.resultados_entrenamiento = {
            "accuracy": accuracy_score(y_prueba, predicciones),
            "reporte": classification_report(y_prueba, predicciones, output_dict=False)
        }

    def percibir(self, datos_transaccion):
        self.datos_transaccion_actual = datos_transaccion

    def actuar(self):
        if not self.esta_entrenado:
            return "Modelo no entrenado. Ejecuta entrenar_modelo() primero."

        clase_predicha = self.modelo_clasificador.predict([self.datos_transaccion_actual])[0]
        probabilidad_fraude = self.modelo_clasificador.predict_proba([self.datos_transaccion_actual])[0][1]

        if clase_predicha == 1:
            return {"decision": "FRAUDE", "probabilidad_fraude": float(probabilidad_fraude)}
        return {"decision": "NORMAL", "probabilidad_fraude": float(probabilidad_fraude)}

    def reas(self):
        return {
            "Rendimiento": "Detectar fraudes minimizando falsos positivos/negativos",
            "Entorno": "Sistema de pagos/transacciones",
            "Actuadores": "Bloqueo, alerta, revisión manual",
            "Sensores": "Datos de transacción (monto, hora, ubicación, dispositivo, historial)"
        }