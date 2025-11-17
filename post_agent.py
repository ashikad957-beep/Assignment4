# 2. Create Agent
agent_data = {
    "agent_type": "PPO"
}

print("Creating agent...")
resp = requests.post(f"{AGENT_URL}/agents", json=agent_data)
resp.raise_for_status()
agent_id = resp.json()["agent_id"]
print("Agent ID:", agent_id)
