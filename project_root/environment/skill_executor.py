from .mark_system import MarkSystem
from .damage import calc_damage

class SkillExecutor:
    def __init__(self, registry):
        self.registry = registry
    
    def execute(self, skill_name: str, attacker_state, defender_state, battle_context: dict) -> list:
        logs = []
        skill = self.registry.get(skill_name)
        
        if not skill:
            return logs
        
        attacker = attacker_state.active()
        defender = defender_state.active()
        
        if attacker.energy < skill.get('cost', 0):
            logs.append(f"{attacker.name}能量不足，无法使用{skill_name}")
            return logs
        
        attacker.energy -= skill.get('cost', 0)
        
        if skill['type'] in ['物攻', '魔攻']:
            damage = calc_damage(
                attacker.stats,
                defender.stats,
                skill,
                battle_context.get('is_first', False),
                1.0,
                battle_context.get('weather_mult', 1.0),
                battle_context.get('mark_mult', 1.0)
            )
            
            if skill.get('combo', 1) > 1:
                for _ in range(skill['combo']):
                    defender.take_damage(damage)
                    logs.append(f"{attacker.name}使用{skill_name}造成{damage}伤害")
            else:
                defender.take_damage(damage)
                logs.append(f"{attacker.name}使用{skill_name}造成{damage}伤害")
            
            if '吸血' in skill.get('effects', []):
                heal = int(damage * 0.3)
                attacker.heal(heal)
                logs.append(f"{attacker.name}吸血回复{heal}生命")
        
        elif skill['type'] == '状态':
            for effect in skill.get('effects', []):
                if effect['type'] == 'burn':
                    MarkSystem.apply_status(defender, '灼烧', effect.get('value', 1))
                    logs.append(f"{defender.name}获得{effect.get('value', 1)}层灼烧")
                elif effect['type'] == 'freeze':
                    MarkSystem.apply_status(defender, '冻结', effect.get('value', 1))
                    logs.append(f"{defender.name}获得{effect.get('value', 1)}层冻结")
                elif effect['type'] == 'poison':
                    MarkSystem.apply_status(defender, '中毒', effect.get('value', 1))
                    logs.append(f"{defender.name}获得{effect.get('value', 1)}层中毒")
                elif effect['type'] == 'paralysis':
                    MarkSystem.apply_status(defender, '寄生', 1)
                    logs.append(f"{defender.name}被寄生")
                elif effect['type'] == 'heal':
                    heal = int(attacker.max_hp * effect.get('value', 0.3))
                    attacker.heal(heal)
                    logs.append(f"{attacker.name}回复{heal}生命")
                elif effect['type'] == 'energy_heal':
                    attacker.add_energy(effect.get('value', 1))
                    logs.append(f"{attacker.name}回复{effect.get('value', 1)}能量")
        
        elif skill['type'] == '防御':
            reduction = skill.get('reduction', 0.7)
            logs.append(f"{attacker.name}使用{skill_name}，减伤{int(reduction * 100)}%")
        
        return logs