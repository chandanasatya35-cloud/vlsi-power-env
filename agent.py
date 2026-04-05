from env import VLSIEnv
import random

env = VLSIEnv()

state = env.reset()

actions = ["increase_freq", "decrease_freq", "reduce_voltage"]

for step in range(10):
    action = random.choice(actions)

    state, reward, done = env.step(action)

    print("Step:", step)
    print("Action:", action)
    print("State:", state)
    print("Reward:", reward)
    print("----------------------")

    if done:
        print("System Overheated!")
        break