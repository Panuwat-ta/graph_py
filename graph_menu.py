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

# Main menu
def main():
    while True:
        print("\nเลือกอัลกอริธึมที่ต้องการ:")
        print("1. Shortest Path")
        print("2. Minimum Spanning Tree")
        print("0. ออก")
        choice = input("ป้อนตัวเลือก (0-2): ").strip()

        if choice == '0':
            break
        elif choice == '1':
            print("\nเลือกประเภท Shortest Path:")
            print("1 BFS")
            print("2 DFS")
            print("3 Dijkstra")
            sub_choice = input("ป้อนตัวเลือก (1-3): ").strip()
            start = int(input("ป้อนโหนดเริ่มต้น (เช่น 1): ").strip())
            if sub_choice == '1':
                order = bfs(start)
                print("BFS Traversal Order:", order)
            elif sub_choice == '2':
                order = dfs(start)
                print("DFS Traversal Order:", order)
            elif sub_choice == '3':
                paths = dijkstra(start)
                print(f"Dijkstra Shortest Paths from {start}:")
                for node, (path, dist) in paths.items():
                    print(f"To {node}: Path - {' -> '.join(map(str, path))}, Distance - {dist}")
        elif choice == '2':
            print("\nเลือกประเภท MST:")
            print("1 Kruskal's")
            print("2 Prim's")
            sub_choice = input("ป้อนตัวเลือก (1-2): ").strip()
            if sub_choice == '1':
                edges, weight = kruskal()
                print("Kruskal's MST Edges:", edges)
                print("Total Weight:", weight)
            elif sub_choice == '2':
                start = int(input("ป้อนโหนดเริ่มต้น (เช่น 1): ").strip())
                edges, weight = prim()
                print(f"Prim's MST Edges from {start}:", edges)
                print("Total Weight:", weight)
        else:
            print("ตัวเลือกไม่ถูกต้อง ลองใหม่")

if __name__ == "__main__":
    main()
