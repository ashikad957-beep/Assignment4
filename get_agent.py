# 3. Start Training
train_request = {
    "agent_id": agent_id,
    "simulator_id": simulator_id,
    "simulator_environment": "LunarLander-v3",
    "api_url": "http://simulator-server:8080",
    "total_timesteps": 20000,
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
    "save_filename": "my-prediction-results"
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