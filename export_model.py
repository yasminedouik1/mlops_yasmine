# Lab 5 - étape 2 : exporter le modèle champion dans le dossier model/
import shutil
import mlflow
import mlflow.sklearn

mlflow.set_tracking_uri("sqlite:///mlflow.db")
model = mlflow.sklearn.load_model("models:/churn-model@champion")
shutil.rmtree("model", ignore_errors=True)          # repartir d'un dossier propre
mlflow.sklearn.save_model(model, "model", serialization_format="cloudpickle")
print("Modele exporte dans model/ :", type(model).__name__)
print("Variables :", list(model.feature_names_in_))
