import streamlit as st
from collections import deque

# Define the graph
graph = {
    'A': ['B', 'D'],
    'B': ['C', 'E', 'G'],
    'C': ['A'],
    'D': ['C'],
    'E': ['H'],
    'G': ['F'],
    'H': ['G','F'],
    'F': []
}

# Streamlit UI
st.title("Breadth-First Search (BFS) Visualizer")
st.image("lr1pic.jpg", caption="Directed Graph", use_container_width=True)

start = st.selectbox("Select the starting node:", sorted(graph.keys()))

if st.button("Run BFS"):
    visited = []
    queue = deque([(start, 0)])  # (node, level)
    levels = {start: 0}

    while queue:
        node, level = queue.popleft()
        if node not in visited:
            visited.append(node)
            for neighbor in sorted(graph[node]):  # alphabetical order
                if neighbor not in visited and neighbor not in [n for n, _ in queue]:
                    queue.append((neighbor, level + 1))
                    levels[neighbor] = level + 1
    
    st.subheader("Traversal Order:")
    st.write(" → ".join(visited))

    st.subheader("Node Levels:")
    for n in visited:
        st.write(f"Level {levels[n]}: {n}")
