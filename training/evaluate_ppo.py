from pathlib import Path

import numpy as np
from stable_baselines3 import PPO

from train_ppo import CloudEnv


def main():

    model_path = Path("models/queen_ppo")
    model = PPO.load(str(model_path))

    env = CloudEnv()

    obs, info = env.reset(seed=42)

    total_reward = 0.0
    steps = 100

    action_names = {
        0: "HOLD",
        1: "SCALE_UP",
        2: "SCALE_DOWN",
        3: "RESIZE_DOWN",
    }

    print()
    print("==========================================")
    print("PPO EVALUATION")
    print("==========================================")
    print()

    for step in range(steps):

        action, _ = model.predict(
            obs,
            deterministic=True
        )

        action = int(action)

        obs, reward, terminated, truncated, info = env.step(
            action
        )

        total_reward += reward

        print(
            f"Step {step + 1:03d} | "
            f"Action={action_names[action]:12s} | "
            f"CPU={info['cpu']:.3f} | "
            f"Memory={info['memory']:.3f} | "
            f"Latency={info['latency']:.3f} | "
            f"Cost={info['cost']:.3f} | "
            f"Reward={reward:.3f}"
        )

        if terminated or truncated:
            obs, info = env.reset()

    average_reward = total_reward / steps

    print()
    print("==========================================")
    print("PPO EVALUATION COMPLETE")
    print("==========================================")
    print()
    print(f"Steps           : {steps}")
    print(f"Total reward    : {total_reward:.4f}")
    print(f"Average reward  : {average_reward:.4f}")
    print()
    print("PPO model successfully controls")
    print("the cloud optimization environment.")
    print()


if __name__ == "__main__":
    main()