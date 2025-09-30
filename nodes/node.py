from __future__ import annotations


class Node:
    id: int
    parent: int

    def __init__(self, id: int, parent: int):
        if not isinstance(id, int) or not isinstance(parent, int):
            raise ValueError("id and parent must be int")
        if parent == id:
            raise ValueError("parent cannot equal id")
        if parent > id:
            raise ValueError("parent cannot be greater than id")
        self.id = id
        self.parent = parent

    def __repr__(self) -> str:
        return f"Node({self.id}, {self.parent})"
