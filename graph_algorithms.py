import xml.etree.ElementTree as ET
from collections import defaultdict, deque
import heapq

# Load the graph data from GraphML XML
tree = ET.parse('graph.graphml')
root = tree.getroot()

# Find the graph element
graph = root.find('.//graph')

# Extract nodes
nodes = {}
for node in graph.findall('.//node'):
    node_id = int(node.get('id')) + 1
    main_text = node.get('mainText')
    nodes[node_id] = main_text

# Extract edges
edges = []
for edge in graph.findall('.//edge'):
    source = int(edge.get('source')) + 1
    target = int(edge.get('target')) + 1
    weight = float(edge.get('weight'))
    edges.append({'source': source, 'target': target, 'weight': weight})

# Build adjacency list
adj = defaultdict(list)
for edge in edges:
    u, v, w = edge['source'], edge['target'], edge['weight']
    adj[u].append((v, w))
    adj[v].append((u, w))  # undirected

# BFS
def bfs(start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    order = [start]
    while queue:
        u = queue.popleft()
        for v, _ in sorted(adj[u]):
            if v not in visited:
                visited.add(v)
                queue.append(v)
                order.append(v)
    return order

# DFS
def dfs(start):
    visited = set()
    order = []
    def dfs_util(u):
        visited.add(u)
        order.append(u)
        for v, _ in sorted(adj[u]):
            if v not in visited:
                dfs_util(v)
    dfs_util(start)
    return order

# Dijkstra
def dijkstra(start):
    dist = {node: float('inf') for node in adj}
    dist[start] = 0
    prev = {node: None for node in adj}
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]: continue
        for v, w in sorted(adj[u]):
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                prev[v] = u
                heapq.heappush(pq, (dist[v], v))
    paths = {}
    for node in dist:
        if node == start: continue
        path = []
        current = node
        while current is not None:
            path.append(current)
            current = prev[current]
        path.reverse()
        paths[node] = (path, dist[node])
    return paths

# Kruskal's MST
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n + 2))
        self.rank = [0] * (n + 2)

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px != py:
            if self.rank[px] < self.rank[py]:
                self.parent[px] = py
            elif self.rank[px] > self.rank[py]:
                self.parent[py] = px
            else:
                self.parent[py] = px
                self.rank[px] += 1
            return True
        return False

def kruskal():
    edges_sorted = sorted(edges, key=lambda e: e['weight'])
    uf = UnionFind(21)
    mst_edges = []
    total_weight = 0
    for edge in edges_sorted:
        u, v, w = edge['source'], edge['target'], edge['weight']
        if uf.union(u, v):
            mst_edges.append((u, v, w))
            total_weight += w
    return mst_edges, total_weight

# Prim's MST
def prim(fixed_start=1):
    visited = set([fixed_start])
    mst_edges = []
    total_weight = 0
    pq = [(w, fixed_start, v) for v, w in sorted(adj[fixed_start])]
    heapq.heapify(pq)
    while pq:
        w, u, v = heapq.heappop(pq)
        if v in visited: continue
        visited.add(v)
        mst_edges.append((u, v, w))
        total_weight += w
        for nei, nw in sorted(adj[v]):
            if nei not in visited:
                heapq.heappush(pq, (nw, v, nei))
    return mst_edges, total_weight

# Main execution
start = 1
with open('output.txt', 'w', encoding='utf-8') as f:
    f.write("BFS Traversal Order: " + str(bfs(start)) + "\n")
    f.write("\nDFS Traversal Order: " + str(dfs(start)) + "\n")

    dijkstra_paths = dijkstra(start)
    f.write("\nDijkstra Shortest Paths from " + str(start) + ":\n")
    for node, (path, dist) in dijkstra_paths.items():
        f.write(f"To {node}: Path - {' -> '.join(map(str, path))}, Distance - {dist}\n")

    kruskal_edges, kruskal_weight = kruskal()
    f.write("\nKruskal's MST Edges: " + str(kruskal_edges) + "\n")
    f.write("Total Weight: " + str(kruskal_weight) + "\n")

    prim_edges, prim_weight = prim()
    f.write("\nPrim's MST Edges from " + str(start) + ": " + str(prim_edges) + "\n")
    f.write("Total Weight: " + str(prim_weight) + "\n")
