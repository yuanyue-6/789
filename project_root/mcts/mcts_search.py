import math
import random
from copy import deepcopy

class MCTSNode:
    def __init__(self, state, parent=None, action=None):
        self.state = state
        self.parent = parent
        self.action = action
        self.children = []
        self.visits = 0
        self.reward = 0.0
    
    def uct_value(self, exploration_weight=1.414):
        if self.visits == 0:
            return float('inf')
        return (self.reward / self.visits) + exploration_weight * math.sqrt(math.log(self.parent.visits) / self.visits)

class MCTSSearch:
    def __init__(self, battle_engine, iterations=100):
        self.engine = battle_engine
        self.iterations = iterations
    
    def search(self, state) -> int:
        root = MCTSNode(state)
        
        for _ in range(self.iterations):
            node = self._select(root)
            reward = self._simulate(node)
            self._backpropagate(node, reward)
        
        best_child = max(root.children, key=lambda c: c.visits)
        return best_child.action
    
    def _select(self, node: MCTSNode) -> MCTSNode:
        while node.children:
            node = max(node.children, key=lambda c: c.uct_value())
        return node
    
    def _expand(self, node: MCTSNode):
        valid_actions = self.engine.get_valid_actions("player")
        for action in valid_actions:
            child_state = deepcopy(node.state)
            child = MCTSNode(child_state, node, action)
            node.children.append(child)
    
    def _simulate(self, node: MCTSNode) -> float:
        if node.visits == 0:
            self._expand(node)
        
        if not node.children:
            return 0.0
        
        child = random.choice(node.children)
        
        test_engine = deepcopy(self.engine)
        state, reward, done = test_engine.step(child.action, random.choice(test_engine.get_valid_actions("enemy")))
        
        while not done:
            player_action = random.choice(test_engine.get_valid_actions("player"))
            enemy_action = random.choice(test_engine.get_valid_actions("enemy"))
            state, r, done = test_engine.step(player_action, enemy_action)
            reward += r
        
        return reward
    
    def _backpropagate(self, node: MCTSNode, reward: float):
        while node:
            node.visits += 1
            node.reward += reward
            node = node.parent