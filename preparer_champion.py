import os
import numpy as np
import pandas as pd
import mlflow
import mlflow.sklearn
from mlflow import MlflowClient
from sklearn.ensemble import RandomForestClassifier

# 1. Créer le CSV s'il n'existe pas
if not os.path.exists("churn_data.csv"):
    rng = np.random.default_rng(42)
    n = 300
    df = pd.DataFrame({
        "age": rng.integers(18, 70, n),
        "salaire": rng.integers(1000, 6000, n).astype(float),
        "abonnement": rng.choice(["Basique", "Standard", "Premium"], n),
        "anciennete": rng.uniform(0, 10, n).round(1),
        "consommation": rng.uniform(10, 200, n).round(1),
    })
    score = (df["abonnement"] == "Basique") * 1.5 + (df["anciennete"] < 2) * 1.5 \
            + (df["consommation"] < 50) * 1.0 + rng.normal(0, 0.5, n)
    df["churn"] = (score > 2).astype(int)
    df.to_csv("churn_data.csv", index=False)
    print("churn_data.csv créé")

# 2. Entraîner
df = pd.read_csv("churn_data.csv")
X = pd.get_dummies(df.drop(columns=["churn"]), columns=["abonnement"])
y = df["churn"]
modele = RandomForestClassifier(n_estimators=100, random_state=42).fit(X, y)

# 3. Enregistrer dans le Registry local + alias champion
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("churn")
with mlflow.start_run():
    mlflow.sklearn.log_model(modele, name="model",
                             registered_model_name="churn-model",
                             serialization_format="cloudpickle")
client = MlflowClient()
version = max(int(v.version) for v in client.search_model_versions("name='churn-model'"))
client.set_registered_model_alias("churn-model", "champion", version)
print(f"churn-model v{version} enregistré avec l'alias champion")