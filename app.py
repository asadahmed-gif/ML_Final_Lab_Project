
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import joblib
import numpy as np
import os

BASE = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE, "models")

app = FastAPI(title="ML Lab Explorer", description="Final Machine Learning Lab Project")

model_names = ["decision_tree", "naive_bayes", "knn", "svm"]
models = {
    name: joblib.load(os.path.join(MODEL_DIR, name + ".joblib"))
    for name in model_names
}
kmeans = joblib.load(os.path.join(MODEL_DIR, "kmeans.joblib"))
q_table = np.load(os.path.join(BASE, "rl", "q_table.npy"))

flower_names = ["setosa", "versicolor", "virginica"]
feature_names = [
    "sepal length (cm)", "sepal width (cm)",
    "petal length (cm)", "petal width (cm)"
]

class FlowerInput(BaseModel):
    sepal_length: float = Field(..., gt=0)
    sepal_width: float = Field(..., gt=0)
    petal_length: float = Field(..., gt=0)
    petal_width: float = Field(..., gt=0)

class RLAction(BaseModel):
    state: int = Field(0, ge=0, le=15)
    action: int | None = Field(None, ge=0, le=3)

def get_values(data):
    return [[data.sepal_length, data.sepal_width,
             data.petal_length, data.petal_width]]

@app.get("/api/health")
def health():
    return {"status": "ok", "message": "ML Lab Explorer backend is running"}

@app.post("/api/predict/{algorithm}")
def predict(algorithm: str, data: FlowerInput):
    if algorithm not in models:
        return {"error": "Unknown algorithm"}
    values = get_values(data)
    prediction = int(models[algorithm].predict(values)[0])
    return {
        "algorithm": algorithm,
        "prediction_number": prediction,
        "prediction": flower_names[prediction]
    }

@app.post("/api/cluster")
def cluster(data: FlowerInput):
    cluster_number = int(kmeans.predict(get_values(data))[0])
    return {"algorithm": "kmeans", "cluster": cluster_number}

def take_step(state, action):
    row, col = divmod(state, 4)
    if action == 0:
        row = max(0, row - 1)
    elif action == 1:
        row = min(3, row + 1)
    elif action == 2:
        col = max(0, col - 1)
    else:
        col = min(3, col + 1)
    new_state = row * 4 + col
    reward = 10 if new_state == 15 else -1
    return new_state, reward

@app.post("/api/rl/step")
def rl_step(data: RLAction):
    state = data.state
    action = data.action
    if action is None:
        action = int(np.argmax(q_table[state]))
    new_state, reward = take_step(state, action)
    return {
        "old_state": state,
        "action": action,
        "action_name": ["Up", "Down", "Left", "Right"][action],
        "new_state": new_state,
        "reward": reward,
        "reached_goal": new_state == 15
    }

@app.get("/")
def home():
    return FileResponse(os.path.join(BASE, "static", "index.html"))

app.mount("/static", StaticFiles(directory=os.path.join(BASE, "static")), name="static")
