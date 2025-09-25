from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True, eq=True)
class Node:
    # tipagem...
    id: int
    parent: int

    def __post_init__(self) -> None:
        # Tipos obrigatórios inteiros
        if not isinstance(self.id, int) or not isinstance(self.parent, int):
            raise ValueError("id e parent precisa ser inteiros")

        # Restrições, não pode ser maior ou igual ao id
        if self.parent > self.id:
            raise ValueError("parent não pode ser maior que o id")

        if self.parent == self.id:
            raise ValueError("parent não pode ser igual o id")

    def __repr__(self) -> str:
        # formato de instanciação: Node(2, 1)
        return f"Node({self.id}, {self.parent})"