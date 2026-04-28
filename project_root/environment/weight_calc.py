from .loader import DataLoader

def calc_weight_bonus(skill_name: str, my_weight: float, enemy_weight: float) -> float:
    if skill_name == '吨位压制':
        if enemy_weight < my_weight:
            return 1.0 + (my_weight - enemy_weight) / max(my_weight, enemy_weight)
        return 1.0
    elif skill_name == '以重制重':
        if enemy_weight > my_weight:
            return 1.0 + (enemy_weight - my_weight) / max(my_weight, enemy_weight)
        return 1.0
    elif skill_name == '砂糖弹球':
        return 1.0 + (1.0 / max(my_weight, 1)) * 0.1
    return 1.0