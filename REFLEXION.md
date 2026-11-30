# Réflexion — TP2

1. Quel est le meilleur des 3 modèles ? Peut-on le prouver ?
   -> Avec Git, chaque essai est un commit distinct (git log --oneline) avec un message explicite ; on peut comparer les versions avec git diff.
2. Peut-on redonner exactement le modèle de l'Essai 1 ?
   -> Oui : git checkout <commit> -- churn_model.ipynb restaure le notebook de l'Essai 1 sans rien perdre de l'historique.
3. Un camarade peut-il reproduire notre travail sur une autre machine ?
   -> En partie : git clone donne le code et les données, mais pas model.pkl ni venv/ (exclus par .gitignore) ; il doit réentraîner et recréer son environnement.

# Réflexion — TP3

1. Quel est le meilleur modèle ? Peut-on le prouver ?
   -> Oui : MLflow trie les runs par f1. Essai 1 et Essai 3 sont à égalité (f1 ≈ 0.889), l'Essai 2 est nettement plus faible (f1 ≈ 0.333). À égalité, on préfère l'Essai 3, plus simple (sans salaire).
2. Peut-on redonner exactement le modèle de l'Essai 1 ?
   -> Oui : mlflow.sklearn.load_model("runs:/<id>/model") recharge le modèle d'un run précis, sans réentraîner.
3. Un camarade peut-il reproduire notre travail ?
   -> En partie : code (Git), paramètres et versions de bibliothèques (requirements.txt du run) sont connus, mais mlruns/ et mlflow.db restent locaux ; l'environnement identique viendra avec Docker.

# Réflexion — TP4

1. Comment désigner officiellement le modèle à utiliser ?
   -> Avec l'alias champion dans le Registry : models:/churn-model@champion, déplaçable en une ligne.
2. Comment une application peut-elle utiliser le modèle ?
   -> Par une requête web : POST /predict avec un JSON sur l'API FastAPI ; la réponse contient la prédiction.
3. Que se passe-t-il quand on change de champion ?
   -> On déplace l'alias et on redémarre l'API : ni le code de l'API ni celui des clients ne change.
