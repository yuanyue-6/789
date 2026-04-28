from environment.loader import DataLoader
from environment.gym_env import TFTGymEnv
from training.ppo_trainer import PPOTrainer

def main():
    DataLoader.load_all()
    env = TFTGymEnv()
    trainer = PPOTrainer(env)
    trainer.train()
    trainer.save("tft_model")

if __name__ == "__main__":
    main()