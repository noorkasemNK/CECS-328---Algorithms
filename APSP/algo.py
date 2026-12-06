import networkx as nx
import re

def load_graph(file_path):
    G = nx.Graph()
    with open(file_path, 'r') as f:
        content = f.read()

        edges = re.findall(r'\{(\d+),\s*(\d+),\s*(\d+)\}', content)
        for u, v, w in edges:
            G.add_edge(int(u), int(v), weight=int(w))
    return G

def get_shortest_paths(G, pairs):
    results = {}
    for start, end in pairs:
        try:
            length = nx.dijkstra_path_length(G, source=start, target=end, weight='weight')
            results[(start, end)] = length
        except nx.NetworkXNoPath:
            results[(start, end)] = "No path found"
    return results

graph = load_graph('graph.txt')
pairs_to_find = [
    (970, 374), (96, 116), (793, 942), (90, 103), (370, 316),
    (642, 8), (69, 374), (253, 727), (374, 116), (265, 509)
]

distances = get_shortest_paths(graph, pairs_to_find)

for pair, dist in distances.items():
    print(f"Shortest path from {pair[0]} to {pair[1]}: {dist}")