# Lab 5 - étape 7 : enregistrer le champion dans le registre du serveur MLflow de Compose
# (le registre de mlflow est vide au premier lancement). À lancer depuis l'hôte,
# une fois "docker compose up -d mlflow" démarré.
import mlflow
import mlflow.sklearn
from mlflow import MlflowClient

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("churn-prediction")

model = mlflow.sklearn.load_model("model")           # le modèle exporté à l'étape 2
with mlflow.start_run(run_name="champion-export"):
    mlflow.sklearn.log_model(model, name="model", serialization_format="cloudpickle",
                             registered_model_name="churn-model")

client = MlflowClient()
version = max(int(v.version) for v in client.search_model_versions("name='churn-model'"))
client.set_registered_model_alias("churn-model", "champion", str(version))
print("churn-model : version", version, "-> alias 'champion'")
