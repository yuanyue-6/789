import gym
from gym import spaces
import numpy as np
import random
from .battle_engine import BattleEngine
from .team_gen import TeamGenerator

class TFTGymEnv(gym.Env):
    def __init__(self):
        self.observation_space = spaces.Box(low=0, high=1, shape=(105,), dtype=np.float32)
        self.action_space = spaces.Discrete(12)
        self.engine = None
    
    def reset(self, seed=None, options=None) -> tuple:
        super().reset(seed=seed)
        
        player_team = TeamGenerator.player_team()
        enemy_team = TeamGenerator.enemy_team()
        
        self.engine = BattleEngine(player_team, enemy_team)
        
        return self.engine.get_state(), {}
    
    def step(self, action: int) -> tuple:
        enemy_action = random.choice(self.engine.get_valid_actions("enemy"))
        state, reward, done = self.engine.step(action, enemy_action)
        
        return state, reward, done, False, {}
    
    def render(self, mode='human'):
        pass
    
    def close(self):
        pass