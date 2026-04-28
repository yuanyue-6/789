import numpy as np
from .team_state import TeamState
from .skill_registry import SkillRegistry
from .skill_executor import SkillExecutor
from .turn_executor import TurnExecutor
from .state_encoder import StateEncoder
from .reward import RewardCalculator
from .weather_system import WeatherSystem
from .mark_system import MarkSystem
from .mana_system import ManaSystem
from .loader import DataLoader

class BattleEngine:
    def __init__(self, player_team: list, enemy_team: list):
        self.player = TeamState(player_team)
        self.enemy = TeamState(enemy_team)
        self.weather = WeatherSystem()
        self.skill_registry = SkillRegistry(DataLoader.get('skills'))
        self.skill_executor = SkillExecutor(self.skill_registry)
        self.turn_executor = TurnExecutor(
            self.skill_executor,
            MarkSystem,
            self.weather,
            ManaSystem
        )
        self.turn = 0
        self.max_turns = 300
    
    def step(self, player_action: int, enemy_action: int) -> tuple:
        self.turn += 1
        
        player_skill_name = self.player.active().skills[player_action] if player_action < 4 else None
        
        player_action_dict = {
            'type': 'skill' if player_action < 4 else 'switch',
            'skill': player_skill_name,
            'skill_type': self._get_skill_type(player_skill_name),
            'index': player_action - 4 if player_action >= 4 else 0
        }
        
        enemy_skill_name = self.enemy.active().skills[enemy_action] if enemy_action < 4 else None
        
        enemy_action_dict = {
            'type': 'skill' if enemy_action < 4 else 'switch',
            'skill': enemy_skill_name,
            'skill_type': self._get_skill_type(enemy_skill_name),
            'index': enemy_action - 4 if enemy_action >= 4 else 0
        }
        
        events = self.turn_executor.execute_turn(self.player, self.enemy, player_action_dict, enemy_action_dict)
        
        done = self._check_done()
        winner = self._get_winner() if done else None
        
        reward = RewardCalculator.calculate(events, self.player, self.enemy, done, winner)
        
        return self.get_state(), reward, done
    
    def _get_skill_type(self, skill_name):
        if not skill_name:
            return None
        skill = self.skill_registry.get(skill_name)
        return skill.get('type')
    
    def get_valid_actions(self, side: str) -> list:
        team = self.player if side == 'player' else self.enemy
        actions = list(range(4))
        
        for i in range(4):
            if i < len(team.active().skills):
                skill_name = team.active().skills[i]
                if not self.skill_registry.is_available(team.active(), skill_name):
                    actions.remove(i)
        
        for idx in team.alive_indices:
            if idx != team.active_index:
                actions.append(4 + idx)
        
        return actions
    
    def get_state(self) -> np.ndarray:
        return StateEncoder.encode(self.player, self.enemy, self.weather.current, self.turn)
    
    def _check_done(self) -> bool:
        if self.turn >= self.max_turns:
            return True
        if self.player.is_defeated():
            return True
        if self.enemy.is_defeated():
            return True
        return False
    
    def _get_winner(self) -> str:
        if self.player.is_defeated():
            return 'enemy'
        if self.enemy.is_defeated():
            return 'player'
        
        player_total = sum(p.current_hp for p in self.player.pokemons if not p.is_fainted())
        enemy_total = sum(p.current_hp for p in self.enemy.pokemons if not p.is_fainted())
        
        return 'player' if player_total > enemy_total else 'enemy'