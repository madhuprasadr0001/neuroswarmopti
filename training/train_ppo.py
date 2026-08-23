import argparse
from pathlib import Path

import numpy as np
from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env
from gymnasium import Env, spaces


class CloudEnv(Env):
    """
    Presentation-safe cloud optimization environment.

    Action:
        0 = HOLD
        1 = SCALE UP
        2 = SCALE DOWN
        3 = RESIZE DOWN

    Observation:
        CPU utilization
        Memory utilization
        Request rate
        Latency
        Current cost
        Predicted CPU
        SLA margin
    """

    metadata = {"render_modes": []}

    def __init__(self):
        super().__init__()

        # Four discrete optimization actions.
        self.action_space = spaces.Discrete(4)

        # Normalized cloud state.
        self.observation_space = spaces.Box(
            low=0.0,
            high=1.0,
            shape=(7,),
            dtype=np.float32,
        )

        self.rng = np.random.default_rng(42)

        self.reset()

    def _get_observation(self):
        return np.array(
            [
                self.cpu,
                self.memory,
                self.request_rate,
                self.latency,
                self.cost,
                self.predicted_cpu,
                self.sla_margin,
            ],
            dtype=np.float32,
        )

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        self.cpu = float(
            self.np_random.uniform(0.25, 0.65)
        )

        self.memory = float(
            self.np_random.uniform(0.30, 0.70)
        )

        self.request_rate = float(
            self.np_random.uniform(0.20, 0.70)
        )

        self.latency = float(
            self.np_random.uniform(0.15, 0.40)
        )

        self.cost = float(
            self.np_random.uniform(0.50, 0.90)
        )

        self.predicted_cpu = self.cpu

        self.sla_margin = max(
            0.0,
            1.0 - self.latency
        )

        self.steps = 0

        return self._get_observation(), {}

    def step(self, action):

        action = int(action)

        self.steps += 1

        # --------------------------------------------------
        # Simulate workload variation
        # --------------------------------------------------

        workload_change = float(
            self.np_random.normal(0.0, 0.04)
        )

        self.cpu = float(
            np.clip(
                self.cpu + workload_change,
                0.05,
                0.98,
            )
        )

        self.memory = float(
            np.clip(
                self.memory
                + self.np_random.normal(0.0, 0.025),
                0.05,
                0.98,
            )
        )

        self.request_rate = float(
            np.clip(
                self.cpu
                + self.np_random.normal(0.0, 0.05),
                0.05,
                1.0,
            )
        )

        # --------------------------------------------------
        # Forecast
        # --------------------------------------------------

        self.predicted_cpu = float(
            np.clip(
                self.cpu
                + self.np_random.normal(0.0, 0.03),
                0.05,
                0.98,
            )
        )

        # --------------------------------------------------
        # Apply optimization action
        # --------------------------------------------------

        if action == 0:
            # HOLD
            capacity_factor = 1.00
            action_cost = 0.00

        elif action == 1:
            # SCALE UP
            capacity_factor = 0.75
            action_cost = 0.10

        elif action == 2:
            # SCALE DOWN
            capacity_factor = 1.25
            action_cost = -0.10

        else:
            # RESIZE DOWN
            capacity_factor = 1.18
            action_cost = -0.15

        # --------------------------------------------------
        # Calculate resulting latency
        # --------------------------------------------------

        base_latency = (
            0.18
            + 0.55 * self.cpu
            + 0.20 * self.memory
        )

        self.latency = float(
            np.clip(
                base_latency * capacity_factor,
                0.0,
                1.0,
            )
        )

        # --------------------------------------------------
        # SLA calculation
        # --------------------------------------------------

        self.sla_margin = float(
            np.clip(
                1.0 - self.latency,
                0.0,
                1.0,
            )
        )

        # --------------------------------------------------
        # Cost calculation
        # --------------------------------------------------

        self.cost = float(
            np.clip(
                0.70
                + 0.35 * self.cpu
                + action_cost,
                0.05,
                1.0,
            )
        )

        # --------------------------------------------------
        # Reward
        # --------------------------------------------------

        saving_reward = 1.0 - self.cost

        sla_penalty = max(
            0.0,
            self.latency - 0.75
        ) * 4.0

        instability_penalty = abs(
            self.predicted_cpu - self.cpu
        ) * 0.2

        reward = (
            saving_reward
            - sla_penalty
            - instability_penalty
        )

        # --------------------------------------------------
        # Episode termination
        # --------------------------------------------------

        terminated = False

        truncated = self.steps >= 200

        info = {
            "action": action,
            "cpu": self.cpu,
            "memory": self.memory,
            "request_rate": self.request_rate,
            "latency": self.latency,
            "cost": self.cost,
            "predicted_cpu": self.predicted_cpu,
            "sla_margin": self.sla_margin,
            "saving_reward": saving_reward,
            "sla_penalty": sla_penalty,
        }

        return (
            self._get_observation(),
            float(reward),
            terminated,
            truncated,
            info,
        )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--timesteps",
        type=int,
        default=20000,
    )

    parser.add_argument(
        "--output",
        default="models/queen_ppo",
    )

    args = parser.parse_args()

    print()
    print("==========================================")
    print("NeuroSwarmOpti PPO Training")
    print("==========================================")
    print()
    print(f"Timesteps : {args.timesteps}")
    print(f"Output    : {args.output}")
    print()

    env = CloudEnv()

    print("Checking Gymnasium environment...")

    check_env(
        env,
        warn=True,
    )

    print("Environment check: PASSED")
    print()

    model = PPO(
        "MlpPolicy",
        env,
        verbose=1,
        seed=42,
        n_steps=256,
        batch_size=64,
        learning_rate=3e-4,
        gamma=0.99,
    )

    print("Starting PPO training...")
    print()

    model.learn(
        total_timesteps=args.timesteps
    )

    output_path = Path(args.output)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    model.save(
        str(output_path)
    )

    print()
    print("==========================================")
    print("PPO TRAINING COMPLETE")
    print("==========================================")
    print()
    print(f"Saved model: {output_path}.zip")


if __name__ == "__main__":
    main()