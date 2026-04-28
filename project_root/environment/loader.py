import json
import os

class DataLoader:
    DATA = {}
    
    @classmethod
    def load_all(cls):
        data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        
        cls.DATA['pokemon'] = cls._load_json(os.path.join(data_dir, 'pokemon', 'jingling.json'))
        cls.DATA['skills'] = cls._load_json(os.path.join(data_dir, 'skills', 'jineng.json'))
        cls.DATA['weights'] = cls._load_json(os.path.join(data_dir, 'pokemon', 'spirit_weights.json'))
        cls.DATA['attr_chart'] = cls._load_json(os.path.join(data_dir, 'formulas', 'attribute_chart.json'))
        cls.DATA['personality'] = cls._load_json(os.path.join(data_dir, 'pets', 'personality.json'))
        cls.DATA['iv'] = cls._load_json(os.path.join(data_dir, 'pets', 'iv_system.json'))
        cls.DATA['level'] = cls._load_json(os.path.join(data_dir, 'pets', 'level_bonus.json'))
        cls.DATA['leader'] = cls._load_json(os.path.join(data_dir, 'pets', 'leader_evolution.json'))
        cls.DATA['marks'] = cls._load_json(os.path.join(data_dir, 'mechanics', 'marks.json'))
        cls.DATA['weather'] = cls._load_json(os.path.join(data_dir, 'mechanics', 'weather.json'))
        cls.DATA['mana'] = cls._load_json(os.path.join(data_dir, 'mechanics', 'mana_system.json'))
        cls.DATA['resonance'] = cls._load_json(os.path.join(data_dir, 'mechanics', 'resonance_magic.json'))
        cls.DATA['refraction'] = cls._load_json(os.path.join(data_dir, 'skills', 'refraction.json'))
        cls.DATA['team_config'] = cls._load_json(os.path.join(data_dir, 'teams', 'team_config.json'))
        cls.DATA['battle_rules'] = cls._load_json(os.path.join(data_dir, 'mechanics', 'battle_rules.json'))
        cls.DATA['damage_formula'] = cls._load_json(os.path.join(data_dir, 'formulas', 'damage_formula.json'))
    
    @staticmethod
    def _load_json(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    @classmethod
    def get(cls, key: str):
        return cls.DATA.get(key, {})