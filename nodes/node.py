# Create here the Node Class


class Node:

    id: int
    parent: int
    
    def __init__(self, id: int, parent: int):
        if not isinstance(id, int) or not isinstance(parent, int):
            raise ValueError("Os campos de Id e Parent devem ser inteiros.")
    
        if parent > id:
            raise ValueError("O campo de Parent não pode ser maior do que o valor de Id.")
        
        if parent == id:
            raise ValueError("Os campos de Parent e Id, não devem ser iguais.")
        
        self.id = id
        self.parent = parent
    
    def __repr__(self):
        return f"Node ({self.id}, {self.parent})"
