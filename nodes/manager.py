# Create here the NodeManager Class
from .node import Node
from typing import List


class NodeManager:

    nodes: List[Node]

    def __init__(self, nodes: List[Node]):
        if not isinstance(nodes, list):
            raise ValueError("O Valor deve ser uma lista")
        
        for n in nodes:
            if not isinstance(n, Node):
                raise ValueError("Todos os itens devem pertencer a classe Node")
    
        self.nodes = list(nodes) 
    
    def __len__(self):
        return len(self.nodes)
    
    def __getitem__(self,index):
        return self.nodes[index]
    
    def remove(self, node: Node) -> None:
        if node not in self.nodes:
            raise ValueError("Node não encontrado")
        self.nodes.remove(node)
    
    def remove_cascade(self, node: Node) -> None:
        if node not in self.nodes:
            raise ValueError("Node não encontrado")
        
        self.nodes.remove(node)
        
        filhos = []

        for n in self.nodes:
            if n.parent == node.id:
                filhos.append(n)
        
        for filho in filhos:
            self.remove_cascade(filho)


