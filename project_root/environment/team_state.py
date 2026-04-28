from .pokemon import Pokemon

class TeamState:
    def __init__(self, pokemons: list, starter_index: int = 0):
        self.pokemons = pokemons
        self.active_index = starter_index
        self.mana = 4
        self.alive_indices = list(range(len(pokemons)))
    
    def active(self) -> Pokemon:
        if 0 <= self.active_index < len(self.pokemons):
            return self.pokemons[self.active_index]
        return None
    
    def switch(self, index: int) -> bool:
        if index in self.alive_indices and index != self.active_index:
            self.active_index = index
            return True
        return False
    
    def force_switch(self) -> bool:
        if self.active().is_fainted() and self.alive_indices:
            self.active_index = self.alive_indices[0]
            return True
        return False
    
    def is_defeated(self) -> bool:
        return self.mana <= 0 or not self.alive_indices
    
    def remove_fainted(self):
        if self.active().is_fainted():
            if self.active_index in self.alive_indices:
                self.alive_indices.remove(self.active_index)
            self.mana -= 1