# pathfinding class
import heapq
from pygame.math import Vector2

class pathfinding:
    # A* algorithm
    def find(self, start_node, end_node, nodes, max_iterations=500):
        open_nodes = []  # nodes that will be evaluated will be stored in this list
        closed_nodes = set()  # nodes that were evaluated will be stored in this list
        start_node.f_cost = 0
        heapq.heappush(open_nodes, (0, start_node.h_cost, id(start_node), start_node))  # add start node to the open list

        iterations = 0
        # check if openlist is still not empty
        while open_nodes:
            iterations += 1
            if iterations > max_iterations:
                return

            # set the current node to be the lowest f-cost or h-cost in the open list.
            # we still choose the neighbour node if it has a shorter h-cost, as it makes
            # the movement seem less calculated and more realistic.
            _, _, _, current_node = heapq.heappop(open_nodes)

            if current_node in closed_nodes:
                continue

            closed_nodes.add(current_node)  # add the current node in the closedList

            # if the current node is the end node, then break the loop
            if current_node.is_end:
                current_node.is_visited = False
                return self.retrace(current_node)

            # get the neighbours of the current node
            neighbours = self.get_neighbours(current_node, nodes)

            for neighbour in neighbours:
                # if neighbour is not traversable or it is in the closedlist,
                # then ignore this neighbour using "continue"
                if not neighbour.is_traversable or neighbour in closed_nodes:
                    continue

                # compute the distance between current_node and neighbour
                # also, add the existing current node's gcost to get the sum
                neighbour.g_cost = current_node.g_cost + self.get_distance(current_node, neighbour)

                # if neighbour is not in the openlist, then compute the heuristic costs
                if neighbour.g_cost < current_node.g_cost or neighbour not in [n for _, _, _, n in open_nodes]:
                    # compute the distance between neighbour and endNode
                    neighbour.h_cost = self.get_distance(neighbour, end_node)

                    # compute the sum of neighbour's gcost and hcost
                    neighbour.f_cost = neighbour.g_cost + neighbour.h_cost

                    # set current_node as neighbour's parent
                    neighbour.parent = current_node

                    # add neighbour to openlist for evaluation
                    heapq.heappush(open_nodes, (neighbour.f_cost, neighbour.h_cost, id(neighbour), neighbour)) # hcost is a tiebreaker

    # get neighbours of the given node
    @staticmethod
    def get_neighbours(node, nodes):
        neighbours = []
        for row_offset in range(-1, 2):
            for col_offset in range(-1, 2):
                if (col_offset == 0) != (row_offset == 0):
                    checkX = node.x + col_offset
                    checkY = node.y + row_offset
                    if len(nodes[0]) > checkX >= 0 and len(nodes) > checkY >= 0:
                        neighbours.append(nodes[int(round(checkY,0))][int(round(checkX, 0))])
        return neighbours

    # get the displacement between two given nodes.
    # I prefer to use euclidean pythagoras as it gives enemy movement more fluidity than abs(dy) + abs(dx).
    @staticmethod
    def get_distance(node1, node2):
        return (node1.x - node2.x) ** 2 + (node1.y - node2.y) ** 2

    # retrace the path from linked list
    @staticmethod
    def retrace(end_node):
        path = []
        node = end_node
        while node.parent is not None:
            path.append(Vector2(node.x, node.y))
            node = node.parent
        path.reverse()
        return path