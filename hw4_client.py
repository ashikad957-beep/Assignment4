import requests
import time

# URLs based on compose.yml
SIMULATOR_URL = "http://localhost:8080"
AGENT_URL = "http://localhost:8081"
ORCH_URL = "http://localhost:8082"

# 1. Create Simulator
sim_data = {
    "environment": "LunarLander-v3",
    "config": {
        "continous": False,
        "gravity": -5.0,
        "enable_wind": False,
        "wind_power": 15.0,
        "turbulence_power": 1.5
    }
}

print("Creating simulator...")
resp = requests.post(f"{SIMULATOR_URL}/simulators", json=sim_data)
resp.raise_for_status()
simulator_id = resp.json()["simulator_id"]
print("Simulator ID:", simulator_id)

# 2. Create Agent
agent_data = {
    "agent_type": "PPO"
}

print("Creating agent...")
resp = requests.post(f"{AGENT_URL}/agents", json=agent_data)
resp.raise_for_status()
agent_id = resp.json()["agent_id"]
print("Agent ID:", agent_id)

# 3. Start Training
train_request = {
    "agent_id": agent_id,
    "simulator_id": simulator_id,
    "simulator_environment": "LunarLander-v3",
    "api_url": "http://simulator-server:8080",
    "total_timesteps": 1000,
    "filename": "my-trained-model"
}

print("Starting training...")
resp = requests.post(f"{ORCH_URL}/services/train", json=train_request)
resp.raise_for_status()
print("Training started:", resp.json())

# 4. Monitor training
print("Monitoring training...")
while True:
    status = requests.get(f"{AGENT_URL}/agents/{agent_id}").json()
    print("Status:", status["status"])
    if status["status"] in ["idle", "trained", "completed"]:
        break
    time.sleep(2)

# 5. Run Prediction
predict_request = {
    "agent_id": agent_id,
    "simulator_id": simulator_id,
    "simulator_environment": "LunarLander-v3",
    "api_url": "http://simulator-server:8080",
    "eval_episodes": 10,
    "save_filename": "simple_model"
}

print("Running prediction...")
resp = requests.post(f"{ORCH_URL}/services/predict", json=predict_request)
resp.raise_for_status()
print("Prediction results:", resp.json())

# 6. Clean up
print("Cleaning up...")
requests.delete(f"{AGENT_URL}/agents/{agent_id}")
requests.delete(f"{SIMULATOR_URL}/simulators/{simulator_id}")
print("Done.")