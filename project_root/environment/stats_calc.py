from .loader import DataLoader

def calc_stats(base_data: dict, personality: str, iv: dict) -> dict:
    level_bonus = DataLoader.get('level')['满级属性加成']['总加成']
    
    stats = {
        'HP': int(base_data.get('生命', 0)) + level_bonus['HP'] + iv.get('HP', 0),
        '物攻': int(base_data.get('物攻', 0)) + level_bonus['物攻'] + iv.get('物攻', 0),
        '魔攻': int(base_data.get('魔攻', 0)) + level_bonus['魔攻'] + iv.get('魔攻', 0),
        '物防': int(base_data.get('物防', 0)) + level_bonus['物防'] + iv.get('物防', 0),
        '魔防': int(base_data.get('魔防', 0)) + level_bonus['魔防'] + iv.get('魔防', 0),
        '速度': int(base_data.get('速度', 0)) + level_bonus['速度'] + iv.get('速度', 0)
    }
    
    personalities = DataLoader.get('personality')['性格系统']['性格列表']
    for p in personalities:
        if p['名称'] == personality:
            stats[p['加成']['属性']] = int(stats[p['加成']['属性']] * p['加成']['修正'])
            stats[p['削弱']['属性']] = int(stats[p['削弱']['属性']] * p['削弱']['修正'])
            break
    
    return stats