from collections import deque, defaultdict

# Detect cycle-
def has_cycle(graph):
    indegree = {node: 0 for node in graph}
    for node in graph:
        for neigh in graph[node]:
            indegree[neigh] += 1

    queue = deque([node for node in graph if indegree[node] == 0])
    visited_count = 0

    while queue:
        node = queue.popleft()
        visited_count += 1
        for neigh in graph[node]:
            indegree[neigh] -= 1
            if indegree[neigh] == 0:
                queue.append(neigh)

    return visited_count != len(graph)

# Build BFS spanning tree
def build_spanning_tree(graph, start):
    visited = set([start])
    queue = deque([start])
    spanning = defaultdict(list)

    while queue:
        node = queue.popleft()
        for neigh in graph[node]:
            if neigh not in visited:
                visited.add(neigh)
                queue.append(neigh)
                spanning[node].append(neigh)

    return spanning

# Print tree structure
def print_tree(tree, node, prefix="", is_last=True, visited=None, is_root=True):
    if visited is None:
        visited = set()

    if node in visited:
        return
    visited.add(node)

    if is_root:
        print(node)
    else:
        connector = "└── " if is_last else "├── "
        print(prefix + connector + node)

    new_prefix = prefix + ("    " if is_last else "│   ")
    children = tree.get(node, [])

    for i, child in enumerate(children):
        last_child = (i == len(children) - 1)
        print_tree(tree, child, new_prefix, last_child, visited, is_root=False)

# Main analysis-
def analyze_graph(graph, graph_name="Graph"):
    print("\n===================================================")
    print(graph_name)
    print("===================================================")

    # Print input 
    print("\nInput Description:")
    for node, neigh in graph.items():
        if len(neigh) == 0:
            print(f"• {node} → (no outgoing edges)")
        else:
            targets = ", ".join(neigh)
            print(f"• {node} → {targets}")

    # Determine cycle
    cycle_exists = has_cycle(graph)
    root = list(graph.keys())[0]

    if cycle_exists:
        print("\nSummary: This graph contains a cycle.")
    else:
        print("\nSummary: This graph has no cycle.")

    # Case 1: No cycle → Print original tree
    if not cycle_exists and graph_name != "GRAPH 3 (MULTIPLE PATHS → SPANNING TREE)":
        print("\nTree Structure:\n")
        print_tree(graph, root)

    # Case 2: Cycle → Print spanning tree
    elif cycle_exists:
        print("\nCycle found → BFS Spanning Tree:\n")
        spanning = build_spanning_tree(graph, root)
        print_tree(spanning, root)

    # Case 3: No cycle but multiple parents
    else:
        print("\nMultiple incoming paths → Structure Printed Once Per Node:\n")
        print_tree(graph, root)

# SAMPLE GRAPHS
graph1 = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': [],
    'D': []
}
graph2 = {
    'A': ['B', 'D'],
    'B': ['A', 'C'],
    'C': ['B', 'D'],
    'D': ['A', 'C']
}
graph3 = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['E'],  # E has two parents
    'D': [],
    'E': []
}
analyze_graph(graph1, "GRAPH 1 (NO CYCLE)")
analyze_graph(graph2, "GRAPH 2 (CYCLE → BFS SPANNING TREE)")
analyze_graph(graph3, "GRAPH 3 (MULTIPLE PATHS → SPANNING TREE)")