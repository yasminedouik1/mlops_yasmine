# Ordre d'exécution (PowerShell, dossier D:\MLOps\TP1, venv activé)

Convention Git publiée en classe (dev.to / varbsan) :
- commit  : `<feat|fix|refactor|chore>: verbe impératif; autre verbe`  ex. feat: add new button; fix: ...
- branche : `<feature|bugfix|hotfix|test>/<ref ou no-ref>/<description-en-kebab-case>`
Les messages de commit ci-dessous suivent cette convention (les messages français des PDF des TP2-TP4 ne la suivent pas).

## TP2 — Git & GitHub
git --version
git config --global user.name "Votre Nom"
git config --global user.email "votre.email@exemple.com"
git init
# copier .gitignore (fourni) -> puis :
git status
# Notebook = Essai 1 uniquement
git add generate_data.py churn_model.ipynb churn_data.csv .gitignore
git commit -m "feat: add initial churn project; add gitignore"
# créer le dépôt VIDE mlops-churn-tp1 sur GitHub, puis :
git remote add origin https://github.com/VOTRE-NOM/mlops-churn-tp1.git
git branch            # si master : git branch -M main
git push -u origin main
# Essai 2 : model = RandomForestClassifier(n_estimators=50, max_depth=3, random_state=42) -> Ctrl+S
git add churn_model.ipynb
git commit -m "feat: test trial 2; reduce trees to 50 and depth to 3"
git push
# Essai 3 : retirer "salaire" de X -> Ctrl+S
git add churn_model.ipynb
git commit -m "feat: test trial 3; remove salaire feature"
git push
git log --oneline
git diff HEAD~1 HEAD
# Retour à l'Essai 1 (remplacer a1b2c3d par VOTRE id)
git checkout a1b2c3d -- churn_model.ipynb
git status
git restore --staged churn_model.ipynb
git checkout HEAD -- churn_model.ipynb
git status
# Clone
cd D:\MLOps
git clone https://github.com/VOTRE-NOM/mlops-churn-tp1.git TP1-collegue
cd TP1-collegue ; dir -Name ; git log --oneline
cd D:\MLOps\TP1
# REFLEXION.md (section TP2) puis :
git add REFLEXION.md
git commit -m "chore: write TP2 reflection answers"
git push

## TP3 — MLflow
pip install mlflow==3.17.1
mlflow --version
python generate_data.py      # seulement si churn_data.csv absent
python train_mlflow.py
mlflow ui                    # terminal 2 -> http://localhost:5000
python lire_runs.py
python charger_modele.py
python train_autolog.py      # bonus
git status
git add .gitignore train_mlflow.py lire_runs.py charger_modele.py train_autolog.py
git commit -m "feat: add MLflow tracking scripts; ignore mlflow files"
git push
git add REFLEXION.md
git commit -m "chore: write TP3 reflection answers"
git push

## TP4 — Registry & API
pip install fastapi==0.143.0 uvicorn==0.53.0 requests
python lire_runs.py
python register_model.py
python load_champion.py
python deplacer_alias.py
uvicorn app:app --port 8000   # terminal 2 -> http://localhost:8000/docs
python test_api.py            # terminal 3
git add app.py deplacer_alias.py load_champion.py register_model.py test_api.py
git commit -m "feat: add model registry scripts; add FastAPI churn API"
git push
git add REFLEXION.md
git commit -m "chore: write TP4 reflection answers"
git push

## TP5 / Lab 5 — Docker (Chapitre 5)
# Étape 1 : Docker Desktop démarré
docker --version
docker compose version
docker run --rm hello-world
git switch -c feature/no-ref/docker-compose-api

# Étape 2 : exporter le champion dans model/
python export_model.py

# Étape 3 : requirements.txt, .dockerignore, Dockerfile (fournis)
# Vérifiez d'abord vos versions locales :  pip show scikit-learn pandas
# Si elles diffèrent de requirements.txt (1.9.1 / 3.0.5), alignez requirements.txt sur VOS versions
# (le modèle a été pickled avec elles), puis refaites l'étape 2.

# Étape 4 : construire l'image
docker build -t churn-api:1.0 .
docker images

# Étape 5 : lancer + tester
docker run -d -p 8000:8000 --name api churn-api:1.0
# http://localhost:8000/health   puis :
python test_api.py             # même résultat que sans Docker

# Étape 6 : logs, arrêt, suppression, publication
docker logs api
docker stop api
docker rm api
# GHCR (compte GitHub en minuscules, jeton write:packages dans $env:GHCR_TOKEN, jamais dans un fichier)
docker tag churn-api:1.0 ghcr.io/VOTRE-COMPTE/churn-api:1.0
echo $env:GHCR_TOKEN | docker login ghcr.io -u VOTRE-COMPTE --password-stdin
docker push ghcr.io/VOTRE-COMPTE/churn-api:1.0
# Docker Hub (jeton Read & Write Docker Hub)
docker tag churn-api:1.0 VOTRE-COMPTE-DOCKERHUB/churn-api:1.0
docker login -u VOTRE-COMPTE-DOCKERHUB
docker push VOTRE-COMPTE-DOCKERHUB/churn-api:1.0

# Étape 7 : Compose (docker-compose.yml fourni)
docker compose config
docker compose up -d mlflow            # http://localhost:5000
python register_compose.py             # registre vide au départ : on y enregistre le champion
docker compose up -d --build
docker compose ps
docker compose logs -f api             # Ctrl+C pour quitter les logs
python test_api.py

# Étape 8 : tout arrêter (SANS -v pour garder les expériences)
docker compose down

# Versionner (convention)
git add Dockerfile .dockerignore requirements.txt docker-compose.yml app.py export_model.py register_compose.py model .gitignore
git commit -m "feat: add Dockerfile and Compose setup; read model URI from env; add model export script"
git switch main
git merge feature/no-ref/docker-compose-api
git push -u origin main
git push origin feature/no-ref/docker-compose-api
