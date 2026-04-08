from pydantic import BaseModel
import random

class State(BaseModel):
    logs: str
    status: str
    step: int

class Action(BaseModel):
    action: str

class OpsEnv:
    def __init__(self):
        self.scenarios = [
            {"logs": "ERROR: Database connection timeout", "root": "db_down", "fix": "restart_db"},
            {"logs": "ERROR: High memory usage detected", "root": "memory_leak", "fix": "restart_service"},
            {"logs": "ERROR: API latency spike", "root": "traffic_overload", "fix": "scale_up"}
        ]

    def reset(self):
        self.current = random.choice(self.scenarios)
        self.step_count = 0
        return State(logs=self.current["logs"], status="degraded", step=0)

    def step(self, action: Action):
        self.step_count += 1
        reward = 0.0
        done = False
        error = None

        if action.action == self.current["root"]:
            reward = 0.5
        elif action.action == self.current["fix"]:
            reward = 1.0
            done = True
        else:
            reward = 0.0
            error = "invalid_action"

        return (
            State(logs=self.current["logs"], status="resolved" if done else "running", step=self.step_count),
            reward,
            done,
            error
        )

    def state(self):
        return State(logs=self.current["logs"], status="running", step=self.step_count)