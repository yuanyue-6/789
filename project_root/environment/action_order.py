import random

def resolve_order(player_action: dict, enemy_action: dict, player_speed: float, enemy_speed: float) -> str:
    player_is_switch = player_action.get('type') == 'switch'
    enemy_is_switch = enemy_action.get('type') == 'switch'
    
    if player_is_switch and not enemy_is_switch:
        return 'player_first'
    if enemy_is_switch and not player_is_switch:
        return 'enemy_first'
    
    player_is_defense = player_action.get('skill_type') == '防御'
    enemy_is_attack = enemy_action.get('skill_type') in ['物攻', '魔攻', '状态']
    
    if player_is_defense and enemy_is_attack:
        return 'enemy_first'
    
    enemy_is_defense = enemy_action.get('skill_type') == '防御'
    player_is_attack = player_action.get('skill_type') in ['物攻', '魔攻', '状态']
    
    if enemy_is_defense and player_is_attack:
        return 'player_first'
    
    if player_speed > enemy_speed:
        return 'player_first'
    elif enemy_speed > player_speed:
        return 'enemy_first'
    else:
        return random.choice(['player_first', 'enemy_first'])