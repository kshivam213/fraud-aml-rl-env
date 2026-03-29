import random


class FraudEnv:
    def __init__(self):
        self.current_txn = None
        self.done = False
        self.step_count = 0
        self.max_steps = 10

    def reset(self) -> dict:
        """Simulate a new transaction and reset the episode."""
        self.current_txn = {
            "amount": random.randint(100, 10000),
            "txn_velocity_1h": random.randint(1, 10),
            "amount_deviation": random.uniform(0, 10),
            "is_new_beneficiary": random.choice([True, False]),
            "geo_risk_score": random.uniform(0, 1),
        }
        self.done = False
        self.step_count = 0
        return self.current_txn

    def _is_fraud(self, txn: dict) -> bool:
        """Hidden fraud logic — not exposed to the agent."""
        return (
            txn["txn_velocity_1h"] > 6
            and txn["amount_deviation"] > 5
            and txn["geo_risk_score"] > 0.7
        )

    def step(self, action: str) -> dict:
        """
        Take an action on the current transaction.

        Args:
            action: 'APPROVE' or 'REJECT'

        Returns:
            dict with transaction, reward, and done flag.
        """
        if self.done:
            return {"error": "Episode finished. Call /reset to start a new episode."}

        if action not in ("APPROVE", "REJECT"):
            return {"error": f"Invalid action '{action}'. Must be 'APPROVE' or 'REJECT'."}

        self.step_count += 1

        is_fraud = self._is_fraud(self.current_txn)

        if action == "APPROVE":
            reward = -5 if is_fraud else 1
        else:  # REJECT
            reward = 1 if is_fraud else -2

        self.done = self.step_count >= self.max_steps

        next_txn = {
            "amount": random.randint(100, 10000),
            "txn_velocity_1h": random.randint(1, 10),
            "amount_deviation": random.uniform(0, 10),
            "is_new_beneficiary": random.choice([True, False]),
            "geo_risk_score": random.uniform(0, 1),
        }
        self.current_txn = next_txn

        return {
            "state": self.current_txn,
            "reward": reward,
            "done": self.done,
        }
