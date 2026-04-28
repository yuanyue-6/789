from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env
from .config import *

class PPOTrainer:
    def __init__(self, env):
        self.env = env
        self.model = PPO(
            "MlpPolicy",
            env,
            learning_rate=LEARNING_RATE,
            n_steps=N_STEPS,
            batch_size=BATCH_SIZE,
            net_arch=NET_ARCH,
            seed=SEED,
            verbose=1
        )
    
    def train(self):
        self.model.learn(total_timesteps=TOTAL_TIMESTEPS)
    
    def save(self, path: str):
        self.model.save(path)