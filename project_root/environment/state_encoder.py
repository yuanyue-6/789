import numpy as np

class StateEncoder:
    VECTOR_DIM = 105
    
    @staticmethod
    def encode(player_state, enemy_state, weather, turn) -> np.ndarray:
        vector = np.zeros(StateEncoder.VECTOR_DIM, dtype=np.float32)
        
        active_p = player_state.active()
        active_e = enemy_state.active()
        
        ptr = 0
        
        vector[ptr:ptr+6] = np.array([
            active_p.current_hp / active_p.max_hp,
            active_p.stats['物攻'] / 1000,
            active_p.stats['魔攻'] / 1000,
            active_p.stats['物防'] / 1000,
            active_p.stats['魔防'] / 1000,
            active_p.stats['速度'] / 500
        ], dtype=np.float32)
        ptr += 6
        
        vector[ptr] = active_p.energy / 10
        ptr += 1
        
        vector[ptr] = player_state.mana / 4
        ptr += 1
        
        for i, p in enumerate(player_state.pokemons):
            vector[ptr] = 1.0 if i in player_state.alive_indices else 0.0
            ptr += 1
        
        vector[ptr:ptr+6] = np.array([
            active_e.current_hp / active_e.max_hp,
            active_e.stats['物攻'] / 1000,
            active_e.stats['魔攻'] / 1000,
            active_e.stats['物防'] / 1000,
            active_e.stats['魔防'] / 1000,
            active_e.stats['速度'] / 500
        ], dtype=np.float32)
        ptr += 6
        
        vector[ptr] = active_e.energy / 10
        ptr += 1
        
        vector[ptr] = enemy_state.mana / 4
        ptr += 1
        
        for i, p in enumerate(enemy_state.pokemons):
            vector[ptr] = 1.0 if i in enemy_state.alive_indices else 0.0
            ptr += 1
        
        weather_onehot = np.zeros(4)
        weather_idx = {'雨天': 1, '沙暴': 2, '暴风雪': 3}.get(weather, 0)
        weather_onehot[weather_idx] = 1.0
        vector[ptr:ptr+4] = weather_onehot
        ptr += 4
        
        vector[ptr] = turn / 300
        ptr += 1
        
        return vector