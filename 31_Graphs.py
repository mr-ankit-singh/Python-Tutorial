# DSA: Graphs (Deep Dive) - Types, Representations, Algorithms, Interview Questions

# Graph ek NON-LINEAR data structure hai jisme NODES (Vertices)
# EDGES ke through connected hote hain. Tree se ye ZYADA FLEXIBLE
# hai - kisi bhi node ka kisi bhi node se connection ho sakta hai
# (Tree me sirf PARENT-CHILD hierarchy hoti hai, Graph me CYCLE
# bhi ho sakti hai, MULTIPLE connections bhi ho sakte hain).


# ============================================================
# PART 1: Graph Terminology (Basic Vocabulary)
# ============================================================

# Vertex/Node  -> Graph ka ek point (jaise city)
# Edge          -> Do vertices ke beech connection (jaise road)
# Adjacent      -> Do vertices jo edge se directly connected hon
# Degree        -> Kisi vertex ke kitne edges connected hain
# Path          -> Vertices ka sequence jo edges se connected ho
# Cycle         -> Path jo WAPAS SHURU wale vertex pe aa jaye
# Connected Graph -> Har vertex se har doosre vertex tak PATH exist kare
# Weighted Graph -> Edges ke saath VALUE/COST attached ho (jaise distance)


# ============================================================
# PART 2: TYPES OF GRAPHS (Complete Overview)
# ============================================================

'''
GRAPHS
│
├── 1. Based on DIRECTION
│   ├── Undirected Graph   -> Edges ki koi direction nahi (A-B matlab B-A bhi)
│   └── Directed Graph (Digraph) -> Edges ki direction hoti hai (A->B ka matlab B->A nahi)
│
├── 2. Based on WEIGHT
│   ├── Unweighted Graph   -> Edges ki koi "cost/weight" nahi
│   └── Weighted Graph      -> Har edge ki ek VALUE hoti hai (distance, cost, time)
│
├── 3. Based on CYCLE
│   ├── Cyclic Graph        -> Graph me CYCLE (loop) exist karta hai
│   └── Acyclic Graph       -> Koi cycle nahi (DAG - Directed Acyclic Graph famous hai)
│
├── 4. Based on CONNECTIVITY
│   ├── Connected Graph      -> Har vertex se har vertex tak path hai
│   └── Disconnected Graph   -> Kuch vertices isolated/unreachable hain
│
├── 5. Special Types
│   ├── Complete Graph        -> Har vertex, har doosre vertex se directly connected
│   ├── Tree                  -> Connected + Acyclic graph (N vertices, N-1 edges)
│   ├── Bipartite Graph       -> Vertices 2 groups me baant sakte hain, edges SIRF
│   │                             groups ke BEECH me hon (WITHIN group nahi)
│   ├── DAG (Directed Acyclic Graph) -> Directed + no cycle (Task scheduling, dependencies)
│   └── Multigraph              -> Do vertices ke beech MULTIPLE edges ho sakte hain
'''


# ============================================================
# PART 3: Graph Representation - SABHI TARIKE
# ============================================================

# ---- TARIKA 1: Adjacency Matrix (2D Array) ----
# Row/Column = vertices, matrix[i][j] = 1 (edge hai) ya 0 (edge nahi hai)

class GraphMatrix:
    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.matrix = [[0] * num_vertices for _ in range(num_vertices)]

    def add_edge(self, u, v, weight=1, directed=False):
        self.matrix[u][v] = weight
        if not directed:
            self.matrix[v][u] = weight

    def display(self):
        for row in self.matrix:
            print(row)

g_matrix = GraphMatrix(4)
g_matrix.add_edge(0, 1)
g_matrix.add_edge(0, 2)
g_matrix.add_edge(1, 2)
g_matrix.add_edge(2, 3)
g_matrix.display()
# Output:
# [0, 1, 1, 0]
# [1, 0, 1, 0]
# [1, 1, 0, 1]
# [0, 0, 1, 0]

# FAYDA: Edge check karna O(1) hai (matrix[i][j] seedha dekh lo)
# NUKSAAN: O(V²) SPACE lagti hai, chahe edges kam hi kyun na ho
#          (SPARSE graphs ke liye WASTE hai memory)


# ---- TARIKA 2: Adjacency List (Dictionary/List of Lists) - MOST COMMON ----
# Har vertex ke sath uske SAARE NEIGHBORS ki list store karte hain

from collections import defaultdict

class GraphList:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v, directed=False):
        self.graph[u].append(v)
        if not directed:
            self.graph[v].append(u)

    def display(self):
        for vertex in self.graph:
            print(vertex, "->", self.graph[vertex])

g_list = GraphList()
g_list.add_edge(0, 1)
g_list.add_edge(0, 2)
g_list.add_edge(1, 2)
g_list.add_edge(2, 3)
g_list.display()
# Output:
# 0 -> [1, 2]
# 1 -> [0, 2]
# 2 -> [0, 1, 3]
# 3 -> [2]

# FAYDA: O(V + E) SPACE (sirf actual edges store hoti hain) - SPARSE
#        graphs ke liye BEST hai. MOSTLY isi ko use karte hain.
# NUKSAAN: Edge check karna O(degree) hai (list me search karna padta hai)


# ---- TARIKA 3: Weighted Graph (Adjacency List with weights) ----
class WeightedGraph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v, weight, directed=False):
        self.graph[u].append((v, weight))
        if not directed:
            self.graph[v].append((u, weight))

wg = WeightedGraph()
wg.add_edge(0, 1, 4)
wg.add_edge(0, 2, 1)
wg.add_edge(2, 1, 2)
print(wg.graph[0])   # Output: [(1, 4), (2, 1)]


# ---- TARIKA 4: Edge List (simple list of tuples - kabhi kabhi useful) ----
edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
print(edges)   # Output: [(0, 1), (0, 2), (1, 2), (2, 3)]
# USE CASE: Kruskal's Algorithm (MST) me edges ko WEIGHT se sort karna hota hai


# ============================================================
# PART 4: Matrix vs List - Kab Kya Use Karein
# ============================================================

# Adjacency Matrix -> DENSE graph (edges bahut zyada hain), fast edge lookup chahiye
# Adjacency List    -> SPARSE graph (edges kam hain) - MOST REAL-WORLD cases
# Edge List          -> Kruskal's Algorithm, jab edges ko SORT karna ho


# ============================================================
# PART 5: GRAPH TRAVERSALS - BFS and DFS (SABSE IMPORTANT)
# ============================================================

# ---- BFS (Breadth First Search) - QUEUE use hota hai ----
# Level by level explore karta hai (pehle sabhi DIRECT neighbors, phir unke neighbors)

from collections import deque

def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order

graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}
print(bfs(graph, 0))   # Output: [0, 1, 2, 3]

# USE CASE: SHORTEST PATH (unweighted graph me), Level-order problems,
# Social network "friends of friends" jaisi problems


# ---- DFS (Depth First Search) - STACK/RECURSION use hota hai ----
# Ek path me JITNA DOOR ja sakte ho jao, phir BACKTRACK karo

def dfs_recursive(graph, node, visited=None, order=None):
    if visited is None:
        visited = set()
        order = []
    visited.add(node)
    order.append(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, order)
    return order

print(dfs_recursive(graph, 0))   # Output: [0, 1, 3, 2]


# DFS ITERATIVE (Stack use karke, bina recursion)
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    order = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            order.append(node)
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return order

print(dfs_iterative(graph, 0))   # Output: [0, 1, 3, 2]

# USE CASE: Cycle detection, Topological Sort, Maze solving, Connected
# Components find karna, Backtracking problems (Sudoku, N-Queens)


# BFS vs DFS Comparison:
# BFS -> Shortest path (unweighted), more memory (queue me poori level store hoti hai)
# DFS -> Kam memory (sirf ek path store hota hai), path EXIST karta hai check karne ke liye best


# ============================================================
# PART 6: Cycle Detection
# ============================================================

# ---- Cycle Detection in UNDIRECTED Graph (DFS + parent tracking) ----
def has_cycle_undirected(graph, num_vertices):
    visited = set()

    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:   # visited hai AUR parent nahi hai -> CYCLE
                return True
        return False

    for vertex in range(num_vertices):
        if vertex not in visited:
            if dfs(vertex, -1):
                return True
    return False

cyclic_graph = {0: [1], 1: [0, 2], 2: [1, 0]}   # 0-1-2-0 cycle hai
print(has_cycle_undirected(cyclic_graph, 3))   # Output: True


# ---- Cycle Detection in DIRECTED Graph (DFS + recursion stack tracking) ----
def has_cycle_directed(graph, num_vertices):
    visited = set()
    rec_stack = set()   # CURRENT path track karta hai

    def dfs(node):
        visited.add(node)
        rec_stack.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor):
                    return True
            elif neighbor in rec_stack:   # current path me hi wapas mil gaya -> CYCLE
                return True
        rec_stack.remove(node)
        return False

    for vertex in range(num_vertices):
        if vertex not in visited:
            if dfs(vertex):
                return True
    return False

directed_cyclic = {0: [1], 1: [2], 2: [0]}   # 0->1->2->0 cycle
print(has_cycle_directed(directed_cyclic, 3))   # Output: True


# ============================================================
# PART 7: Topological Sort (SIRF DAG - Directed Acyclic Graph pe kaam karta hai)
# ============================================================

# Topological Sort ek ORDERING deta hai jisme HAR EDGE u->v ke liye,
# u HAMESHA v se PEHLE aata hai order me.
# USE CASE: Task Scheduling (kis order me tasks karne hain, dependencies ke sath),
# Course Prerequisites, Build Systems (Makefile dependencies)

# ---- Method 1: DFS based ----
def topological_sort_dfs(graph, num_vertices):
    visited = set()
    stack = []

    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
        stack.append(node)   # SAB neighbors process hone ke baad khud ko push karo

    for vertex in range(num_vertices):
        if vertex not in visited:
            dfs(vertex)

    return stack[::-1]   # reverse order = topological order

dag = {0: [1, 2], 1: [3], 2: [3], 3: []}
print(topological_sort_dfs(dag, 4))   # Output: [0, 2, 1, 3] (ya similar valid order)


# ---- Method 2: Kahn's Algorithm (BFS based - IN-DEGREE use karta hai) ----
def topological_sort_kahn(graph, num_vertices):
    in_degree = [0] * num_vertices
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] += 1

    queue = deque([v for v in range(num_vertices) if in_degree[v] == 0])
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return result if len(result) == num_vertices else "Cycle exists - No valid ordering"

print(topological_sort_kahn(dag, 4))   # Output: [0, 1, 2, 3] (ya similar valid order)

# NOTE: Kahn's Algorithm SIRF DAG pe kaam karta hai. Agar result ki length
# num_vertices se KAM hai, matlab GRAPH ME CYCLE HAI (topological sort possible nahi)


# ============================================================
# PART 8: Shortest Path Algorithms
# ============================================================

# ---- 1. BFS for Shortest Path (UNWEIGHTED graph) ----
def shortest_path_bfs(graph, start, end):
    visited = {start}
    queue = deque([(start, [start])])

    while queue:
        node, path = queue.popleft()
        if node == end:
            return path
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None

print(shortest_path_bfs(graph, 0, 3))   # Output: [0, 1, 3] (ya [0, 2, 3])


# ---- 2. Dijkstra's Algorithm (WEIGHTED graph, NO negative weights) ----
# heapq module se implement karte hain - GREEDY approach, hamesha
# "abhi tak ka SABSE CHHOTA distance wala" node process karte hain

import heapq

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    priority_queue = [(0, start)]   # (distance, node)

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue   # PURANA/stale entry hai, skip karo

        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

weighted_graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}
print(dijkstra(weighted_graph, 0))
# Output: {0: 0, 1: 3, 2: 1, 3: 4}
# (0->2->1 = 1+2=3 hai jo 0->1 direct 4 se BEHTAR hai)

# LIMITATION: Dijkstra NEGATIVE weights ke sath kaam NAHI karta
# (greedy choice galat ho sakta hai)


# ---- 3. Bellman-Ford Algorithm (NEGATIVE weights bhi handle karta hai) ----
def bellman_ford(graph_edges, num_vertices, start):
    distances = [float('inf')] * num_vertices
    distances[start] = 0

    # V-1 baar saare edges RELAX karo
    for _ in range(num_vertices - 1):
        for u, v, weight in graph_edges:
            if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight

    # EXTRA check: agar ab bhi koi edge relax ho raha hai, matlab NEGATIVE CYCLE hai
    for u, v, weight in graph_edges:
        if distances[u] != float('inf') and distances[u] + weight < distances[v]:
            return "Negative Cycle Detected"

    return distances

edges_list = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
print(bellman_ford(edges_list, 4, 0))   # Output: [0, 3, 1, 4]

# USE CASE: Jab NEGATIVE weights ho sakte hain (jaise currency arbitrage
# detection), aur NEGATIVE CYCLE detect karna ho


# ---- 4. Floyd-Warshall Algorithm (ALL PAIRS Shortest Path) ----
def floyd_warshall(graph_matrix, num_vertices):
    dist = [row[:] for row in graph_matrix]   # copy banao

    for k in range(num_vertices):
        for i in range(num_vertices):
            for j in range(num_vertices):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist

INF = float('inf')
graph_mat = [
    [0, 3, INF, 5],
    [2, 0, INF, 4],
    [INF, 1, 0, INF],
    [INF, INF, 2, 0]
]
result = floyd_warshall(graph_mat, 4)
for row in result:
    print(row)
# Output:
# [0, 3, 7, 5]
# [2, 0, 6, 4]
# [3, 1, 0, 5]
# [5, 3, 2, 0]

# USE CASE: Jab HAR vertex se HAR doosre vertex ka shortest path chahiye
# (Dijkstra ko har node se chalane se bhi ye kaam hota, lekin Floyd-Warshall
# ek hi baar me sab de deta hai - O(V³) time)


# ============================================================
# PART 9: Minimum Spanning Tree (MST)
# ============================================================

# MST = Ek TREE jo saare vertices ko CONNECT kare, MINIMUM total
# edge weight ke sath, aur koi CYCLE na ho.
# USE CASE: Network design (minimum cable/wire se sab connect karna),
# Road construction planning

# ---- 1. Kruskal's Algorithm (Edge-based, Union-Find use karta hai) ----
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   # Path Compression
        return self.parent[x]

    def union(self, x, y):
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:
            return False   # already same component me hain -> CYCLE banega
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1
        return True

def kruskal_mst(num_vertices, edges):
    # edges: list of (weight, u, v)
    edges.sort()   # WEIGHT ke basis pe sort karo (Greedy approach)
    uf = UnionFind(num_vertices)
    mst = []
    total_weight = 0

    for weight, u, v in edges:
        if uf.union(u, v):   # agar cycle NAHI banti to hi add karo
            mst.append((u, v, weight))
            total_weight += weight

    return mst, total_weight

edges_for_mst = [(1, 0, 1), (3, 0, 2), (4, 1, 2), (2, 1, 3), (5, 2, 3)]
mst_edges, mst_weight = kruskal_mst(4, edges_for_mst)
print(mst_edges)      # Output: [(0, 1, 1), (1, 3, 2), (1, 2, 4)]
print(mst_weight)     # Output: 7


# ---- 2. Prim's Algorithm (Vertex-based, heapq use karta hai) ----
def prim_mst(graph, num_vertices, start=0):
    visited = set([start])
    edges = [(weight, start, to) for to, weight in graph[start]]
    heapq.heapify(edges)
    mst = []
    total_weight = 0

    while edges and len(visited) < num_vertices:
        weight, frm, to = heapq.heappop(edges)
        if to not in visited:
            visited.add(to)
            mst.append((frm, to, weight))
            total_weight += weight
            for next_to, next_weight in graph[to]:
                if next_to not in visited:
                    heapq.heappush(edges, (next_weight, to, next_to))

    return mst, total_weight

prim_graph = {
    0: [(1, 1), (2, 3)],
    1: [(0, 1), (2, 4), (3, 2)],
    2: [(0, 3), (1, 4), (3, 5)],
    3: [(1, 2), (2, 5)]
}
mst2, weight2 = prim_mst(prim_graph, 4)
print(mst2)      # Output: [(0, 1, 1), (1, 3, 2), (0, 2, 3)]
print(weight2)   # Output: 6

# Kruskal vs Prim:
# Kruskal -> EDGE-based, SPARSE graphs ke liye better, Union-Find use hota hai
# Prim    -> VERTEX-based, DENSE graphs ke liye better, Heap use hota hai


# ============================================================
# PART 10: Connected Components
# ============================================================

def count_connected_components(graph, num_vertices):
    visited = set()
    count = 0

    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    for vertex in range(num_vertices):
        if vertex not in visited:
            dfs(vertex)
            count += 1

    return count

disconnected_graph = {0: [1], 1: [0], 2: [3], 3: [2], 4: []}
print(count_connected_components(disconnected_graph, 5))   # Output: 3


# ============================================================
# PART 11: Important Interview Questions
# ============================================================

# Q1: Number of Islands (2D Grid + DFS/BFS - BAHUT COMMON)
def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = set()

    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols or
            grid[r][c] == '0' or (r, c) in visited):
            return
        visited.add((r, c))
        dfs(r+1, c)
        dfs(r-1, c)
        dfs(r, c+1)
        dfs(r, c-1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in visited:
                dfs(r, c)
                count += 1

    return count

island_grid = [
    ["1","1","0","0"],
    ["1","1","0","0"],
    ["0","0","1","0"],
    ["0","0","0","1"]
]
print(num_islands(island_grid))   # Output: 3


# Q2: Detect Bipartite Graph (2-coloring using BFS)
def is_bipartite(graph, num_vertices):
    color = {}
    for start in range(num_vertices):
        if start in color:
            continue
        color[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in color:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False
    return True

bipartite_graph = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
print(is_bipartite(bipartite_graph, 4))   # Output: True


# Q3: Clone a Graph (Deep Copy)
class GraphNode:
    def __init__(self, val):
        self.val = val
        self.neighbors = []

def clone_graph(node):
    if not node:
        return None
    visited = {}

    def dfs(n):
        if n in visited:
            return visited[n]
        copy = GraphNode(n.val)
        visited[n] = copy
        for neighbor in n.neighbors:
            copy.neighbors.append(dfs(neighbor))
        return copy

    return dfs(node)


# ============================================================
# PART 12: IMPORTANT POINTS - Mistakes/Gotchas to Remember
# ============================================================

# POINT 1: BFS = Queue, DFS = Stack/Recursion - ye kabhi mat bhoolna,
#          interview me bahut common confusion hoti hai

# POINT 2: Dijkstra NEGATIVE weights ke sath GALAT result dega -
#          Negative weights ho to Bellman-Ford use karo

# POINT 3: Topological Sort SIRF DAG (Directed Acyclic Graph) pe
#          valid hota hai - Undirected ya Cyclic graph pe possible nahi

# POINT 4: Cycle Detection Undirected aur Directed graph me DIFFERENT
#          approach lagti hai (Undirected me "parent" check, Directed
#          me "recursion stack" check)

# POINT 5: Adjacency Matrix O(V²) space leta hai - SPARSE graphs
#          (jaha edges kam hain) ke liye Adjacency List BEHTAR hai

# POINT 6: Union-Find (Disjoint Set) me "Path Compression" aur
#          "Union by Rank" dono lagane se time complexity almost O(1)
#          (technically O(α(n)) - inverse Ackermann function) ho jati hai

# POINT 7: Graph problems me VISITED SET maintain karna MAT bhoolna,
#          warna INFINITE LOOP (cycle hone pe) ho sakta hai


# ============================================================
# Quick Revision
# ============================================================

# Graph
#     -> Vertices + Edges, non-linear, cycles possible
#
# Representation
#     -> Adjacency Matrix (O(V²), dense), Adjacency List (O(V+E), sparse - BEST)
#
# Traversal
#     -> BFS (Queue, level-wise, shortest path unweighted),
#        DFS (Stack/Recursion, depth-wise, cycle detection)
#
# Shortest Path
#     -> BFS (unweighted), Dijkstra (weighted, no negative),
#        Bellman-Ford (negative weights ok), Floyd-Warshall (all pairs)
#
# MST
#     -> Kruskal (edge-based + Union-Find), Prim (vertex-based + Heap)
#
# Topological Sort
#     -> DAG only, DFS-based ya Kahn's Algorithm (BFS-based)


# ============================================================
# Easy Memory Trick
# ============================================================

# BFS              -> "QUEUE, LEVEL BY LEVEL"
# DFS              -> "STACK/RECURSION, GO DEEP FIRST"
# Dijkstra         -> "GREEDY, NO NEGATIVE WEIGHTS"
# Bellman-Ford     -> "SLOWER BUT HANDLES NEGATIVE"
# Floyd-Warshall   -> "ALL PAIRS AT ONCE"
# Kruskal          -> "SORT EDGES + UNION-FIND"
# Prim             -> "GROW TREE FROM ONE VERTEX + HEAP"
# Topological Sort -> "DAG ONLY - ORDER OF DEPENDENCIES"
