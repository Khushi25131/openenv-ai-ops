import os
from openai import OpenAI
from app.env import OpsEnv, Action

API_BASE_URL = os.getenv("API_BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")
API_KEY = os.getenv("HF_TOKEN")

client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)

env = OpsEnv()

print(f"[START] task=hard env=ai_ops model={MODEL_NAME}")

state = env.reset()
rewards = []
success = False

for step in range(1, 6):
    logs = state.logs

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": f"Analyze logs: {logs}"}]
    )

    output = response.choices[0].message.content.lower()

    if "database" in output:
        action = "db_down"
    elif "memory" in output:
        action = "memory_leak"
    elif "latency" in output:
        action = "traffic_overload"
    else:
        action = "restart_service"

    state, reward, done, error = env.step(Action(action=action))
    rewards.append(f"{reward:.2f}")

    print(f"[STEP] step={step} action={action} reward={reward:.2f} done={str(done).lower()} error={error if error else 'null'}")

    if done:
        success = True
        break

score = 1.0 if success else 0.0

print(f"[END] success={str(success).lower()} steps={len(rewards)} score={score:.2f} rewards={','.join(rewards)}")