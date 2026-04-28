class MarkSystem:
    @staticmethod
    def apply_status(pokemon, mark_name: str, layers: int):
        if mark_name == '灼烧':
            if '火' in pokemon.base.get('属性', ''):
                return
            if '灼烧' not in pokemon.status_marks:
                pokemon.status_marks['灼烧'] = 0
            pokemon.status_marks['灼烧'] += layers
        elif mark_name == '中毒':
            if '毒' in pokemon.base.get('属性', ''):
                return
            if '中毒' not in pokemon.status_marks:
                pokemon.status_marks['中毒'] = 0
            pokemon.status_marks['中毒'] += layers
        elif mark_name == '寄生':
            if '草' in pokemon.base.get('属性', ''):
                return
            pokemon.status_marks['寄生'] = layers
        elif mark_name == '冻结':
            if '冰' in pokemon.base.get('属性', ''):
                return
            if '冻结' not in pokemon.status_marks:
                pokemon.status_marks['冻结'] = 0
            pokemon.status_marks['冻结'] += layers
    
    @staticmethod
    def apply_buff(pokemon, mark_name: str):
        pokemon.buff_mark = mark_name
    
    @staticmethod
    def apply_debuff(pokemon, mark_name: str):
        pokemon.debuff_mark = mark_name
    
    @staticmethod
    def tick_status(pokemon, enemy=None) -> list:
        logs = []
        
        if '灼烧' in pokemon.status_marks:
            damage = int(pokemon.max_hp * 0.02 * pokemon.status_marks['灼烧'])
            pokemon.take_damage(damage)
            pokemon.status_marks['灼烧'] = max(1, pokemon.status_marks['灼烧'] // 2)
            logs.append(f"{pokemon.name}受到灼烧伤害{damage}")
        
        if '中毒' in pokemon.status_marks:
            damage = int(pokemon.max_hp * 0.03 * pokemon.status_marks['中毒'])
            pokemon.take_damage(damage)
            logs.append(f"{pokemon.name}受到中毒伤害{damage}")
        
        if '寄生' in pokemon.status_marks and enemy:
            heal = int(pokemon.max_hp * 0.06 * pokemon.status_marks['寄生'])
            enemy.heal(heal)
            pokemon.take_damage(heal)
            logs.append(f"{pokemon.name}被寄生吸取{heal}生命")
        
        if '冻结' in pokemon.status_marks:
            freeze_percent = pokemon.status_marks['冻结'] * 0.05
            if pokemon.current_hp / pokemon.max_hp < freeze_percent:
                pokemon.take_damage(pokemon.current_hp)
                logs.append(f"{pokemon.name}被冻结致死")
        
        return logs
    
    @staticmethod
    def tick_slot_marks(pokemon) -> dict:
        effects = {}
        
        if pokemon.buff_mark == '蓄势印记':
            effects['power_bonus'] = 1.3
        
        if pokemon.buff_mark == '光合印记':
            effects['energy_regen'] = 1
        
        if pokemon.debuff_mark == '星陨印记':
            effects['meteor_damage'] = 30
        
        return effects