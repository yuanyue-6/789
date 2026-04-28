class WeatherSystem:
    def __init__(self):
        self.current = None
        self.remaining = 0
    
    def set(self, weather_name: str, duration: int = 8):
        self.current = weather_name
        self.remaining = duration
    
    def tick(self):
        if self.current and self.remaining > 0:
            self.remaining -= 1
            if self.remaining <= 0:
                self.current = None
    
    def effects(self) -> dict:
        if not self.current:
            return {}
        
        if self.current == '雨天':
            return {'water_damage_bonus': 0.5}
        elif self.current == '沙暴':
            return {'ground_cost_half': True}
        elif self.current == '暴风雪':
            return {'freeze_effect': True}
        
        return {}
    
    def apply_environment(self, attacker, defender):
        if self.current == '暴风雪' and '冰' not in defender.base.get('属性', ''):
            from .mark_system import MarkSystem
            MarkSystem.apply_status(defender, '冻结', 2)