class Map:
    def __init__(self, filename=""):
        self.filename = filename

    # load map
    def load_map(self):
        with open(self.filename, 'r') as file:
            map = [y.strip() for y in file.readlines()]
        return map

    # change an element of the map <no implementation>
    def write_map(self, map):
        pass

    # save map <no implementation>
    def save_map(self, map):
        with open(self.filename, 'w') as file:
            file.write(map)