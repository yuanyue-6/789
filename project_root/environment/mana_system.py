from .loader import DataLoader

class ManaSystem:
    @staticmethod
    def on_faint(team_state, fainted_pokemon, killed_by_enemy: bool):
        mana_data = DataLoader.get('mana')['魔力系统']
        
        pokemon_name = fainted_pokemon.name
        special_effects = mana_data.get('特殊效果', {})
        
        base_cost = mana_data['普通力竭损失']
        
        if '诈死' in special_effects:
            if pokemon_name in special_effects['诈死']['涉及精灵']:
                base_cost = 0
        
        if '飓风' in special_effects and killed_by_enemy:
            if pokemon_name in special_effects['飓风']['涉及精灵']:
                base_cost += 1
        
        if '付给恶魔的赎价' in special_effects:
            if pokemon_name in special_effects['付给恶魔的赎价']['涉及精灵']:
                if killed_by_enemy:
                    base_cost += 1
        
        team_state.mana -= base_cost
        
        if '欲坠千金' in special_effects:
            if pokemon_name in special_effects['欲坠千金']['涉及精灵']:
                team_state.mana = 0