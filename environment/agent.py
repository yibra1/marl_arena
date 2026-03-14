import random
from dataclasses import dataclass

@dataclass

class Position:
    x: int
    y: int

class Agent:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.position = Position(0,0)

    def set_position(self,x: int, y: int) -> None:
        self.position.x = x
        self.position.y = y

    def choose_action(self) -> tuple[int,int]:
        actions = [
            (0, 0),    # quedarse quieto
            (0, -1),   # arriba
            (0, 1),    # abajo
            (-1, 0),   # izquierda
            (1, 0),    # derecha
        ]
        return random.choice(actions)

    def __repr__(self)-> str:
        return f"{self.name}({self.role}) at ({self.position.x}, {self.position.y})"



class Hunter(Agent):
    def __init__(self, name: str):
        super().__init__(name=name, role="hunter")


class Hider(Agent):
    def __init__(self, name: str):
        super().__init__(name=name, role="hider")