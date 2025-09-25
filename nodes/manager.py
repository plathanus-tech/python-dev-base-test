from __future__ import annotations
from typing import List
from .node import Node

class NodeManager:
    # Tipagem explícita do atributo exigida pelo enunciado
    nodes: List[Node]

    def __init__(self, nodes: List[Node]):
        # Deve receber uma lista/iterável de Node e não mutar o argumento
        try:
            copied = list(nodes)
        except TypeError as exc:
            raise ValueError("nodes must be an iterable of Node") from exc

        if not all(isinstance(n, Node) for n in copied):
            raise ValueError("all items must be Node instances")

        # Cópia defensiva — não muta a lista recebida
        self.nodes = copied.copy()

    def __len__(self) -> int:
        return len(self.nodes)

    def __getitem__(self, index: int) -> Node:
        return self.nodes[index]

    def _ensure_exists(self, node: Node) -> None:
        if node not in self.nodes:
            raise ValueError("node not found")

    def remove(self, node: Node) -> None:
        """
        Remove apenas o Node informado; não toca nos filhos.
        """
        self._ensure_exists(node)
        self.nodes.remove(node)

    def remove_cascade(self, node: Node) -> None:
        """
        Remove o Node informado e todos os seus descendentes (filhos, netos, ...).
        """
        self._ensure_exists(node)

        # Mapa parent -> [children ids]
        parent_to_children = {}
        for n in self.nodes:
            parent_to_children.setdefault(n.parent, []).append(n.id)

        # BFS pelos descendentes a partir do id do nó raiz a ser removido
        to_remove_ids = set()
        queue = [node.id]
        while queue:
            current = queue.pop(0)
            if current in to_remove_ids:
                continue
            to_remove_ids.add(current)
            for child_id in parent_to_children.get(current, []):
                queue.append(child_id)

        # Filtra todos os nós com ids marcados para remoção
        self.nodes = [n for n in self.nodes if n.id not in to_remove_ids]
