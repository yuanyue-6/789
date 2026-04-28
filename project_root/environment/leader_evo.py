from .pokemon import Pokemon
from .loader import DataLoader

class LeaderEvo:
    @staticmethod
    def evolve(pokemon) -> Pokemon:
        leader_data = DataLoader.get('leader')['首领化系统']['进化列表']
        
        for entry in leader_data:
            if entry['原名'] == pokemon.name:
                new_base = pokemon.base.copy()
                new_base['名称'] = entry['首领化']
                new_base['种族值'] = entry['首领化种族总值']
                
                for stat, change in entry['种族值变化'].items():
                    if stat in new_base:
                        new_base[stat] = str(int(new_base[stat]) + change)
                
                new_base['特性'] = entry['首领化特性']
                
                new_skills = pokemon.skills.copy()
                
                if pokemon.name == '白金独角兽':
                    all_skills = [s['技能名称'] for s in DataLoader.get('skills')]
                    while len(new_skills) < 7:
                        skill = __import__('random').choice(all_skills)
                        if skill not in new_skills:
                            new_skills.append(skill)
                
                evolved = Pokemon(
                    name=entry['首领化'],
                    base=new_base,
                    personality=pokemon.personality,
                    iv={'HP': 0, '物攻': 0, '魔攻': 0, '物防': 0, '魔防': 0, '速度': 0},
                    skills=new_skills,
                    bloodline=pokemon.bloodline,
                    is_leader=True
                )
                
                evolved.current_hp = pokemon.current_hp
                evolved.energy = pokemon.energy
                
                return evolved
        
        return pokemon