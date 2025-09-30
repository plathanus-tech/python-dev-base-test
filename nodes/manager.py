from __future__ import annotations
from typing import List
from .node import Node


class NodeManager:
    nodes: List[Node]

    def __init__(self, nodes: List[Node]):
        if not isinstance(nodes, list):
            raise ValueError("nodes must be a list")
        if not all(isinstance(n, Node) for n in nodes):
            raise ValueError("nodes must contain Node instances")
        self.nodes = list(nodes)

    def __len__(self) -> int:
        return len(self.nodes)

    def __getitem__(self, index: int) -> Node:
        return self.nodes[index]

    def remove(self, node: Node) -> None:
        if node not in self.nodes:
            raise ValueError("node not managed")
        self.nodes.remove(node)

    def remove_cascade(self, node: Node) -> None:
        if node not in self.nodes:
            raise ValueError("node not managed")
        children_by_parent = {}
        for n in self.nodes:
            children_by_parent.setdefault(n.parent, []).append(n)
        to_remove = set()
        queue = [node.id]
        while queue:
            current_id = queue.pop(0)
            if current_id in to_remove:
                continue
            to_remove.add(current_id)
            for child in children_by_parent.get(current_id, []):
                queue.append(child.id)
        self.nodes = [n for n in self.nodes if n.id not in to_remove]
