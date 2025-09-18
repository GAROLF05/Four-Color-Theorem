'''
TOPICS IN ADVANCED MATHEMATICS

Clara Goussanou
Nameer Hanif
Lauren Zhou

Instructor Mariah Hamel
EPREUVE-SYNTHESE
'''

# Graph Logic Implementation
class graph(object):
    '''Class to implement a graph'''
    def __init__(self, v):
        self.v = v
        self.num_edges = 0
        # Adjacent vertices of each vertex (starting from 0, total of v)
        self.ladj = []
        for v in range(self.v):
            self.ladj.append([])
        
        # Dictionary associating each vertex with each color
        self.colors = {}
        for v in range(self.v):
            self.colors[v] = None
        
        # Dictionary of a histogram of each color
        # This is a key implementation of the Four-Color Theorem
        x = ('red', 'green', 'blue', 'yellow')
        self.hcolors = dict.fromkeys(x, 0)
    
    def adj(self, v):
        return self.ladj[v].copy()
    
    def __str__(self):
        result = ""
        result += "{} vertices, {} edges\n".format(self.v, self.num_edges)
        for v in range(self.v):
            result += str(v) + ': '
            for w in self.ladj[v]:
                result += str(w) + ' '
            result += '\n'
        return result
    
    def addEdge(self, v, w):
        if (v < self.v) and (w < self.v):
            self.ladj[v].append(w)
            self.ladj[w].append(v)
            self.num_edges += 1
    
    def lst_colors(self):
        return self.colors
    
    def color_vertex(self, v, color):
        self.colors[v] = color
        self.hcolors[color] += 1
    
    def color_histogram(self):
        return self.hcolors
    
    def vertex(self):
        return self.v


# Create the graph from a file input
file_name = input("Please input a file name: ")
fp = open(file_name)
V = int(fp.readline())
map_graph = graph(int(V))
for line in fp:
    line = line.strip()
    lst = line.split()
    map_graph.addEdge(int(lst[0]), int(lst[1]))

# Greedy Coloring Algorithm
# Color first vertex with a color
map_graph.color_vertex(0, 'red')
# For the rest of the vertices
for i in range(1, map_graph.vertex()):
    # Get the adjacent vertices
    adj = map_graph.adj(i)
    # Get their colors, these are colors that we can't use
    adj_colors = []
    for j in adj:
        c = map_graph.lst_colors()[j]
        adj_colors.append(c)
    # Narrow it down to the colors that we can use
    # This is a key implementation of the Four-Color Theorem
    possibilities = ['red', 'green', 'blue', 'yellow']
    for c in adj_colors:
        if c in possibilities:
            possibilities.remove(c)
    # Color the vertex with the least used color in the colors that we can use (avoid using a new color)
    psbl_histogram = {}
    for choice in possibilities:
        n = map_graph.color_histogram()[choice]
        psbl_histogram[choice] = n
    l = sorted(list(psbl_histogram.values()))
        # is there a minimum that isn't 0 (that isn't a new color)
    for ind in range(len(l)):
        if l[ind] != 0:
            min = l[ind]
            break
    if l == [0] * len(l):
        min = 0
    index = list(psbl_histogram.values()).index(min)
    col = list(psbl_histogram.keys())[index]
    map_graph.color_vertex(i, col)


print(map_graph)
print(map_graph.lst_colors())

# Visual Graph Implementation
import matplotlib.pyplot as plt
import networkx as nx

G = nx.Graph()
for i in range(map_graph.vertex()):
    G.add_node(i)
    for j in map_graph.adj(i):
        G.add_edge(i, j)
nx.draw(G, nodelist=list(range(map_graph.vertex())), node_color=list(map_graph.lst_colors().values()), with_labels=True)
plt.show()
