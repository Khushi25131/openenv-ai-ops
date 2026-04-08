from fastapi import FastAPI
from app.env import OpsEnv, Action

app = FastAPI()
env = OpsEnv()

@app.get("/reset")
def reset():
    return env.reset()

@app.post("/step")
def step(action: Action):
    state, reward, done, error = env.step(action)
    return {"state": state, "reward": reward, "done": done, "error": error}

@app.get("/state")
def state():
    return env.state()