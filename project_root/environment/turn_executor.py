from .action_order import resolve_order
from .mana_system import ManaSystem

class TurnExecutor:
    def __init__(self, skill_executor, mark_system, weather_system, mana_system):
        self.skill_executor = skill_executor
        self.mark_system = mark_system
        self.weather_system = weather_system
        self.mana_system = mana_system
    
    def execute_turn(self, player_state, enemy_state, player_action: dict, enemy_action: dict) -> list:
        logs = []
        
        player_speed = player_state.active().stats.get('速度', 0)
        enemy_speed = enemy_state.active().stats.get('速度', 0)
        
        order = resolve_order(player_action, enemy_action, player_speed, enemy_speed)
        
        if order == 'player_first':
            logs.extend(self._execute_action(player_action, player_state, enemy_state))
            if not enemy_state.active().is_fainted():
                logs.extend(self._execute_action(enemy_action, enemy_state, player_state))
        else:
            logs.extend(self._execute_action(enemy_action, enemy_state, player_state))
            if not player_state.active().is_fainted():
                logs.extend(self._execute_action(player_action, player_state, enemy_state))
        
        logs.extend(self._end_of_turn(player_state, enemy_state))
        
        return logs
    
    def _execute_action(self, action, attacker_state, defender_state):
        logs = []
        
        if action.get('type') == 'switch':
            attacker_state.switch(action.get('index', 0))
            logs.append(f"切换精灵")
            return logs
        
        skill_name = action.get('skill')
        if skill_name:
            battle_context = {
                'is_first': True,
                'weather_mult': 1.0,
                'mark_mult': 1.0
            }
            logs.extend(self.skill_executor.execute(skill_name, attacker_state, defender_state, battle_context))
        
        return logs
    
    def _end_of_turn(self, player_state, enemy_state):
        logs = []
        
        logs.extend(self.mark_system.tick_status(player_state.active(), enemy_state.active()))
        logs.extend(self.mark_system.tick_status(enemy_state.active(), player_state.active()))
        
        self.weather_system.apply_environment(player_state.active(), enemy_state.active())
        self.weather_system.apply_environment(enemy_state.active(), player_state.active())
        
        self.weather_system.tick()
        
        for p in player_state.pokemons:
            for skill in p.cooldowns:
                if p.cooldowns[skill] > 0:
                    p.cooldowns[skill] -= 1
        
        for p in enemy_state.pokemons:
            for skill in p.cooldowns:
                if p.cooldowns[skill] > 0:
                    p.cooldowns[skill] -= 1
        
        if player_state.active().energy < 10:
            player_state.active().add_energy(1)
        if enemy_state.active().energy < 10:
            enemy_state.active().add_energy(1)
        
        if player_state.active().is_fainted():
            self.mana_system.on_faint(player_state, player_state.active(), True)
            player_state.remove_fainted()
        
        if enemy_state.active().is_fainted():
            self.mana_system.on_faint(enemy_state, enemy_state.active(), True)
            enemy_state.remove_fainted()
        
        return logs