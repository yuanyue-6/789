from .skill_parser import SkillParser

class SkillRegistry:
    def __init__(self, skills_data: list):
        self.parsed = SkillParser.parse_all(skills_data)
    
    def get(self, skill_name: str) -> dict:
        return self.parsed.get(skill_name, {})
    
    def is_available(self, pokemon, skill_name: str) -> bool:
        skill = self.get(skill_name)
        if not skill:
            return False
        
        if pokemon.energy < skill.get('cost', 0):
            return False
        
        if skill_name in pokemon.cooldowns and pokemon.cooldowns[skill_name] > 0:
            return False
        
        return True