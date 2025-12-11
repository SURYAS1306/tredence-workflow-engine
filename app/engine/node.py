class Node:
    def __init__(self, name, fn, next_node=None, condition=None, loop=False):
        self.name = name
        self.fn = fn
        self.next_node = next_node
        self.condition = condition
        self.loop = loop
