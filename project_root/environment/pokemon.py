from .stats_calc import calc_stats

class Pokemon:
    def __init__(self, name: str, base: dict, personality: str, iv: dict,
                 skills: list, bloodline: str, is_leader: bool = False):
        self.name = name
        self.base = base
        self.personality = personality
        self.bloodline = bloodline
        self.is_leader = is_leader
        
        self.stats = calc_stats(base, personality, iv)
        self.max_hp = self.stats['HP']
        self.current_hp = self.max_hp
        self.energy = 10
        
        self.skills = skills
        self.cooldowns = {}
        self.permanent_power = {}
        
        self.buff_mark = None
        self.debuff_mark = None
        self.status_marks = {}
        
        self.is_charging = False
        self.charge_skill = None
        self.first_action = True
        self.entry_count = 0
    
    def take_damage(self, damage: int) -> bool:
        self.current_hp = max(0, self.current_hp - damage)
        return self.current_hp <= 0
    
    def heal(self, amount: int):
        self.current_hp = min(self.max_hp, self.current_hp + amount)
    
    def add_energy(self, amount: int):
        self.energy = min(10, max(0, self.energy + amount))
    
    def spend_energy(self, amount: int) -> bool:
        if self.energy >= amount:
            self.energy -= amount
            return True
        return False
    
    def is_fainted(self) -> bool:
        return self.current_hp <= 0