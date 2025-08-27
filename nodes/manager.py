# Create here the NodeManager Class
from nodes.node import Node
from copy import deepcopy
from typing import List

class NodeManager:
    nodes: List[Node]

    def __init__(self, nodes: List[Node]):
        if not isinstance(nodes, list) or not all(isinstance(n, Node) for n in nodes):
            raise ValueError("nodes deve ser uma lista de Node")
        self.nodes = deepcopy(nodes)

    def __getitem__(self, index: int) -> Node:
        return self.nodes[index]
    
    def __len__(self) -> int:
        return len(self.nodes)
    
    def remove (self, node: Node):
        if node not in self.nodes:
            raise ValueError("Node não encontrado")
        self.nodes.remove(node)
        return None
    
    def remove_cascade(self, node: Node):
        if not isinstance(node, Node):
            raise ValueError("node deve ser uma instância de Node")
        if node not in self.nodes:
            raise ValueError("Node não encontrado")
        to_remove = {node.id}
        removed_any = True
        while removed_any:
            removed_any = False
            for n in self.nodes:
                if n.parent in to_remove and n.id not in to_remove:
                    to_remove.add(n.id)
                    removed_any = True    
        self.nodes = [n for n in self.nodes if n.id not in to_remove]
        return None

    pass
