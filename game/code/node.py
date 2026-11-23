from pygame.math import Vector2
from pathfinding import pathfinding

NON_TRAVERSABLE_MARKS = {'#', '^', 'T', '$'}

# singular node class
class Node(Vector2):
    def __init__(self, pos_vector, mark=''):
        super().__init__(pos_vector.x, pos_vector.y)
    
        self.mark = mark
        self.reset()

    # reset node data
    def reset(self):
        self.g_cost, self.h_cost, self.f_cost = 0, 0, 0
        self.is_start = False
        self.is_end = False
        self.is_traversable = True
        self.parent = None

    # magic method as sets are better for lookup time complexity, hashes are needed.
    # Vector2 is not hashable by default so this fixes it.
    def __hash__(self):
        return hash((self.x, self.y))

# node group class
class Nodes:
    def __init__(self, map, block_size, node_grid = None):
        self.map = map
        self.block_size = block_size
        self.nodes = node_grid if node_grid else [] # primary attribute
        self.pathfinding = pathfinding()
        if not node_grid:
            self.generate_nodes()
        self.generate_walls()

    # set start node
    def set_start_node(self, vector):
        node = self.nodes[round(vector.y)][round(vector.x)]
        node.is_start = True
        node.is_traversable = False
        return node

    # set target node
    def set_end_node(self, vector):
        node = self.nodes[round(vector.y)][round(vector.x)]
        node.is_end = True
        return node

    # use queue system to avoid simultaneous requests (like serialisation to prevent concurrent access to databases)
    def request_path(self, multi_startpos, end_pos):
        paths = []
        size = len(multi_startpos)
        for i in range(0, size):
            paths.append(self.find_path(multi_startpos[i], end_pos))
            self.reset()
        return paths

    # use A-star algorithm to find the path for special nodes
    def find_path(self, start, end):
        try:
            start_node = self.set_start_node(start)
            end_node = self.set_end_node(end)
            self.pathfinding.find(start_node, end_node, self.nodes)
            path = self.pathfinding.retrace(end_node)
            return path
        except Exception as e:
            print(f"Pathfinding error: {e}")  # don't swallow errors silently!! it happened way too much here
            return [] # returns the next node to traverse to
        finally:
            self.reset()  # always reset after

    # reset all nodes
    def reset(self):
        for y in range(0, len(self.nodes)):
            for x in range(0, len(self.nodes[0])):
                self.nodes[y][x].reset()
        self.generate_walls()

    # assigns a non-traversable property to some nodes by determining the symbol from the map
    def generate_walls(self):
        for y in range(0, len(self.nodes)):
            for x in range(0, len(self.nodes[0])):
                if self.nodes[y][x].mark in NON_TRAVERSABLE_MARKS:
                    self.nodes[y][x].is_traversable = False

    # retrieves total size of the 2d list of map nodes
    @property
    def get_nodes_size(self):
        return len(self.nodes[0]), len(self.nodes)

    @staticmethod
    def get_radial_nodes(sprite, nodes, r):
        cx, cy = round(sprite.gridpos.x), round(sprite.gridpos.y)
        return [
            nodes.nodes[cy + dy][cx + dx]
            for dy in range(-r, r + 1)
            for dx in range(-r, r + 1)
            if 0 <= cy + dy < len(nodes.nodes)
               and 0 <= cx + dx < len(nodes.nodes[0])
               and dx ** 2 + dy ** 2 <= r ** 2
        ]

    # generates nodes by reading map data
    def generate_nodes(self):
        for y in range(0, len(self.map)):
            y_vals = []
            for x in range(0, len(self.map[0])):
                y_vals.append(Node(Vector2(x,y), mark=self.map[y][x]))
            self.nodes.append(y_vals)