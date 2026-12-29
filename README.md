# House Price Prediction – CD Pipeline

This educational project demonstrates automated ML retraining and simulated deployment using GitHub Actions (without Docker).

## Project workflow
1. A push to `main` that changes dataset, source code, tests, deployment code, dependencies, or the workflow starts GitHub Actions.
2. GitHub Actions installs dependencies.
3. `pytest` runs before model training.
4. The Linear Regression model is retrained.
5. The trained model is saved to `models/house_price_model.pkl`.
6. The deployment script copies the model to `deployment/`.
7. GitHub Actions uploads the model and deployment status as an artifact.

## Dataset
`data/house_data.csv` contains these columns:
- `area`: house area
- `bedrooms`: number of bedrooms
- `age`: house age in years
- `price`: target house price

The included dataset is synthetic and is intended for learning, not real-estate valuation.

## Run locally (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python -m src.train
python deployment/deploy.py
```

## GitHub setup
Create an empty GitHub repository, then run:
```bash
git init
git add .
git commit -m "Add House Price CD project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Open the repository's **Actions** tab to view the workflow. Download the `house-price-model` artifact from a successful run.

## Note
Deployment is simulated by copying the model into the `deployment` folder. This does not publish the model to a live server or cloud endpoint.
