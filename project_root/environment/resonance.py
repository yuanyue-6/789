from .loader import DataLoader

class ResonanceSystem:
    def __init__(self, magic_name: str):
        self.name = magic_name
        self.wish_used = 0
        self.wish_cooldown = 0
        
        magic_data = DataLoader.get('resonance')['共鸣魔法系统']['所有共鸣魔法']
        self.config = magic_data.get(magic_name, {})
    
    def can_use(self) -> bool:
        if self.name == '愿力强化':
            max_uses = self.config.get('每局使用次数', 2)
            cooldown = self.config.get('冷却回合', 3)
            return self.wish_used < max_uses and self.wish_cooldown == 0
        elif self.name == '进化之力':
            return self.wish_used < 1
        
        return False
    
    def use(self, target, battle_context: dict) -> list:
        logs = []
        
        if self.name == '愿力强化':
            target.skills[0] = '愿力冲击'
            self.wish_used += 1
            self.wish_cooldown = 3
            logs.append(f"{target.name}获得愿力冲击")
        
        elif self.name == '进化之力':
            from .leader_evo import LeaderEvo
            evolved = LeaderEvo.evolve(target)
            logs.append(f"{target.name}进化为{evolved.name}")
            self.wish_used += 1
        
        return logs
    
    def tick(self):
        if self.wish_cooldown > 0:
            self.wish_cooldown -= 1