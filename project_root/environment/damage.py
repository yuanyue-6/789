from .type_chart import calc_type_multiplier
from .weight_calc import calc_weight_bonus

def calc_damage(attacker_stats: dict, defender_stats: dict, skill_info: dict,
                is_first: bool, trait_bonus: float, weather_mult: float,
                mark_mult: float) -> int:
    base_power = 50
    
    skill_attr = skill_info.get('属性', '')
    skill_type = skill_info.get('类型', '')
    
    if skill_type == '物攻':
        attack = attacker_stats.get('物攻', 0)
        defense = defender_stats.get('物防', 0)
    else:
        attack = attacker_stats.get('魔攻', 0)
        defense = defender_stats.get('魔防', 0)
    
    type_mult = calc_type_multiplier(skill_attr, defender_stats.get('属性', ''))
    
    same_type_bonus = 1.25 if skill_attr in attacker_stats.get('属性', '') else 1.0
    
    weight_bonus = calc_weight_bonus(skill_info.get('技能名称', ''), 
                                    attacker_stats.get('体重', 0), 
                                    defender_stats.get('体重', 0))
    
    total_mult = type_mult * same_type_bonus * trait_bonus * weather_mult * mark_mult * weight_bonus
    
    if is_first:
        total_mult *= 1.2
    
    damage = int((attack / defense) * base_power * total_mult)
    
    return max(1, damage)