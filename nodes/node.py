class Node:
    id: int
    parent: int

    def __init__(self, id: int, parent: int):
        if not isinstance(id, int) or not isinstance(parent, int):
            raise ValueError("ID and Parent must be integers")
        if parent > id:
            raise ValueError("Parent must not be greater than ID")
        if parent == id:
            raise ValueError("Parent and ID must not be equal")
        
        self.id = id
        self.parent = parent

    def __repr__(self):
        return f"Node({self.id}, {self.parent})"
