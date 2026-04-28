from .loader import DataLoader

def calc_type_multiplier(skill_attr: str, defender_attrs: str) -> float:
    chart = DataLoader.get('attr_chart')['属性克制表']['克制关系']
    
    attrs = [a.strip() for a in defender_attrs.split(',')]
    multiplier = 1.0
    
    for attr in attrs:
        if skill_attr in chart and attr in chart[skill_attr].get('攻击克制', []):
            multiplier *= 2.0
        elif skill_attr in chart and attr in chart[skill_attr].get('攻击被抵抗', []):
            multiplier *= 0.5
    
    return max(0.25, min(4.0, multiplier))