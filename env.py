import random

class VLSIEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        self.state = {
            "power": 100,
            "temperature": 50,
            "frequency": 2.0,
            "load": 50
        }
        return self.state

    def step(self, action):
        if action == "increase_freq":
            self.state["frequency"] += 0.5
            self.state["power"] += 10
            self.state["temperature"] += 5

        elif action == "decrease_freq":
            self.state["frequency"] -= 0.5
            self.state["power"] -= 10
            self.state["temperature"] -= 5

        elif action == "reduce_voltage":
            self.state["power"] -= 15
            self.state["temperature"] -= 3

        # reward logic
        reward = 1.0

        if self.state["temperature"] > 80:
            reward -= 0.5

        if self.state["power"] > 150:
            reward -= 0.3

        done = False
        if self.state["temperature"] > 100:
            done = True

        return self.state, reward, done

    def state_fn(self):
        return self.state