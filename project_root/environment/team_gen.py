import random
from .pokemon import Pokemon
from .loader import DataLoader

class TeamGenerator:
    @staticmethod
    def player_team() -> list:
        team = []
        
        config = DataLoader.get('team_config')['队伍配置规则']['玩家固定精灵']
        base_pokemon = next((p for p in DataLoader.get('pokemon') if p['名称'] == config['名称']), None)
        
        if base_pokemon:
            iv = {k: v for k, v in config['个体值'].items()}
            team.append(Pokemon(
                name=config['名称'],
                base=base_pokemon,
                personality=config['性格'],
                iv=iv,
                skills=config['技能'],
                bloodline=config['血脉'],
                is_leader=False
            ))
        
        attr_requirements = DataLoader.get('team_config')['队伍配置规则']['玩家随从精灵']['属性要求']
        
        for attr in attr_requirements:
            pokemon = TeamGenerator._random_pokemon(attribute_filter=attr)
            if pokemon:
                team.append(pokemon)
        
        return team
    
    @staticmethod
    def enemy_team() -> list:
        team = []
        for _ in range(6):
            pokemon = TeamGenerator._random_pokemon()
            if pokemon:
                team.append(pokemon)
        return team
    
    @staticmethod
    def _random_pokemon(attribute_filter: str = None, allow_bloodline: bool = True) -> Pokemon:
        pokemon_list = DataLoader.get('pokemon')
        
        if attribute_filter:
            filtered = [p for p in pokemon_list if attribute_filter[:-1] in p['属性']]
            if not filtered:
                return None
            base = random.choice(filtered)
        else:
            base = random.choice(pokemon_list)
        
        personality = TeamGenerator._random_personality()
        iv = TeamGenerator._random_iv()
        skills = TeamGenerator._random_skills(base['属性'].split(','))
        bloodline = random.choice([a.strip() for a in base['属性'].split(',')]) if allow_bloodline else '无'
        
        return Pokemon(
            name=base['名称'],
            base=base,
            personality=personality,
            iv=iv,
            skills=skills,
            bloodline=bloodline
        )
    
    @staticmethod
    def _random_skills(attributes: list) -> list:
        skills_data = DataLoader.get('skills')
        available = []
        
        for attr in attributes:
            attr = attr.strip() + '系'
            available.extend([s['技能名称'] for s in skills_data if s['属性'] == attr])
        
        if len(available) < 4:
            available.extend([s['技能名称'] for s in skills_data if s['属性'] == '普通系'])
        
        return random.sample(available, min(4, len(available)))
    
    @staticmethod
    def _random_personality() -> str:
        personalities = DataLoader.get('personality')['性格系统']['性格列表']
        return random.choice(personalities)['名称']
    
    @staticmethod
    def _random_iv() -> dict:
        stats = ['HP', '物攻', '魔攻', '物防', '魔防', '速度']
        selected = random.sample(stats, 3)
        return {stat: 10 for stat in selected}