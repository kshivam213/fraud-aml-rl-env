# 🚀 Fraud Environment Service (OpenEnv-style)

## 📂 Step 2: Basic Structure


fraud-env-service/
├── app.py
├── env.py
├── models.py
├── requirements.txt


---

## 🧩 Step 3: Define Your Environment

### 📄 `env.py`

```python
import random

class FraudEnv:
    def __init__(self):
        self.current_txn = None
        self.done = False

    def reset(self):
        # simulate a transaction
        self.current_txn = {
            "amount": random.randint(100, 10000),
            "is_fraud": random.choice([0, 1])  # ground truth
        }
        self.done = False
        return self.current_txn

    def step(self, action: str):
        """
        action: 'APPROVE' or 'REJECT'
        """
        if self.done:
            return {"error": "Episode finished"}

        correct = (
            (action == "REJECT" and self.current_txn["is_fraud"] == 1)
            or
            (action == "APPROVE" and self.current_txn["is_fraud"] == 0)
        )

        reward = 1 if correct else -1
        self.done = True

        return {
            "transaction": self.current_txn,
            "reward": reward,
            "done": self.done
        }
🌐 Step 4: Expose as API (OpenEnv-style)
📄 app.py
from fastapi import FastAPI
from pydantic import BaseModel
from env import FraudEnv

app = FastAPI()
env = FraudEnv()

class ActionRequest(BaseModel):
    action: str  # APPROVE / REJECT


@app.post("/reset")
def reset():
    state = env.reset()
    return {"state": state}


@app.post("/step")
def step(req: ActionRequest):
    result = env.step(req.action)
    return result
▶️ Step 5: Run Your Service
uvicorn app:app --reload
🌍 Access API Docs

Open in browser:

http://localhost:8000/docs
✅ Summary
/reset → generates a new transaction (state)
/step → takes action (APPROVE / REJECT)
Reward:
+1 → correct decision
-1 → incorrect decision
