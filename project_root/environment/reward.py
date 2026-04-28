class RewardCalculator:
    @staticmethod
    def calculate(events: list, player_state, enemy_state, done: bool, winner: str) -> float:
        reward = 0.0
        
        if done:
            if winner == 'player':
                reward += 100.0
            elif winner == 'enemy':
                reward -= 100.0
            return reward
        
        player_hp = player_state.active().current_hp / player_state.active().max_hp
        enemy_hp = enemy_state.active().current_hp / enemy_state.active().max_hp
        reward += (enemy_hp - player_hp) * 10
        
        player_mana = player_state.mana
        enemy_mana = enemy_state.mana
        reward += (enemy_mana - player_mana) * 5
        
        for event in events:
            if '造成' in event and '伤害' in event:
                reward += 1.0
            if '击败' in event:
                reward += 20.0
        
        return reward