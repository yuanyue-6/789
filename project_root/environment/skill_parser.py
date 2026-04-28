import re

class SkillParser:
    @staticmethod
    def parse_all(skills_data: list) -> dict:
        parsed = {}
        for skill in skills_data:
            name = skill['技能名称']
            parsed[name] = SkillParser.parse_one(skill)
        return parsed
    
    @staticmethod
    def parse_one(skill: dict) -> dict:
        desc = skill.get('技能描述', '')
        result = {
            'name': skill['技能名称'],
            'attribute': skill['属性'],
            'cost': int(skill['耗能']),
            'type': skill['类型'],
            'base_power': 50,
            'effects': []
        }
        
        if '连击' in desc:
            match = re.search(r'(\d+)连击', desc)
            if match:
                result['combo'] = int(match.group(1))
                result['effects'].append({'type': 'combo', 'value': int(match.group(1))})
        
        if '应对' in desc:
            result['counter'] = True
            result['effects'].append({'type': 'counter'})
        
        if '打断' in desc:
            result['interrupt'] = True
            result['effects'].append({'type': 'interrupt'})
        
        if '灼烧' in desc:
            match = re.search(r'(\d+)层灼烧', desc)
            if match:
                result['effects'].append({'type': 'burn', 'value': int(match.group(1))})
        
        if '冻结' in desc:
            match = re.search(r'(\d+)层冻结', desc)
            if match:
                result['effects'].append({'type': 'freeze', 'value': int(match.group(1))})
        
        if '中毒' in desc:
            match = re.search(r'(\d+)层中毒', desc)
            if match:
                result['effects'].append({'type': 'poison', 'value': int(match.group(1))})
        
        if '寄生' in desc:
            result['effects'].append({'type': 'paralysis'})
        
        if '回复' in desc:
            match = re.search(r'回复(\d+)%生命', desc)
            if match:
                result['effects'].append({'type': 'heal', 'value': int(match.group(1)) / 100})
        
        if '能量' in desc:
            if '回复' in desc:
                match = re.search(r'回复(\d+)能量', desc)
                if match:
                    result['effects'].append({'type': 'energy_heal', 'value': int(match.group(1))})
        
        if '减伤' in desc:
            match = re.search(r'减伤(\d+)%', desc)
            if match:
                result['reduction'] = int(match.group(1)) / 100
        
        if '先手' in desc:
            match = re.search(r'先手([+-]\d+)', desc)
            if match:
                result['priority'] = int(match.group(1))
        
        return result