import networkx as nx
import matplotlib.pyplot as plt

# Create graph
G = nx.Graph()

# Add roads with distance
G.add_weighted_edges_from([
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2)
])

# Find shortest path
path = nx.shortest_path(G, source="A", target="E", weight="weight")
distance = nx.shortest_path_length(G, source="A", target="E", weight="weight")

print("Shortest Path:", path)
print("Total Distance:", distance)

# Draw graph
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True)
labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.show()
